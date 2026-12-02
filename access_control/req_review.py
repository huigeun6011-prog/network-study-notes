def approve_request(request, approver):
    """검토 중인 요청서를 승인하고 처리자를 기록한다."""
    if request["status"] != "reviewing":
        return False, "검토 중이 아님"
    if request["user"] == approver:
        return False, "본인 요청은 처리할 수 없음"

    request["status"] = "approved"
    request["approver"] = approver
    return True, "승인"


def reject_request(request, approver):
    """검토 중인 요청서를 반려하고 처리자를 기록한다."""
    if request["status"] != "reviewing":
        return False, "검토 중이 아님"
    if request["user"] == approver:
        return False, "본인 요청은 처리할 수 없음"

    request["status"] = "rejected"
    request["approver"] = approver
    return True, "반려"
