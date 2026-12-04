import os                                                            # 환경 변수를 읽는 도구
import requests                                                      # 인터넷으로 요청을 보내는 도구

URL = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"  # Gemini API 에 글을 보낼 주소
MODEL = "gemini-3.5-flash-lite"                                      # 쓸 모델 이름


def read_api_key():
    """실행 환경에서 Gemini API 키를 가져온다."""
    return os.getenv("GEMINI_API_KEY") or None


def call_llm(question):                                              # 질문 글을 받는 함수
    """Gemini API 에 질문을 보내 답 문장을 리턴한다. 키가 없거나 호출이 실패하면 빈 문자열("")."""
    api_key = read_api_key()                                         # 환경 변수에서 키를 읽는다
    if api_key is None:                                              # 키가 없으면
        print("[LLM 호출 실패] API 키 없음")                         # 호출하지 않고 알린다
        return ""                                                    # 빈 문자열을 리턴한다
    headers = {"Authorization": "Bearer " + api_key, "Content-Type": "application/json"}  # 키와 본문 형식을 적은 머리글
    body = {"model": MODEL, "temperature": 0, "messages": [{"role": "user", "content": question}]}  # 보낼 본문
    try:                                                             # 아래 요청을 해 본다
        response = requests.post(URL, headers=headers, json=body, timeout=30)  # Gemini API 에 POST 요청을 보낸다
    except requests.RequestException:                                # 인터넷이 끊기는 등 요청 자체가 실패하면
        print("[LLM 호출 실패] 인터넷 연결 오류")                    # 실패를 알린다
        return ""                                                    # 빈 문자열을 리턴한다
    if response.status_code != 200:                                  # 200(성공)이 아니면
        print("[LLM 호출 실패] 상태 코드", response.status_code)     # 429 면 1분 기다린 뒤 다시 실행한다
        return ""                                                    # 빈 문자열을 리턴한다
    data = response.json()                                           # 응답(JSON 글자)을 딕셔너리로 바꾼다
    return data["choices"][0]["message"]["content"]                  # 답 문장만 리턴한다
