"""Fee and installment tools for Northfield University Help-Desk Agent."""

import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
STUDENTS_FILE = ROOT / "data" / "mock" / "students.json"


def lookup_fee_status(student_id: str) -> dict:
    """Retrieve a student's tuition fee status and clearance eligibility."""

    try:
        if not isinstance(student_id, str):
            return {"ok": False, "error": "Invalid student ID. Expected S followed by 4 digits."}

        student_id = student_id.strip()

        if (
            len(student_id) != 5
            or not student_id.startswith("S")
            or not student_id[1:].isdigit()
        ):
            return {"ok": False, "error": "Invalid student ID. Expected S followed by 4 digits."}

        if not STUDENTS_FILE.exists():
            return {"ok": False, "error": "Student records file was not found."}

        with open(STUDENTS_FILE, "r", encoding="utf-8") as file:
            students = json.load(file).get("students", [])

        for student in students:
            if student.get("student_id") == student_id:
                dues = student.get("tuition_dues", 0)
                extension = student.get("extension_status", "none")
                plan = student.get("installment_plan")

                if (
                    isinstance(dues, bool)
                    or not isinstance(dues, (int, float))
                    or dues < 0
                ):
                    return {"ok": False, "error": "Invalid tuition record."}

                approved_extension = extension == "approved"

                approved_plan = (
                    isinstance(plan, dict)
                    and plan.get("status") == "approved"
                    and plan.get("first_installment_paid") is True
                )

                cleared = (
                    dues == 0
                    or approved_extension
                    or approved_plan
                )

                return {
                    "ok": True,
                    "data": {
                        "student_id": student_id,
                        "tuition_dues": dues,
                        "extension_status": extension,
                        "installment_plan": plan,
                        "hostel_dues": student.get("hostel_dues", 0),
                        "cleared": cleared
                    }
                }

        return {"ok": False, "error": "Student not found."}

    except Exception:
        return {"ok": False, "error": "Unable to retrieve fee status."}


def calculate_installments(amount, months) -> dict:
    """Calculate installments with at least 40% paid in the first month."""

    try:
        if (
            isinstance(amount, bool)
            or not isinstance(amount, (int, float))
            or not math.isfinite(amount)
            or amount <= 0
        ):
            return {"ok": False, "error": "Amount must be a positive number."}

        if (
            isinstance(months, bool)
            or not isinstance(months, int)
            or not 1 <= months <= 4
        ):
            return {"ok": False, "error": "Duration must be between 1 and 4 months."}

        if months == 1:
            schedule = [amount]
        else:
            first = math.ceil(amount * 0.40)
            remaining = amount - first
            base, remainder = divmod(remaining, months - 1)

            schedule = [first]

            for index in range(months - 1):
                schedule.append(base + (1 if index < remainder else 0))

        return {
            "ok": True,
            "data": {
                "schedule": schedule,
                "total": sum(schedule),
                "months": months
            }
        }

    except Exception:
        return {"ok": False, "error": "Unable to calculate installments."}

def _mock_email_delivery(recipient, subject, body, delay_seconds=0):
    """Simulate email delivery for the university assignment."""
    import time

    if delay_seconds > 0:
        time.sleep(delay_seconds)

    return {
        "sent": True,
        "recipient": recipient,
        "subject": subject
    }


def draft_email(
    student_id: str,
    recipient: str,
    subject: str,
    body: str,
    approved: bool = False,
    timeout_seconds: int = 5,
    max_retries: int = 3,
    simulate_delay_seconds: int = 0
) -> dict:
    """Prepare an email and send it only after explicit approval."""

    from concurrent.futures import ThreadPoolExecutor, TimeoutError

    try:
        if not isinstance(student_id, str) or (
            len(student_id.strip()) != 5
            or not student_id.strip().startswith("S")
            or not student_id.strip()[1:].isdigit()
        ):
            return {"ok": False, "error": "Invalid student ID."}

        if not isinstance(recipient, str) or "@" not in recipient:
            return {"ok": False, "error": "Invalid recipient email address."}

        if not isinstance(subject, str) or not subject.strip():
            return {"ok": False, "error": "Email subject is required."}

        if not isinstance(body, str) or not body.strip():
            return {"ok": False, "error": "Email body is required."}

        if not isinstance(approved, bool):
            return {"ok": False, "error": "Approval must be true or false."}

        if (
            isinstance(timeout_seconds, bool)
            or not isinstance(timeout_seconds, int)
            or timeout_seconds < 1
        ):
            return {"ok": False, "error": "Timeout must be at least 1 second."}

        if (
            isinstance(max_retries, bool)
            or not isinstance(max_retries, int)
            or not 1 <= max_retries <= 3
        ):
            return {"ok": False, "error": "Retry limit must be between 1 and 3."}

        if (
            isinstance(simulate_delay_seconds, bool)
            or not isinstance(simulate_delay_seconds, int)
            or simulate_delay_seconds < 0
        ):
            return {"ok": False, "error": "Invalid delivery delay."}

        email_draft = {
            "student_id": student_id.strip(),
            "recipient": recipient.strip(),
            "subject": subject.strip(),
            "body": body.strip()
        }

        if not approved:
            return {
                "ok": True,
                "data": {
                    "draft": email_draft,
                    "status": "pending_approval",
                    "requires_approval": True,
                    "side_effect": False,
                    "message": "Email draft created. Explicit approval is required before sending."
                }
            }

        attempts = 0

        while attempts < max_retries:
            attempts += 1
            executor = ThreadPoolExecutor(max_workers=1)

            future = executor.submit(
                _mock_email_delivery,
                recipient.strip(),
                subject.strip(),
                body.strip(),
                simulate_delay_seconds
            )

            try:
                result = future.result(timeout=timeout_seconds)
                executor.shutdown(wait=False)

                return {
                    "ok": True,
                    "data": {
                        "draft": email_draft,
                        "status": "sent",
                        "approved": True,
                        "side_effect": True,
                        "attempts": attempts,
                        "delivery": result
                    }
                }

            except TimeoutError:
                future.cancel()
                executor.shutdown(wait=False, cancel_futures=True)

            except Exception:
                executor.shutdown(wait=False, cancel_futures=True)

        return {
            "ok": False,
            "error": "Email delivery failed after the maximum retry attempts.",
            "attempts": attempts
        }

    except Exception:
        return {"ok": False, "error": "Unable to prepare or send email."}

