from rbac import USERS


# 접수한 요청서는 실행 중에만 리스트에 남는다.
REQUESTS = []


def create_request(user, resource, action, until, reason, received_at):
    """접수하면 (True, 요청서), 접수할 수 없으면 (False, 이유)를 반환한다."""
    if user not in USERS:
        return False, "등록되지 않은 사용자"
    if reason == "":
        return False, "이유가 없음"
    # 같은 YYYY-MM-DD HH:MM 형식이므로 문자열을 비교한다.
    if until <= received_at:
        return False, "만료 시각이 이미 지났음"

    request = {
        "id": len(REQUESTS) + 1,
        "user": user,
        "resource": resource,
        "action": action,
        "permission": f"{resource}:{action}",
        "until": until,
        "reason": reason,
        "requested_at": received_at,
        "status": "reviewing",
    }
    REQUESTS.append(request)
    return True, request
