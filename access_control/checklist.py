import json
from datetime import datetime


TIME_FORMAT = "%Y-%m-%d %H:%M"


def load_state(path):
    """점검할 사용자, 역할별 부서, 예외를 읽는다."""
    with open(path, encoding="utf-8") as json_file:
        return json.load(json_file)


def check_employed(users):
    """퇴사했는데 계정이 남아 있는 사용자를 찾는다."""
    problems = []
    for name, info in users.items():
        # ① 퇴사 여부를 확인한다.
        if not info["employed"]:
            problems.append(name)
    return problems


def check_expired(exceptions, now):
    """만료 시각이 지났거나 도달한 예외의 번호를 찾는다."""
    problems = []
    for exception in exceptions:
        expires_at = datetime.strptime(exception["expires"], TIME_FORMAT)
        # ② 만료 시각 정각도 만료로 처리한다.
        if expires_at <= now:
            problems.append(exception["id"])
    return problems


def check_dept(users, role_dept):
    """실제 부서와 역할이 속한 부서가 다른 사용자를 찾는다."""
    problems = []
    for name, info in users.items():
        # ③ 사용자 역할이 속한 부서를 확인한다.
        expected_dept = role_dept[info["role"]]
        if expected_dept != info["dept"]:
            problems.append(name)
    return problems


def run_checklist(state, now):
    """세 가지 점검의 이름과 문제 목록을 모은다."""
    users = state["users"]
    exceptions = state["exceptions"]
    role_dept = state["role_dept"]
    return [
        {"name": "퇴사자 계정 점검", "problems": check_employed(users)},
        {"name": "만료 예외 점검", "problems": check_expired(exceptions, now)},
        {"name": "부서와 역할 점검", "problems": check_dept(users, role_dept)},
    ]
