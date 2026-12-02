from rbac import USERS, ROLES
from exception_policy import EXCEPTIONS


def role_entries(user, info):
    """사용자 한 명이 역할로 받은 권한을 한 건씩 목록으로 만든다."""
    role = info["role"]
    entries = []
    for permission in ROLES.get(role, []):
        entry = {
            "user": user,
            "permission": permission,
            "source": f"역할 {role}",
            "employed": info["employed"],
        }
        entries.append(entry)
    return entries


def build_access_list():
    """역할과 예외로 부여된 권한을 한 목록으로 모은다."""
    access_list = []
    for user, info in USERS.items():
        role_list = role_entries(user, info)
        # ① 한 사용자의 역할 권한 목록을 전체 목록에 이어 붙인다.
        access_list += role_list

    for exception in EXCEPTIONS:
        user = exception["user"]
        user_info = USERS[user]
        exception_id = exception["id"]
        entry = {
            "user": user,
            "permission": exception["permission"],
            "source": f"예외 {exception_id}번",
            "employed": user_info["employed"],
        }
        entry["expires"] = exception["expires"]
        # ② 예외 권한 한 건을 전체 목록에 추가한다.
        access_list.append(entry)

    return access_list
