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
