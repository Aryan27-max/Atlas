"""Backups, damaged-database recovery (engine/backup.py) and the one-engine
lock (engine/lock.py). Limits test, 29 Nov 2026: a damaged atlas.db lost every
result with no way back, and a second engine on the same folder failed 73 of
100 students."""

from __future__ import annotations

import io
import subprocess
import sys
import tempfile
import time
import unittest
from contextlib import redirect_stderr
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

from engine import backup, server
from engine.backup import BACKUP_DIR, DAMAGED_DIR, backups, make_backup, newest_backup_age, open_checked
from engine.db import Database
from engine.errors import Startup
from engine.lock import DataDirLock

REPO = Path(__file__).resolve().parents[2]
T0 = datetime(2026, 11, 30, 9, 0, tzinfo=timezone.utc)


def _rows(n: int) -> list[dict[str, object]]:
    return [{"ra_number": f"RA{i:04d}", "name": f"Student {i}", "resume_link": f"https://files.example/{i}.pdf"}
            for i in range(1, n + 1)]


def _damage(path: Path) -> None:
    """Flip bytes across the file after the header (what a bad sector does)."""
    raw = bytearray(path.read_bytes())
    for offset in range(len(raw) // 3, len(raw), 97):
        raw[offset] ^= 0xFF
    path.write_bytes(bytes(raw))


class BackupTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.dir = Path(self._tmp.name)
        self.path = self.dir / "atlas.db"

    def filled(self, students: int = 300) -> Database:
        db = Database(self.path)
        run_id = db.create_run("Backed up")
        db.add_candidates(run_id, _rows(students))
        return db


class MakeBackupTests(BackupTestCase):
    def test_a_backup_is_a_checked_copy_and_only_three_are_kept(self) -> None:
        db = self.filled()
        try:
            made = [make_backup(db, self.dir, now=T0 + timedelta(minutes=i)) for i in range(5)]
            self.assertTrue(all(made))
            kept = backups(self.dir)
            self.assertEqual(kept, sorted(made[-3:], reverse=True))       # newest first
            self.assertEqual(sorted((self.dir / BACKUP_DIR).iterdir()), sorted(kept))   # nothing else left over
            with Database(kept[0]) as copy:
                self.assertTrue(copy.is_healthy())
                self.assertEqual(sum(copy.state_counts(1).values()), 300)
            self.assertAlmostEqual(newest_backup_age(self.dir, now=T0 + timedelta(minutes=10)), 6 * 60, delta=1)
        finally:
            db.close()

    def test_no_backup_when_the_disk_is_nearly_full(self) -> None:
        db = self.filled(5)
        try:
            with patch.object(backup.shutil, "disk_usage", return_value=type("U", (), {"free": 10 * 2**20})()), \
                    self.assertLogs("atlas.backup", level="WARNING"):
                self.assertIsNone(make_backup(db, self.dir, now=T0))
            self.assertEqual(backups(self.dir), [])
        finally:
            db.close()


class OpenCheckedTests(BackupTestCase):
    def test_a_healthy_database_opens_with_no_notice(self) -> None:
        self.filled().close()
        db, notice = open_checked(self.path)
        with db:
            self.assertIsNone(notice)
            self.assertEqual(sum(db.state_counts(1).values()), 300)
        self.assertFalse((self.dir / DAMAGED_DIR).exists())

    def test_a_damaged_database_is_set_aside_and_the_backup_restored(self) -> None:
        db = self.filled()
        make_backup(db, self.dir, now=T0)
        db.add_candidates(db.create_run("After the backup"), _rows(2))
        db.close()
        _damage(self.path)
        with self.assertLogs("atlas.backup", level="ERROR"):
            restored, notice = open_checked(self.path)
        with restored:
            self.assertTrue(restored.is_healthy())
            self.assertEqual(sum(restored.state_counts(1).values()), 300)
            self.assertEqual([r["name"] for r in restored.list_runs()], ["Backed up"])
        self.assertIsNotNone(notice)
        self.assertIn("restored from the backup made on", notice)
        set_aside = list((self.dir / DAMAGED_DIR).iterdir())
        self.assertTrue(any(p.name.endswith(".db") for p in set_aside), set_aside)   # kept, never deleted

    def test_a_file_that_is_not_a_database_at_all_is_restored_too(self) -> None:
        db = self.filled(10)
        make_backup(db, self.dir, now=T0)
        db.close()
        for suffix in ("-wal", "-shm"):
            Path(str(self.path) + suffix).unlink(missing_ok=True)
        self.path.write_bytes(b"not sqlite " * 500)
        with self.assertLogs("atlas.backup", level="ERROR"):
            restored, notice = open_checked(self.path)
        with restored:
            self.assertEqual(sum(restored.state_counts(1).values()), 10)
        self.assertIn("restored", notice or "")

    def test_a_damaged_newest_backup_falls_back_to_an_older_one(self) -> None:
        db = self.filled(20)
        older = make_backup(db, self.dir, now=T0)
        newer = make_backup(db, self.dir, now=T0 + timedelta(hours=1))
        db.close()
        assert older and newer
        _damage(newer)
        _damage(self.path)
        with self.assertLogs("atlas.backup", level="WARNING"):
            restored, notice = open_checked(self.path)
        with restored:
            self.assertEqual(sum(restored.state_counts(1).values()), 20)
        self.assertIn("restored", notice or "")

    def test_no_backup_starts_empty_and_says_so(self) -> None:
        self.filled().close()
        _damage(self.path)
        with self.assertLogs("atlas.backup", level="ERROR"):
            db, notice = open_checked(self.path)
        with db:
            self.assertTrue(db.is_healthy())
            self.assertEqual(db.list_runs(), [])
        self.assertEqual(notice, Startup.DB_RESET)
        self.assertTrue(list((self.dir / DAMAGED_DIR).iterdir()))


class EngineBackupTests(BackupTestCase):
    def test_the_engine_backs_up_at_boot_shows_a_restore_and_delete_all_removes_backups(self) -> None:
        self.filled(5).close()
        engine = server.Engine(self.dir, ollama_url="http://127.0.0.1:9")
        try:
            engine.boot()
            self.assertEqual(len(backups(self.dir)), 1)
            engine.boot()                                       # within the hour: no second one
            self.assertEqual(len(backups(self.dir)), 1)
            self.assertIsNone(engine.database_notice)
        finally:
            engine.shutdown()
        _damage(self.path)
        with self.assertLogs("atlas.backup", level="ERROR"):
            engine = server.Engine(self.dir, ollama_url="http://127.0.0.1:9")
        try:
            self.assertIn("restored", engine.database_notice or "")
            self.assertEqual(sum(engine.db.state_counts(1).values()), 5)
            engine.delete_all()
            self.assertEqual(list((self.dir / BACKUP_DIR).iterdir()), [])
            self.assertEqual(list((self.dir / DAMAGED_DIR).iterdir()), [])
            self.assertIsNone(engine.database_notice)
        finally:
            engine.shutdown()

    def test_deleting_a_screening_leaves_no_copy_of_it_in_the_backups(self) -> None:
        db = self.filled(5)
        keep = db.create_run("Kept")
        db.add_candidates(keep, [{"ra_number": "RA9999", "name": "Kept Student", "resume_link": "https://x.example/k.pdf"}])
        db.close()
        engine = server.Engine(self.dir, ollama_url="http://127.0.0.1:9")
        try:
            engine.boot()
            make_backup(engine.db, self.dir, now=T0)
            self.assertEqual(len(backups(self.dir)), 2)
            engine.delete_run(1)
            kept = backups(self.dir)
            self.assertEqual(len(kept), 1)
            with Database(kept[0]) as copy:
                self.assertEqual([r["name"] for r in copy.list_runs()], ["Kept"])
            for path in kept:
                self.assertNotIn(b"Student 1", path.read_bytes())
        finally:
            engine.shutdown()


# --------------------------------------------------------------------------- #
# One engine per data folder
# --------------------------------------------------------------------------- #

HOLDER = """
import sys, time
from engine.lock import DataDirLock
lock = DataDirLock(sys.argv[1])
print("held" if lock.acquire() else "busy", flush=True)
time.sleep(60)
"""


class LockTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.data = Path(self._tmp.name) / "data"

    def holder(self) -> subprocess.Popen[str]:
        proc = subprocess.Popen([sys.executable, "-c", HOLDER, str(self.data)], cwd=REPO,
                                stdout=subprocess.PIPE, text=True)
        self.addCleanup(lambda: (proc.kill(), proc.wait(10), proc.stdout and proc.stdout.close()))
        self.assertEqual(proc.stdout.readline().strip(), "held")      # type: ignore[union-attr]
        return proc

    def test_a_second_holder_is_refused_and_the_lock_frees_when_the_first_one_dies(self) -> None:
        proc = self.holder()
        lock = DataDirLock(self.data)
        self.assertFalse(lock.acquire())
        started = time.monotonic()
        self.assertFalse(lock.acquire(timeout=0.3, every=0.05))
        self.assertGreaterEqual(time.monotonic() - started, 0.25)
        proc.kill()                                                 # a crash, a force quit
        proc.wait(10)
        self.assertTrue(lock.acquire(timeout=5, every=0.05))       # the OS released it
        lock.release()

    def test_two_locks_in_one_process_conflict_too(self) -> None:
        first, second = DataDirLock(self.data), DataDirLock(self.data)
        self.assertTrue(first.acquire())
        try:
            self.assertFalse(second.acquire())
        finally:
            first.release()
        self.assertTrue(second.acquire())
        second.release()

    def test_a_second_engine_exits_with_the_locked_code_and_message(self) -> None:
        self.holder()
        err = io.StringIO()
        with patch.object(server, "LOCK_WAIT_SECONDS", 0.2), redirect_stderr(err):
            code = server.main(["--data-dir", str(self.data), "--token", "t" * 32, "--ollama-url", "http://127.0.0.1:9"])
        self.assertEqual(code, server.EXIT_LOCKED)
        self.assertEqual(err.getvalue().strip(), f"Atlas engine: {Startup.ENGINE_LOCKED}")
        self.assertFalse((self.data / "logs" / "engine.log").exists())   # it touched nothing

    def test_the_cli_refuses_a_folder_the_app_is_using(self) -> None:
        from engine import cli
        self.holder()
        out = io.StringIO()
        code = cli.main(["resume", "--run", "1", "--data-dir", str(self.data)], stdout=out)
        self.assertEqual(code, 3)
        self.assertIn(Startup.ENGINE_LOCKED, out.getvalue())


class RetryChosenTests(BackupTestCase):
    def test_retry_failed_can_be_limited_to_some_students(self) -> None:
        with Database(self.path) as db:
            run_id = db.create_run("Chosen")
            db.add_candidates(run_id, _rows(4))
            ids = [c["id"] for c in db.list_candidates(run_id)]
            db.configure_run(run_id, model_name="m", criteria_prompt="p")
            db.set_run_status(run_id, "running")
            for cid in ids:
                db.start_download(cid)
            db.mark_failed(ids[0], kind="retryable", reason="r")
            db.mark_failed(ids[1], kind="retryable", reason="r")
            db.mark_failed(ids[2], kind="permanent", reason="p")
            self.assertEqual(db.retry_failed(run_id, candidate_ids=[]), 0)
            self.assertEqual(db.retry_failed(run_id, candidate_ids=[ids[1], ids[2], ids[3]]), 1)
            states = [db.get_candidate(c)["state"] for c in ids]
            self.assertEqual(states, ["failed", "queued", "failed", "downloading"])


if __name__ == "__main__":
    unittest.main()
