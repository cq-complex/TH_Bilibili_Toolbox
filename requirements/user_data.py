"""Paths and cleanup for data written by the toolbox."""

import json
import os
import re
import stat
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile
from threading import Lock

from .bili_auth import LOGIN_FILE


DATA_DIR = LOGIN_FILE.parent
PREFERENCES = DATA_DIR / "preferences.json"
PROJECT_DIR = Path(sys.executable).resolve().parent if getattr(sys, "frozen", False) else Path(__file__).resolve().parent.parent
_LOG_NAME = re.compile(r"User_[1-9][0-9]*_Fans_Real-time_Data\.txt", re.IGNORECASE)
_SNAPSHOT_NAME = re.compile(r"[1-9][0-9]*\.json")
# Versions before alpha.4 used NamedTemporaryFile without a custom prefix or suffix.
_LEGACY_TEMP_NAME = re.compile(r"tmp[a-z0-9_]{8}")
_lock = Lock()
_log_generation = 0


def load_preferences():
    try:
        preferences = json.loads(PREFERENCES.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return preferences if isinstance(preferences, dict) else {}


def save_preferences(preferences):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    pending = None
    try:
        with NamedTemporaryFile(mode="w", encoding="utf-8", dir=DATA_DIR,
                                prefix=".preferences-", suffix=".tmp", delete=False) as stream:
            pending = Path(stream.name)
            json.dump(preferences, stream, ensure_ascii=False)
        pending.replace(PREFERENCES)
    finally:
        if pending is not None:
            pending.unlink(missing_ok=True)


def log_generation():
    return _log_generation


def append_fan_log(uid, content, generation):
    with _lock:
        if generation != _log_generation:
            return False
        directory = DATA_DIR / "fan-logs"
        directory.mkdir(parents=True, exist_ok=True)
        path = directory / f"User_{uid}_Fans_Real-time_Data.txt"
        with path.open("a", encoding="utf-8") as stream:
            stream.write(content + "\n")
        return True


def _has_kind(path, test):
    info = path.lstat()
    reparse = getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
    return not reparse and test(info.st_mode)


def _collect(directory, matches, found, errors):
    try:
        if _has_kind(directory, stat.S_ISDIR):
            for path in directory.iterdir():
                if matches(path.name):
                    try:
                        if _has_kind(path, stat.S_ISREG):
                            found.add(path)
                    except FileNotFoundError:
                        continue
                    except OSError as error:
                        errors.append((path, error))
    except FileNotFoundError:
        pass
    except OSError as error:
        errors.append((directory, error))


def _managed_roots():
    bases = [Path.home() / ".local" / "share", Path.home() / "Library" / "Application Support"]
    bases.extend(Path(os.environ[name]) for name in ("LOCALAPPDATA", "APPDATA", "XDG_DATA_HOME")
                 if os.environ.get(name))
    return {DATA_DIR, *(base / DATA_DIR.name for base in bases)}


def find_data(extra_folders=()):
    """Find application files, including legacy logs in user-specified folders."""
    found, errors = set(), []
    for directory in _managed_roots():
        _collect(
            directory,
            lambda name: name in {"login.cookies", PREFERENCES.name}
            or re.fullmatch(r"\.(?:login|preferences)-[^/]+\.tmp", name)
            or _LEGACY_TEMP_NAME.fullmatch(name),
            found, errors,
        )
        try:
            if not _has_kind(directory, stat.S_ISDIR):
                continue
        except (FileNotFoundError, OSError):
            continue
        _collect(directory / "followers",
                 lambda name: _SNAPSHOT_NAME.fullmatch(name)
                 or re.fullmatch(r"\.snapshot-[^/]+\.tmp", name)
                 or _LEGACY_TEMP_NAME.fullmatch(name), found, errors)
        _collect(directory / "fan-logs", _LOG_NAME.fullmatch, found, errors)
    for directory in {PROJECT_DIR, Path.cwd(), *extra_folders}:
        _collect(directory, _LOG_NAME.fullmatch, found, errors)
    return sorted(found), errors


def clear_data(extra_folders=()):
    """Stop existing log writers, then remove the recognized data files."""
    global _log_generation
    with _lock:
        _log_generation += 1
        files, errors = find_data(extra_folders)
        removed = 0
        for path in files:
            try:
                if _has_kind(path.parent, stat.S_ISDIR) and _has_kind(path, stat.S_ISREG):
                    path.unlink()
                    removed += 1
            except FileNotFoundError:
                pass
            except OSError as error:
                errors.append((path, error))
    return removed, errors
