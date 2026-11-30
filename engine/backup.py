"""Backups of ``atlas.db``, and what to do when it is damaged.

* ``make_backup``: a consistent copy (SQLite's online backup, safe mid-run) in
  ``<data dir>/backups/atlas-<UTC time>.db``, checked with ``PRAGMA quick_check``
  before it counts; the newest ``KEEP`` are kept. The engine makes one when it
  starts (at most once every ``BOOT_BACKUP_EVERY`` seconds) and when a
  screening completes.
* ``open_checked``: at start-up, before anything else touches the database.
  If ``quick_check`` finds damage (a bad disk sector, a sync tool, a half-copied
  file), the damaged file and its ``-wal``/``-shm`` move to
  ``<data dir>/damaged/``, the newest backup that passes the same check is
  copied in, and the recruiter is told (``Startup.db_restored``). With no good
  backup, Atlas starts with an empty database and says so (``Startup.DB_RESET``).
  Nothing is deleted: the damaged copy stays for whoever can repair it.

Backups hold what ``atlas.db`` holds (student details, résumé text). They stay
in Atlas's own data folder, never leave the computer, and "Delete all data"
removes them with everything else (docs/DATA_HANDLING.md).
"""

from __future__ import annotations

import logging
import os
import shutil
import sqlite3
from datetime import datetime, timezone
from pathlib import Path

from engine.db import Database, DatabaseError
from engine.errors import Startup

log = logging.getLogger("atlas.backup")

BACKUP_DIR = "backups"
DAMAGED_DIR = "damaged"
KEEP = 3                          # newest backups kept
BOOT_BACKUP_EVERY = 3600.0        # seconds: no new start-up backup if the newest is younger
SPARE_BYTES = 200 * 1024 * 1024   # never let a backup eat the space a screening needs
_STAMP = "%Y%m%d-%H%M%S-%f"
# What opening a damaged file can raise: SQLite's errors, or garbage where text should be.
_DAMAGE = (sqlite3.Error, DatabaseError, UnicodeError, ValueError)


def backups(data_dir: Path | str) -> list[Path]:
    """Finished backups, newest first."""
    folder = Path(data_dir) / BACKUP_DIR
    if not folder.is_dir():
        return []
    return sorted(folder.glob("atlas-*.db"), reverse=True)


def backup_time(path: Path) -> datetime | None:
    """When a backup was made (UTC), from its file name."""
    try:
        return datetime.strptime(path.stem[len("atlas-"):], _STAMP).replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def make_backup(db: Database, data_dir: Path | str, *, now: datetime | None = None, keep: int = KEEP) -> Path | None:
    """Copy the database into the backups folder; returns the new backup, or ``None`` if it couldn't be made."""
    folder = Path(data_dir) / BACKUP_DIR
    stamp = (now or datetime.now(timezone.utc)).strftime(_STAMP)
    target = folder / f"atlas-{stamp}.db"
    part = folder / f"atlas-{stamp}.db.part"
    try:
        folder.mkdir(parents=True, exist_ok=True)
        for leftover in folder.glob("atlas-*.db.part*"):      # from a backup cut short by a crash
            _unlink(leftover)
        size = sum(p.stat().st_size for p in db.path.parent.glob(db.path.name + "*") if p.is_file())
        if shutil.disk_usage(folder).free < size + SPARE_BYTES:
            log.warning("backup skipped: not enough free disk space")
            return None
        db.backup_to(part)
        if not _healthy_file(part):
            raise sqlite3.DatabaseError("the copy didn't pass quick_check")
        os.replace(part, target)
    except (OSError, sqlite3.Error) as exc:
        log.warning("backup failed: %s", exc)
        _unlink(part)
        return None
    finally:
        # SQLite can leave the copy's shared-memory/WAL files behind; the backup doesn't need them.
        for suffix in ("-wal", "-shm"):
            _unlink(part.with_name(part.name + suffix))
    for old in backups(data_dir)[keep:]:
        _unlink(old)
    # No file name in the log: its timestamp looks like a phone number to the log's PII filter.
    log.info("backup made (%d KB)", target.stat().st_size // 1024)
    return target


def newest_backup_age(data_dir: Path | str, *, now: datetime | None = None) -> float | None:
    """Seconds since the newest backup, or ``None`` if there is none."""
    for path in backups(data_dir):
        made = backup_time(path)
        if made is not None:
            return ((now or datetime.now(timezone.utc)) - made).total_seconds()
    return None


def open_checked(path: Path | str, *, now: datetime | None = None) -> tuple[Database, str | None]:
    """Open ``atlas.db``; if it's damaged, restore the newest good backup.

    Returns the database and a message for the recruiter (``None`` when the
    file was fine)."""
    path = Path(path)
    if path.exists():
        try:
            db = Database(path)
        except _DAMAGE as exc:
            log.error("atlas.db can't be opened: %s", exc)
        else:
            if db.is_healthy():
                return db, None
            db.close()
            log.error("atlas.db failed its integrity check")
        _set_aside(path, now or datetime.now(timezone.utc))
        for backup in backups(path.parent):
            if not _healthy_file(backup):
                log.warning("backup %s is damaged too; trying an older one", backup.name)
                continue
            part = path.with_name(path.name + ".restoring")
            shutil.copyfile(backup, part)
            os.replace(part, path)
            try:
                db = Database(path)
            except _DAMAGE as exc:
                log.error("restored backup %s can't be opened: %s", backup.name, exc)
                _set_aside(path, now or datetime.now(timezone.utc))
                continue
            log.warning("atlas.db restored from %s", backup.name)
            return db, Startup.db_restored(_shown_time(backup_time(backup)))
        log.error("no usable backup; starting with an empty database")
        return Database(path), Startup.DB_RESET
    return Database(path), None


# --------------------------------------------------------------------------- #
# Internals
# --------------------------------------------------------------------------- #


def _healthy_file(path: Path) -> bool:
    try:
        conn = sqlite3.connect(str(path))
        try:
            return [r[0] for r in conn.execute("PRAGMA quick_check").fetchall()] == ["ok"]
        finally:
            conn.close()
    except (sqlite3.Error, UnicodeError):
        return False


def _set_aside(path: Path, now: datetime) -> None:
    """Move a damaged database (and its -wal/-shm) to the damaged folder."""
    folder = path.parent / DAMAGED_DIR
    folder.mkdir(parents=True, exist_ok=True)
    stamp = now.strftime(_STAMP)
    for suffix in ("", "-wal", "-shm"):
        source = path.with_name(path.name + suffix)
        if source.exists():
            os.replace(source, folder / f"atlas-{stamp}.db{suffix}")


def _shown_time(made: datetime | None) -> str:
    if made is None:
        return "an earlier date"
    local = made.astimezone()
    return f"{local.day} {local:%B %Y} at {local:%H:%M}"


def _unlink(path: Path) -> None:
    try:
        path.unlink()
    except FileNotFoundError:
        pass
    except OSError as exc:
        log.warning("couldn't delete %s: %s", path.name, exc)
