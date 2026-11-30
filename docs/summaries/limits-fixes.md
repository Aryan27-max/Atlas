# Limits test fixes — six weak spots, and the capacity sheet

## What was built
A limits test (29 November 2026) pushed the real engine with large files, crashes, lost connections, a broken model, a full disk, a damaged database and a second engine. Nothing ever lost finished work, but six things were weak. This step fixes all six, and writes the measured limits into `servicecap.md`.

| # | Weak spot found | Now |
|---|---|---|
| 1 | A model that failed on every résumé (out of memory, broken answers) marked **every** student failed | After 5 model failures in a row: pause "The model keeps failing…", those 5 students go back in the queue |
| 2 | A connection that was up but too slow failed students one by one ("The download timed out") | After 5 download timeouts in a row: pause "Résumé downloads keep timing out…", those 5 go back |
| 3 | A damaged `atlas.db` lost every result, with only "Something went wrong" | Checked at every start; damaged → set aside, newest good backup restored, the recruiter is told. Backups: at start (hourly at most) and when a screening completes, newest 3 kept |
| 4 | A full disk left the run saying "running" with no reason (the pause itself couldn't be saved) | Pauses "Disk is full" below 200 MB free, before anything fails, and continues by itself above 300 MB. If the disk fills anyway, the pause is held in memory and shown |
| 5 | One `.csv` cell over 131,072 characters rejected the whole file as "not a valid CSV" | Cells up to 20 MB; Skills/Hackathons cut to 1,000 characters with a warning (they go into the prompt) |
| 6 | Two engines on one data folder failed 73 of 100 students | One engine per folder (OS file lock); a second one exits with code 3 and the app shows "Another copy of Atlas is already open…" |

## Files
| File | Purpose | Key functions / classes |
|---|---|---|
| `engine/worker.py` | Streaks that are the system's fault; disk-space pause and auto-resume; in-memory unsaved pause; completion hook | `SUSPECT_REASONS`, `SUSPECT_PAUSES`, `_suspect`, `_disk_free`, `unsaved_pause`, `on_run_completed` |
| `engine/db.py` | Put chosen students back; integrity check; online backup | `retry_failed(candidate_ids=…)`, `is_healthy`, `backup_to` |
| `engine/backup.py` (new) | Backups and damaged-database recovery | `make_backup`, `open_checked`, `backups` |
| `engine/lock.py` (new) | One engine per data folder | `DataDirLock` |
| `engine/server.py` | Opens the DB through `open_checked`, backs up at boot and on completion, shows the unsaved pause, lock in `main`, Delete all data clears backups | `Engine._shown_status`, `Engine.backup`, `EXIT_LOCKED` |
| `engine/cli.py` | Same lock for the headless CLI (exit 3) | `_DataDirBusy` |
| `engine/ingest/csv_loader.py` | CSV cell limit raised; claims capped | `CSV_CELL_LIMIT`, `CLAIM_CHARS`, `_claim` |
| `engine/errors.py`, `engine/tools/troubleshooting.py` | New wording and its help; `DISK_FULL` now resumes by itself | `Pause.SLOW_INTERNET`, `Pause.MODEL_FAILING`, `Startup` |
| `engine/api_models.py`, `app/src/shared/` | `SystemOut.database_notice` | — |
| `app/main/engine.ts` | Exit code 3 → "failed" with the engine's message, no restart loop | `EXIT_LOCKED`, `lockedMessage` |
| `app/renderer/screens/Welcome.tsx` | Banner when the database was restored or reset | — |
| `servicecap.md` (new) | Every limit, measured or estimated, and what happens beyond it | — |

## How it works
1. **Streaks (1, 2).** `_fail` already knew the stage and the reason. Reasons that can be the system's (`TIMEOUT` when fetching; `MODEL_STOPPED`, `MODEL_UNREADABLE` when scoring) are counted per stage. Any success, or any other failure, in that stage resets the count. At 5 the worker pauses first, so nobody claims those students again, then hands them back with `retry_failed(candidate_ids=…)`. That uses the same `failed → queued/extracted` transitions as **Retry failed**, so the state machine is unchanged. A scoring student goes back to `extracted`, so nothing is downloaded again.
2. **Disk (4).** Before each download the fetch thread checks free space. Below 200 MB it pauses with `DISK_FULL`, which is now in `AUTO_RESUME_REASONS`, so the app shows "continues automatically" and the 5-second poll resumes the run above 300 MB. The gap stops it flapping. If the disk filled anyway and the pause can't be written, `_pause_quietly` keeps `(run, reason)` in memory. `run_out`, `progress` and the status events report it until the disk has space again.
3. **Database (3).** `Engine.__init__` opens `atlas.db` through `open_checked`. If `PRAGMA quick_check` isn't "ok", or the file doesn't open at all, the file and its `-wal`/`-shm` move to `damaged/`. The newest backup that passes the same check is copied in, and `database_notice` says when that backup was made; the Welcome screen shows it. Each backup is SQLite's online copy, switched to a single-file journal and checked before it counts.
4. **Lock (6).** `main()` takes an OS lock on `engine.lock` before logging or opening the database. It waits up to 15 s, because an engine the app just asked to stop may still be finishing. The OS releases the lock however a process ends, so a crash never leaves it stuck.
5. **CSV (5).** `csv.field_size_limit` is raised to the upload limit before reading. Skills and Hackathons longer than 1,000 characters are cut, with a `claim_too_long` warning that names the row.

## Key decisions and why
- **Pause, don't fail (rule 5).** Five students in a row failing the same way, while the probe says the machine is fine, is a pattern about the machine. Putting them back keeps the run's results honest: none of them is listed under *Needs attention*.
- **Five, and per stage.** This matches the existing "same bug five times" rule. A real string of private links never pauses: their reasons aren't suspect, and they reset the count.
- **Slow internet and model pauses wait for Resume.** The probe can't tell when "slow" or "out of memory" has passed, so resuming by itself would loop.
- **Disk-full resumes by itself.** Free space can be measured, so Atlas can tell when the problem is gone.
- **The health probe was left alone.** Treating "no answer from the check URL" as offline would pause a run behind a firewall that blocks that URL while Drive still works. The streak catches slow connections without that risk.
- **Backups stay local** and are removed by **Delete all data** (rule 15; `docs/DATA_HANDLING.md` updated). Deleting one screening empties the backups and makes a fresh one, so a deleted screening never lingers in an old copy. Only 3 are kept, so the cost is three times the database size: 47 MB for 20,000 students.
- **The damaged file is never deleted.** Someone may be able to repair it.
- **No new dependencies.** The lock uses `fcntl`/`msvcrt`; backups use `sqlite3`'s own backup API.

## Failure handling
| Situation | What happens | State effect | Message shown |
|---|---|---|---|
| 5 model failures in a row | Pause, put 5 back | `failed → extracted` ×5, run `paused` | "The model keeps failing. Quit other large apps to free memory, then press Resume." |
| 5 download timeouts in a row | Pause, put 5 back | `failed → queued` ×5, run `paused` | "Résumé downloads keep timing out. The internet may be too slow. Press Resume to try again." |
| < 200 MB free | Pause before the next download | run `paused` | "Disk is full" (continues by itself) |
| Disk full, pause can't be saved | Pause held in memory | none saved | "Disk is full" (continues by itself) |
| `atlas.db` damaged, backup exists | Set aside, restore | screenings after the backup are gone | `Startup.db_restored(…)` on Welcome |
| `atlas.db` damaged, no backup | Set aside, start empty | everything (kept in `damaged/`) | `Startup.DB_RESET` on Welcome |
| Second engine | Exits with code 3 | none | `Startup.ENGINE_LOCKED` instead of the app |
| Backup fails (disk, permissions) | Logged, ignored | none | — |

## Tests
28 engine tests added (460 in total, 1 skipped), plus 3 Vitest tests (255):
- `test_worker`: model failing (unreadable, and stopped mid-answer) pauses and puts students back; slow downloads pause; successes or other failures between them still fail real students; low disk pauses before the first download and resumes only above 300 MB; an unsaved pause is reported and cleared; the completion hook runs once, and a failing hook doesn't stop the worker.
- `test_worker_lifecycle`: "Disk is full" is watched after a restart; the new manual pauses aren't. The old disk-full test now checks the resume-by-itself behaviour.
- `test_backup_lock` (new): backups are checked and the newest 3 kept; no backup on a nearly full disk; restore after damage, from a non-database file, and from an older backup when the newest is damaged; reset with no backup; the engine backs up at boot and shows the notice, and Delete all data clears backups; deleting one screening replaces the backups so none still holds it; the lock is refused by a second holder and freed when the holder is killed; a second `engine.server` exits 3 with the message; the CLI too; `retry_failed(candidate_ids=…)`.
- `test_csv_loader`: a 380,000-character cell loads, and the claim is cut with a warning; exactly 1,000 characters is kept whole.
- `test_server`: the unsaved pause reaches `/runs/{id}` and `/progress`; `/system` has no notice normally.
- Kill tests (`test_kill`, `test_worker_kill`) unchanged and passing.

The limits scenarios were re-run against the real engine process: model always failing in 4 ways (paused after 20–26 s), very slow internet (paused after 5 timeouts, 205 s), a 600 MB disk image filled first to 150 MB free and then to the last byte (paused at once, continued within a second of freeing space), a damaged database after a completed screening (restored, 300 of 300 results back), a 160,000-character cell, and two engines (the second refused with exit code 3). All ended with every student scored and none failed wrongly.

## How to try it yourself
```bash
python -m unittest engine.tests.test_backup_lock engine.tests.test_worker -v
python -m engine.tools.troubleshooting --check
cd app && npm run demo:fast   # then: curl -X POST 127.0.0.1:47813/ollama/offline to see a pause
```
