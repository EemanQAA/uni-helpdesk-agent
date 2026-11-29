from src.tools.tools import (
    lookup_fee_status,
    calculate_installments,
    draft_email
)


def test_lookup_fee_status():
    result = lookup_fee_status("S1001")
    assert result["ok"] is True
    assert result["data"]["cleared"] is False


def test_invalid_student_id():
    result = lookup_fee_status("ABC")
    assert result["ok"] is False


def test_installment_calculation():
    result = calculate_installments(60000, 4)
    assert result["ok"] is True
    assert result["data"]["schedule"] == [24000, 12000, 12000, 12000]
    assert result["data"]["total"] == 60000


def test_invalid_installment_duration():
    result = calculate_installments(60000, 5)
    assert result["ok"] is False


def test_email_requires_approval():
    result = draft_email(
        "S1001",
        "student@example.com",
        "Fee Reminder",
        "Please clear your fee."
    )
    assert result["ok"] is True
    assert result["data"]["status"] == "pending_approval"
    assert result["data"]["side_effect"] is False


def test_approved_email():
    result = draft_email(
        "S1001",
        "student@example.com",
        "Fee Reminder",
        "Please clear your fee.",
        approved=True
    )
    assert result["ok"] is True
    assert result["data"]["status"] == "sent"
    assert result["data"]["side_effect"] is True


def test_email_retry_limit():
    result = draft_email(
        "S1001",
        "student@example.com",
        "Fee Reminder",
        "Please clear your fee.",
        approved=True,
        max_retries=5
    )
    assert result["ok"] is False


def test_email_timeout():
    result = draft_email(
        "S1001",
        "student@example.com",
        "Fee Reminder",
        "Please clear your fee.",
        approved=True,
        timeout_seconds=1,
        max_retries=3,
        simulate_delay_seconds=3
    )
    assert result["ok"] is False
    assert result["attempts"] == 3
