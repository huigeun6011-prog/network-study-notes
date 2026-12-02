from datetime import datetime

from config_loader import load_json
from exception_policy import TIME_FORMAT


def load_last_used():
    """사용자와 권한별로 마지막 사용 시각을 모은다."""
    last_used_map = {}
    for log in load_json("config/access_log.json", []):
        user = log["user"]
        permission = log["permission"]
        key = f"{user}:{permission}"
        last_used_map[key] = log["last_used"]
    return last_used_map


def make_unused(entry, used_text):
    """권한을 복사하고 마지막 사용 시각을 더한다."""
    unused_entry = entry.copy()
    unused_entry["last_used"] = used_text
    return unused_entry


def days_since(used_text, now):
    """마지막으로 사용한 뒤 지난 일수를 구한다."""
    used_at = datetime.strptime(used_text, TIME_FORMAT)
    return (now - used_at).days


def find_unused(access_list, last_used_map, now, limit_days):
    """사용 이력이 없거나 기준 일수를 넘긴 권한을 반환한다."""
    unused = []
    for entry in access_list:
        user = entry["user"]
        permission = entry["permission"]
        key = f"{user}:{permission}"
        # ① 마지막 사용 시각을 찾는다.
        used_text = last_used_map.get(key, None)

        if used_text is None:
            unused_entry = make_unused(entry, None)
            unused.append(unused_entry)
        # ② 사용 이력이 있으면 기준 일수와 비교한다.
        elif days_since(used_text, now) > limit_days:
            unused_entry = make_unused(entry, used_text)
            unused.append(unused_entry)
    return unused
