# 실습 4-1과 4-2에서 사용할 고정 회수 대상이다.


def load_to_revoke():
    """수업에서 제공한 회수 대상 8건을 반환한다."""
    to_revoke = [
        {
            "user": "junho",
            "permission": "SALES:QUERY",
            "source": "역할 finance",
            "employed": True,
            "reasons": ["90일 넘게 안 씀(이력 없음 포함)"],
        },
        {
            "user": "dami",
            "permission": "SALES:QUERY",
            "source": "역할 sales",
            "employed": False,
            "reasons": ["퇴사한 계정"],
        },
        {
            "user": "dami",
            "permission": "SALES:CHANGE",
            "source": "역할 sales",
            "employed": False,
            "reasons": ["퇴사한 계정", "90일 넘게 안 씀(이력 없음 포함)"],
        },
        {
            "user": "seoyeon",
            "permission": "SETTLE:QUERY",
            "source": "예외 1번",
            "employed": True,
            "expires": "2026-10-22 18:00",
            "reasons": ["만료된 예외", "90일 넘게 안 씀(이력 없음 포함)"],
        },
        {
            "user": "junho",
            "permission": "SALES:CHANGE",
            "source": "예외 2번",
            "employed": True,
            "expires": "2026-10-20 18:00",
            "reasons": ["만료된 예외", "90일 넘게 안 씀(이력 없음 포함)"],
        },
        {
            "user": "dami",
            "permission": "SALES:QUERY",
            "source": "예외 3번",
            "employed": False,
            "expires": "2026-10-31 18:00",
            "reasons": ["퇴사한 계정"],
        },
        {
            "user": "batch-night",
            "permission": "SALES:QUERY",
            "source": "예외 4번",
            "employed": True,
            "expires": "2026-10-23 09:00",
            "reasons": ["만료된 예외", "90일 넘게 안 씀(이력 없음 포함)"],
        },
        {
            "user": "gaeun",
            "permission": "SETTLE:QUERY",
            "source": "예외 5번",
            "employed": True,
            "expires": "2026-10-22 12:00",
            "reasons": ["만료된 예외", "90일 넘게 안 씀(이력 없음 포함)"],
        },
    ]
    return to_revoke
