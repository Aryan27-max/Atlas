"""One engine per data folder.

Two engines on one ``atlas.db`` undo each other's work: the second one's
crash recovery pauses the first one's run and hands back the students it is
working on, and from then on both claim the same students (in the limits
test, 73 of 100 students failed). The app already allows only one copy of
itself; this lock also covers an engine left over from a crash, or the CLI
started while the app is open.

The lock is an OS file lock on ``<data dir>/engine.lock`` (``flock`` on macOS
and Linux, ``msvcrt.locking`` on Windows). The OS releases it when the
process ends, however it ends, so a killed engine never leaves a stale lock.
"""

from __future__ import annotations

import os
import sys
import time
from pathlib import Path

LOCK_NAME = "engine.lock"


class DataDirLock:
    def __init__(self, data_dir: Path | str) -> None:
        self.path = Path(data_dir) / LOCK_NAME
        self._fd: int | None = None

    def acquire(self, timeout: float = 0.0, *, every: float = 0.2) -> bool:
        """Take the lock, waiting up to ``timeout`` seconds for another holder to exit."""
        if self._fd is not None:
            return True
        self.path.parent.mkdir(parents=True, exist_ok=True)
        fd = os.open(self.path, os.O_RDWR | os.O_CREAT, 0o600)
        deadline = time.monotonic() + timeout
        while True:
            try:
                _lock(fd)
            except OSError:
                if time.monotonic() >= deadline:
                    os.close(fd)
                    return False
                time.sleep(every)
                continue
            self._fd = fd
            return True

    def release(self) -> None:
        if self._fd is None:
            return
        try:
            _unlock(self._fd)
        except OSError:
            pass
        os.close(self._fd)
        self._fd = None

    def __enter__(self) -> "DataDirLock":
        if not self.acquire():
            raise RuntimeError(f"{self.path} is held by another process")
        return self

    def __exit__(self, *exc: object) -> None:
        self.release()


if sys.platform == "win32":
    import msvcrt

    def _lock(fd: int) -> None:
        os.lseek(fd, 0, os.SEEK_SET)
        msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)

    def _unlock(fd: int) -> None:
        os.lseek(fd, 0, os.SEEK_SET)
        msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
else:
    import fcntl

    def _lock(fd: int) -> None:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)

    def _unlock(fd: int) -> None:
        fcntl.flock(fd, fcntl.LOCK_UN)
