import pytest
from pydantic import ValidationError

from app.models import TestCase as AITestCase


def test_missing_expected_result():

    with pytest.raises(ValidationError):

        AITestCase(
            test_id="TC_001",
            title="Verify login with valid credentials",
            steps=[
                "Open login screen",
                "Enter valid username",
                "Enter valid password",
                "Tap Login button"
            ]
        )


def test_valid_test_case():
    test_case = AITestCase(
        test_id="TC_002",
        title="Verify login with valid credentials",
        steps=[
            "Open login screen",
            "Enter valid username",
            "Enter valid password",
            "Tap Login button"
        ],
        expected_result="User should successfully log in"
    )

    assert test_case.title == "Verify login with valid credentials"
    assert test_case.test_id == "TC_002"
    assert len(test_case.steps) == 4
    assert test_case.expected_result == "User should successfully log in"


def test_empty_fields():

    with pytest.raises(ValidationError) as exc_info:

        AITestCase(
            test_id="",
            title="",
            steps=[],
            expected_result=""
        )

    errors = exc_info.value.errors()

    print("\nValidation errors:")

    for error in errors:
        print(f"Field: {error['loc']}, Error: {error['msg']}")

    assert len(errors) == 4

    invalid_fields = {error["loc"][0] for error in errors}

    assert invalid_fields == {
        "test_id",
        "title",
        "steps",
        "expected_result"
    }

def test_whitespace_only_fields():

    with pytest.raises(ValidationError) as exc_info:
        AITestCase(
            test_id="   ",
            title="     ",
            steps=["open login screen"],
            expected_result="   "
        )

        errors = exc_info.value.errors()

        invalid_fields = {error["loc"][0] for error in errors}

        assert invalid_fields == {
            "test_id",
            "title",
            "expected_result"
        }

def test_invalid_individual_steps():

    with pytest.raises(ValidationError) as exc_info:
        AITestCase(
            test_id="TC_003",
            title="verify login functionality",
            steps=[
                "open login screen",
                "",
                "Enter password",
                "   "
            ],
            expected_result="User should successfully log in"
        )

        errors = exc_info.value.errors()

        for error in errors:
            print(f"Field: {error['loc']}, Error:"
                  f"{error['msg']}")

        assert len(errors) == 2

        invalid_locations = {error["loc"] for error in errors}

        assert invalid_locations == {
            ("steps", 1),
            ("steps", 3),
        }

