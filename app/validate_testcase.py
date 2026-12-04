from app.models import TestCase

test_case = TestCase(
    test_id="TC_001",
    title="Verify login with valid credentials",
    steps=[
        "Open login screen",
        "Enter valid username",
        "Enter valid password",
        "Tap Login button",
    ],
    expected_result="User should successfully log in"
)

print(test_case.model_dump_json(indent=2))