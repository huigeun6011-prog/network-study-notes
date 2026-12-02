from config_loader import load_json


def load_sensitive(path):
    """민감한 권한 목록을 불러온다."""
    return load_json(path, [])


def plan_key(plan):
    """승인 결정을 찾을 사용자와 권한을 하나의 키로 묶는다."""
    user = plan["user"]
    permission = plan["permission"]
    return f"{user}:{permission}"


def needs_approval(plan, sensitive):
    """민감한 권한이거나 영향이 두 건 이상인지 확인한다."""
    is_sensitive = plan["permission"] in sensitive
    is_big_impact = plan["impact"] >= 2
    # ① 두 기준 가운데 하나라도 충족하는지 반환한다.
    return is_sensitive or is_big_impact


def mark_approvals(plans, sensitive, decisions):
    """회수 계획을 복사하고 승인 상태를 기록한다."""
    results = []
    for plan in plans:
        item = plan.copy()
        key = plan_key(plan)
        # ② 보안 책임자의 승인 결정을 가져온다.
        decision = decisions.get(key, None)
        needs = needs_approval(plan, sensitive)
        if not needs:
            item["approval"] = "승인 불필요"
        elif decision == "승인":
            item["approval"] = "승인됨"
        else:
            item["approval"] = "승인 대기"
        results.append(item)
    return results
