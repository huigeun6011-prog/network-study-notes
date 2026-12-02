def exception_id(source):
    """예외 출처 문자열에서 번호를 꺼낸다."""
    number_text = source.replace("예외 ", "")
    number_text = number_text.replace("번", "")
    return int(number_text)


def count_users_by_role(users):
    """재직 여부와 관계없이 역할별 사용자 수를 센다."""
    counts = {}
    for info in users.values():
        role = info["role"]
        counts[role] = counts.get(role, 0) + 1
    return counts


def make_plan(finding, method, target, impact):
    """회수 대상을 복사해 회수 방법, 대상, 영향을 기록한다."""
    plan = finding.copy()
    plan["method"] = method
    plan["target"] = target
    plan["impact"] = impact
    return plan


def build_plan(finding, method, users, roles, role_counts):
    """회수 방법에 맞게 대상과 영향 범위를 계산한다."""
    info = users[finding["user"]]
    if method == "예외 삭제":
        target = exception_id(finding["source"])
        return make_plan(finding, method, target, 1)
    if method == "역할 해제":
        role_permissions = roles[info["role"]]
        return make_plan(finding, method, finding["user"], len(role_permissions))

    # 역할에서 권한 하나를 빼면 그 역할을 가진 사용자마다 한 건씩 영향을 받는다.
    impact = role_counts[info["role"]]
    return make_plan(finding, method, info["role"], impact)


def plan_revocation(findings, users, roles):
    """회수 대상마다 실행 전에 검토할 계획을 만든다."""
    role_counts = count_users_by_role(users)
    plans = []
    for finding in findings:
        info = users[finding["user"]]
        if "예외" in finding["source"]:
            method = "예외 삭제"
        elif not info["employed"]:
            method = "역할 해제"
        else:
            method = "역할에서 권한 빼기"
        plan = build_plan(finding, method, users, roles, role_counts)
        plans.append(plan)
    return plans
