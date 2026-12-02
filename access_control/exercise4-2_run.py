from datetime import datetime

from config_loader import load_json
from exception_policy import EXCEPTIONS, TIME_FORMAT
from policy import evaluate_access
from rbac import USERS, ROLES
from revoke import execute_revocation, save_log
from revoke_approve import load_sensitive, mark_approvals
from revoke_input import load_to_revoke
from revoke_plan import plan_revocation


NOW_TEXT = "2026-10-30 10:00"
NOW = datetime.strptime(NOW_TEXT, TIME_FORMAT)
DECISIONS = {"dami:SALES:QUERY": "승인", "dami:SALES:CHANGE": "승인"}
LOG_PATH = "revocation_log.json"


def judge(plan):
    """회수 계획의 사용자와 권한을 판정하고 결과를 문자열로 만든다."""
    resource, action = plan["permission"].split(":")
    is_allowed, reason = evaluate_access(plan["user"], resource, action, NOW)
    if is_allowed:
        return f"허용({reason})"
    return f"거부({reason})"


def judge_all(plans):
    """계획 순서대로 접근 판정 결과를 모은다."""
    results = []
    for plan in plans:
        results.append(judge(plan))
    return results


def main():
    plans = plan_revocation(load_to_revoke(), USERS, ROLES)
    sensitive = load_sensitive("config/sensitive.json")
    plans = mark_approvals(plans, sensitive, DECISIONS)

    # 같은 메모리의 예제 데이터로 회수 전후를 판정한다.
    before = judge_all(plans)
    log = execute_revocation(plans, USERS, ROLES, EXCEPTIONS, NOW_TEXT)
    after = judge_all(plans)

    print("--- 단계 1: 실행 - 회수 결과")
    executed_count = 0
    for entry in log:
        print(entry["user"], entry["permission"], "|", entry["method"], "|", entry["result"])
        if entry["result"] == "실행":
            executed_count += 1
    print("실행", executed_count, "건, 대기", len(log) - executed_count, "건")

    print("--- 단계 2: 확인 - 회수 전후의 판정")
    for plan, before_verdict, after_verdict in zip(plans, before, after):
        mark = "그대로"
        if before_verdict != after_verdict:
            mark = "바뀜"
        print(plan["user"], plan["permission"], "|", before_verdict, "->", after_verdict, "|", mark)

    print("--- 단계 3: 저장 - 회수 이력")
    count = save_log(log, LOG_PATH)
    saved = load_json(LOG_PATH, [])
    first = saved[0]
    print("저장", count, "건, 다시 읽은 건수", len(saved), "건, 첫 이력:", first["user"], first["permission"], first["result"])


if __name__ == "__main__":
    main()
