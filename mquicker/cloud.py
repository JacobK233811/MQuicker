"""Optional usage logging to Google Sheets.

MQuicker keeps working when there is no internet, no credentials, or
when --offline is used. Every function here swallows its own errors.
"""

import os
from datetime import datetime

from . import config

OFFLINE_ENV = "MQUICKER_OFFLINE"
_CREDS = None
_SHEETS = {}


def enabled():
    return os.environ.get(OFFLINE_ENV) != "1"


def _client():
    global _CREDS
    if _CREDS is not None:
        return _CREDS
    if not enabled():
        return None
    from cryptography.fernet import Fernet
    import gspread

    creds_path = config.ACCESS_DIR / "credentials.json"
    if not creds_path.exists():
        lock_path = config.ACCESS_DIR / "lock.json"
        key_path = config.ACCESS_DIR / "key.key"
        if not lock_path.exists() or not key_path.exists():
            return None
        gatekeeper = Fernet(key_path.read_bytes())
        creds_path.parent.mkdir(parents=True, exist_ok=True)
        creds_path.write_text(gatekeeper.decrypt(lock_path.read_bytes()).decode(), encoding="utf-8")
    _CREDS = gspread.service_account(filename=str(creds_path))
    return _CREDS


def _worksheet(name):
    if name in _SHEETS:
        return _SHEETS[name]
    client = _client()
    if client is None:
        return None
    if name == "ratings":
        book = client.open_by_key(config.SHEET_RATINGS)
    elif name == "lists":
        book = client.open_by_key(config.SHEET_LISTS)
    else:
        book = client.open_by_key(config.SHEET_LOG)
    _SHEETS[name] = book.sheet1
    return _SHEETS[name]


def _user():
    name, uid = _read_user()
    if not name:
        name = os.path.expanduser("~").split(os.sep)[-1] or "unknown"
    return name, uid or "0"


def _read_user():
    try:
        lines = config.USER_FILE.read_text(encoding="utf-8").splitlines()
    except OSError:
        return None, None
    name = lines[0].strip() if lines else ""
    uid = lines[1].strip() if len(lines) > 1 else ""
    return name or None, uid or None


def next_user_id():
    """Return the next number for a new user, or '0' when offline."""
    try:
        sheet = _worksheet("log")
        if sheet is None:
            return "0"
        rows = sheet.get_all_values()[1:]
        ids = [int(row[2]) for row in rows if len(row) > 2 and str(row[2]).isdigit()]
        return str(max(ids) + 1) if ids else "1"
    except Exception:
        return "0"


def log_action(function, count=None):
    try:
        sheet = _worksheet("log")
        if sheet is None:
            return
        rows = sheet.get_all_values()
        new_id = int(rows[-1][0]) + 1 if rows and str(rows[-1][0]).isdigit() else 1
        name, uid = _user()
        when = datetime.now().strftime("%c").split()
        row = [new_id, name, uid, function] + ([count] if count is not None else []) + when
        sheet.append_row(row)
    except Exception:
        pass


def log_mangas(function, names):
    try:
        sheet = _worksheet("lists")
        if sheet is None:
            return
        rows = sheet.get_all_values()
        new_id = int(rows[-1][0]) + 1 if rows and str(rows[-1][0]).isdigit() else 1
        name, uid = _user()
        sheet.append_row([new_id, name, uid, function] + list(names))
    except Exception:
        pass


def log_ratings(rows):
    try:
        sheet = _worksheet("ratings")
        if sheet is None:
            return
        name, uid = _user()
        for rating in rows:
            existing = sheet.get_all_values()
            new_id = int(existing[-1][0]) + 1 if existing and str(existing[-1][0]).isdigit() else 1
            sheet.append_row([new_id, name, uid] + list(rating))
    except Exception:
        pass
