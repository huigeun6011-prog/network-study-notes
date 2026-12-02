---
layout: post
title: "역할 권한이 없을 때 정산 조회가 허용되는 경우"
date: 2026-12-02
lab: 1
unit: 1
---

## 문제

영업 역할인 `seoyeon`이 평소에는 할 수 없는 정산 조회를 잠시 해야 한다.

## 선택과 이유

역할 권한을 먼저 확인하고, 거부 사유가 권한 없음일 때만 예외를 확인한다. 정산 조회가 필요한 동안만 허용하고, 퇴사한 계정은 예외를 보기 전에 거부하는 순서다.

## 검증 결과

실습 예제에서 같은 정산 조회 요청을 예외 만료 전후로 비교했다.

~~~text
16:20 seoyeon SETTLE QUERY -> True 예외 1번
18:05 seoyeon SETTLE QUERY -> False 권한 없음
~~~

[권한 판정 코드]({{ '/access_control/policy.py' | relative_url }})
