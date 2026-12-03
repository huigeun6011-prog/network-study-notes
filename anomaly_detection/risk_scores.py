import json                                        # 점수를 JSON 파일로 쓰기 위해 json 을 불러온다
import pandas as pd                                    # 판다스를 pd 라는 짧은 이름으로 불러온다
from access_detection import pick_server_failures, pick_suspicious, judge_failure  # Lab 2 Unit 3 핵심 탐지 함수를 불러온다

RISK_INPUTS_PATH = "risk_inputs.json"  # 고정 시나리오 입력 파일

RISK_PATH = "unit05_risk_scores.json"                   # 점수를 저장할 파일 이름
HIGH_LIMIT = 60                                        # 점수가 이 값 이상이면 high
MID_LIMIT = 35                                         # 점수가 이 값 이상이면 mid, 그보다 낮으면 low
WEIGHTS = {"퇴사한 계정": 60, "권한 없음": 20, "규칙은 허용인데 서버가 거절": 10,
           "업무 시간 밖 로그인": 15, "평소와 다른 IP": 20, "대량 다운로드": 25,
           "경로 스캔": 30, "여러 로그 연결": 30}      # 탐지된 규칙마다 점수
SERVER_RULES = {"퇴사한 계정": "퇴사한 계정", "권한 없음": "권한 없음", "허용": "규칙은 허용인데 서버가 거절"}  # 서버 판정 이유를 규칙 이름으로 바꾼다


def add_finding(findings, entity, rule):               # 리스트 · 대상 · 규칙 이름을 받는 함수
    """대상과 탐지된 규칙을 한 건 추가하되 같은 건은 한 번만 추가한다.
    같은 규칙이 여러 이벤트에 해당해도 점수가 중복되지 않게 할 때 쓴다.
    """
    finding = {"entity": entity, "rule": rule}         # 대상과 규칙을 딕셔너리로 만든다
    if finding not in findings:                        # 아직 없는 건이면
        findings.append(finding)                       # 리스트에 추가한다


def collect_findings(events, risk_inputs_path=RISK_INPUTS_PATH):
    """핵심 서버 탐지와 고정 시나리오 입력을 (대상, 규칙) 목록으로 모은다."""
    findings = []
    server_failures = pick_server_failures(events)
    suspicious = pick_suspicious(server_failures)
    for event in suspicious.to_dict("records"):
        reason, priority = judge_failure(event["user"], event["action"])
        add_finding(findings, event["user"], SERVER_RULES.get(reason, reason))

    with open(risk_inputs_path, encoding="utf-8") as file:
        risk_inputs = json.load(file)
    for item in risk_inputs:
        add_finding(findings, item["entity"], item["rule"])
    return findings


def score_findings(findings):                          # 탐지된 규칙 리스트를 받는 함수
    """대상마다 탐지된 규칙의 점수를 더해 점수가 높은 순으로 정렬한다.
    어느 대상부터 볼지 순서를 정할 때 쓴다.
    """
    findings_table = pd.DataFrame(findings)            # 딕셔너리 리스트를 표로 만든다
    # ① findings_table 의 "rule" 열에 .map(WEIGHTS) 를 붙여 규칙마다 점수를 구해 points 에 담는다   # ← 이 주석 바로 아래 줄에 씁니다 (4칸)
    points = findings_table["rule"].map(WEIGHTS)
    findings_table["points"] = points                  # 표에 points 열을 붙인다
    grouped = findings_table.groupby("entity")         # entity 가 같은 행끼리 그룹으로 만든다
    # ② grouped 에서 "points" 열을 골라 .sum() 을 붙여 그룹마다 합계를 구해 totals 에 담는다   # ← 이 주석 바로 아래 줄에 씁니다 (4칸)
    totals = grouped["points"].sum()
    totals = totals.sort_values(ascending=False)       # 점수가 높은 순으로 정렬한다
    return totals                                      # 대상별 점수를 리턴한다


def make_grade(score):                                 # 점수를 받는 함수
    """점수로 high · mid · low 등급을 정한다.
    점수가 높은 대상부터 먼저 보게 할 때 쓴다.
    """
    if score >= HIGH_LIMIT:                            # 점수가 high 기준 이상이면
        return "high"                                  # high 이다
    if score >= MID_LIMIT:                             # 점수가 mid 기준 이상이면
        return "mid"                                   # mid 이다
    return "low"                                       # 둘 다 아니면 low 이다


def collect_reasons(findings):                         # 탐지된 규칙 리스트를 받는 함수
    """대상마다 탐지된 규칙 이름을 모아 딕셔너리로 만든다.
    왜 그 등급인지 이유를 함께 저장할 때 쓴다.
    """
    reasons = {}                                       # 대상 → 규칙 이름 리스트 딕셔너리
    for finding in findings:                           # 탐지된 규칙을 하나씩 꺼낸다
        entity = finding["entity"]                     # 그 건의 대상
        if entity not in reasons:                      # 처음 나온 대상이면
            reasons[entity] = []                       # 빈 리스트를 만든다
        reasons[entity].append(finding["rule"])        # 그 대상의 규칙 이름을 추가한다
    return reasons                                     # 대상별 규칙 이름을 리턴한다


def make_records(totals, reasons):                     # 대상별 점수와 이유를 받는 함수
    """대상마다 점수 · 등급 · 이유를 담은 딕셔너리 리스트를 만든다.
    담당자가 읽을 파일의 내용을 만들 때 쓴다.
    """
    records = []                                       # 기록을 담을 빈 리스트
    for entity, score in totals.items():               # 대상과 점수를 한 쌍씩 꺼낸다
        grade = make_grade(score)                      # 점수로 등급을 정한다
        record = {"entity": entity, "score": int(score), "grade": grade, "reasons": reasons[entity]}  # 대상 · 점수 · 등급 · 이유를 딕셔너리로 만든다 (int 는 판다스 숫자를 파이썬 정수로 바꾼다)
        records.append(record)                         # 기록을 리스트에 추가한다
    return records                                     # 기록 리스트를 리턴한다


def save_records(records, path):                       # 기록 리스트와 파일 경로를 받는 함수
    """기록 리스트를 JSON 파일로 저장하고 저장한 건수를 리턴한다.
    담당자와 다른 프로그램이 같은 파일을 읽게 할 때 쓴다.
    """
    with open(path, "w", encoding="utf-8") as file:    # path 파일을 쓰기 모드로 연다
        json.dump(records, file, ensure_ascii=False, indent=2)  # 한글은 그대로, 줄을 나눠 저장한다
    saved_count = len(records)                         # 저장한 기록이 몇 건인지 센다
    return saved_count                                 # 저장한 건수를 리턴한다
