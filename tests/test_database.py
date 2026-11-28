
from uuid import uuid4

from database import (
    init_db,
    register_user,
    login_user,
    save_assessment,
    get_history,
    get_assessment,
    get_dashboard_stats
)


init_db()

email = f"student_{uuid4().hex[:8]}@example.com"
password = "Student@123"


print("\n========== REGISTRATION ==========")

status, message = register_user(
    "Test Student",
    email,
    password
)

print(status, message)

assert status is True


print("\n========== LOGIN ==========")

user = login_user(email, password)

print(user)

assert user is not None


print("\n========== INVALID LOGIN ==========")

invalid_user = login_user(
    email,
    "wrongpassword"
)

assert invalid_user is None

print("Invalid password correctly rejected.")


print("\n========== SAVE HISTORY ==========")

sample_result = {
    "selected_role": "Generative AI Engineer",
    "skill_gap": {
        "match_percentage": 33.33
    },
    "final_report": "Sample career guidance report"
}

assessment_id = save_assessment(
    user["id"],
    sample_result
)

print("Assessment ID:", assessment_id)


print("\n========== VIEW HISTORY ==========")

history = get_history(user["id"])

print(history)

assert len(history) == 1


print("\n========== VIEW ASSESSMENT ==========")

result = get_assessment(
    user["id"],
    assessment_id
)

print(result)

assert result == sample_result


print("\n========== ACCESS CONTROL ==========")

assert get_assessment(-1, assessment_id) is None

print("Unauthorized assessment access rejected.")


print("\n========== DASHBOARD STATISTICS ==========")

print(get_dashboard_stats(user["id"]))


print("\n========== ALL DATABASE TESTS PASSED ==========")
