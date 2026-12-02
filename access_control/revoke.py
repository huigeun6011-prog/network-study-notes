import json


def remove_exception(exceptions, target_id):
    """지정한 번호의 예외를 지우고 성공 여부를 반환한다."""
    for exception in exceptions:
        if exception["id"] == target_id:
            exceptions.remove(exception)
            return True
    return False


def apply_plan(plan, users, roles, exceptions):
    """계획의 방법에 따라 실습 데이터를 변경한다."""
    if plan["method"] == "예외 삭제":
        remove_exception(exceptions, plan["target"])
    elif plan["method"] == "역할 해제":
        users[plan["target"]]["role"] = ""
    else:
        role_permissions = roles[plan["target"]]
        role_permissions.remove(plan["permission"])


def save_log(log, path):
    """회수 이력을 JSON으로 저장하고 건수를 반환한다."""
    with open(path, "w", encoding="utf-8") as log_file:
        json.dump(log, log_file, ensure_ascii=False, indent=2)
    return len(log)


def execute_revocation(plans, users, roles, exceptions, now):
    """실행할 수 있는 계획을 적용하고 각 계획의 결과를 반환한다."""
    log = []
    for plan in plans:
        # ① 승인 대기 중인 계획은 실행하지 않는다.
        if plan["approval"] == "승인 대기":
            result = "대기"
        else:
            # ② 회수 계획을 실습 데이터에 적용한다.
            apply_plan(plan, users, roles, exceptions)
            result = "실행"
        entry = {
            "time": now,
            "user": plan["user"],
            "permission": plan["permission"],
            "method": plan["method"],
            "approval": plan["approval"],
            "result": result,
        }
        log.append(entry)
    return log
