from datetime import datetime

from checklist import TIME_FORMAT, load_state, run_checklist


NOW = datetime.strptime("2026-11-02 10:00", TIME_FORMAT)
state = load_state("config/week_state.json")

user_count = len(state["users"])
exception_count = len(state["exceptions"])
print("--- 단계 1: 점검 대상 - 사용자", user_count, "명 · 예외", exception_count, "개")

results = run_checklist(state, NOW)
print("--- 단계 2: 점검 결과")
for result in results:
    problems = result["problems"]
    if problems:
        status = "실패"
    else:
        status = "통과"
    print(result["name"], "|", status, "|", problems)
