---
layout: post
title: "계정을 잠근 뒤에도 열린 세션을 확인하는 이유"
date: 2026-12-11
lab: 3
unit: 2
published: false
---

## 문제

계정을 잠가도 이미 로그인한 세션이 남아 있으면 계속 접근할 수 있다.

## 선택과 이유

접속을 막으려고 잠근 계정이므로, 잠금은 유지하고 열린 세션도 끊어야 한다고 판단했다.

## 검증 결과

실습에서 `junho`는 이미 잠겨 있었지만 열린 세션이 하나 있었고, 조치 뒤 다시 확인했을 때는 세션이 남은 잠긴 계정이 없었다.

```text
['junho']
빈틈이 남은 계정: []
```

[containment.py에서 확인한 처리 과정]({{ "/soar_response/containment.py" | relative_url }})
