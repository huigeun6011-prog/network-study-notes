from datetime import datetime

from exception_policy import TIME_FORMAT


def find_stale(access_list, now):
    """퇴사했거나 만료된 권한을 이유와 함께 돌려준다."""
    stale = []
    for entry in access_list:
        expires = entry.get("expires")
        reason = ""

        if not entry["employed"]:
            reason = "퇴사한 계정"
        elif expires is not None:
            expires_at = datetime.strptime(expires, TIME_FORMAT)
            if expires_at <= now:
                reason = "만료된 예외"

        if reason:
            stale_entry = entry.copy()
            stale_entry["reason"] = reason
            stale.append(stale_entry)

    return stale
