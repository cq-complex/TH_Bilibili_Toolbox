"""Compare observed follower UIDs for the authenticated Bilibili account."""

import json
from datetime import datetime, timezone
from pathlib import Path
from tempfile import NamedTemporaryFile
from threading import Lock
from time import sleep

from .bili_api import APIError, api_data
from .bili_auth import LOGIN_FILE, NAV_ENDPOINT


SNAPSHOT_DIR = LOGIN_FILE.parent / "followers"
FANS_ENDPOINT = "https://api.bilibili.com/x/relation/fans"
PAGE_SIZE = 50
collection_lock = Lock()


def _is_uid(value):
    return type(value) is int and value > 0


def fetch_followers(get, headers, uid):
    """Collect the UIDs the API makes available, independent of its reported total."""
    params = {"vmid": uid, "ps": PAGE_SIZE, "pn": 1}
    headers = {**headers, "Referer": f"https://space.bilibili.com/{uid}/fans/fans"}
    followers = set()
    cursors = set()
    while True:
        page = api_data(get(FANS_ENDPOINT, headers=headers, params=params.copy(), timeout=8))
        items = page.get("list")
        if items is None and "list" in page:
            items = []
        if not isinstance(items, list):
            raise APIError("粉丝列表无效 / Invalid follower list")
        page_uids = set()
        for item in items:
            mid = item.get("mid") if isinstance(item, dict) else None
            if not _is_uid(mid):
                raise APIError("粉丝 UID 缺失或无效 / Missing or invalid follower UID")
            page_uids.add(mid)
        new_uids = page_uids - followers
        followers.update(new_uids)
        if not items:
            return followers

        cursor = page.get("offset")
        if isinstance(cursor, str) and cursor and cursor != "rcmd":
            if cursor in cursors:
                return followers
            cursors.add(cursor)
            params["offset"] = cursor
        elif "offset" in params or not new_uids:
            return followers
        params["pn"] += 1
        sleep(0.3)


def _load_previous(path, uid):
    try:
        record = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return None
    except ValueError as error:
        raise APIError("本地粉丝快照无法读取 / Invalid saved follower snapshot") from error
    if not isinstance(record, dict) or record.get("account_uid") != uid:
        raise APIError("本地快照与当前账号不匹配 / Saved snapshot account mismatch")
    uids = record.get("follower_uids")
    if (not isinstance(uids, list) or not all(_is_uid(mid) for mid in uids)
            or not isinstance(record.get("collected_at"), str)
            or len(uids) != len(set(uids))):
        raise APIError("本地粉丝快照格式异常 / Invalid saved follower snapshot")
    return record


def _save_snapshot(path, record):
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    temp = None
    try:
        with NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                prefix=".snapshot-", suffix=".tmp", delete=False) as file:
            temp = Path(file.name)
            json.dump(record, file, ensure_ascii=False, indent=2)
            file.write("\n")
        temp.replace(path)
    finally:
        if temp is not None:
            temp.unlink(missing_ok=True)


def collect_follower_changes(get, headers):
    """Save the observed UID list and unverified differences from the prior scan."""
    if not collection_lock.acquire(blocking=False):
        raise APIError("粉丝采集已在运行 / A follower collection is already running")
    try:
        account = api_data(get(NAV_ENDPOINT, headers=headers, timeout=8))
        uid = account.get("mid")
        if not account.get("isLogin") or not _is_uid(uid):
            raise APIError("请先登录哔哩哔哩 / Sign in to Bilibili first")
        path = SNAPSHOT_DIR / f"{uid}.json"
        previous = _load_previous(path, uid)
        followers = fetch_followers(get, headers, uid)
        old_uids = set(previous["follower_uids"]) if previous is not None else followers
        record = {
            "account_uid": uid,
            "collected_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "previous_collected_at": previous["collected_at"] if previous is not None else None,
            "follower_uids": sorted(followers),
            "suspected_new_follower_uids": sorted(followers - old_uids),
            "suspected_unfollowed_uids": sorted(old_uids - followers),
        }
        _save_snapshot(path, record)
        return path, record
    finally:
        collection_lock.release()
