from app.models import TestCase as AITestCase
import pytest
from pydantic import ValidationError

def test_valid_json():

    json_data = """
    {
        "test_id": "TC_001",
        "title": "Verify login with valid credentials",
        "steps": [
            "Open login screen",
            "Enter valid username",
            "Enter valid password",
            "Tap Login Button"
        ],
        "expected_result": "User should successfully log in"
    }
    """

    test_case = AITestCase.model_validate_json(json_data)

    assert test_case.test_id == "TC_001"
    assert test_case.title == "Verify login with valid credentials"
    assert len(test_case.steps) == 4
    assert test_case.expected_result == "User should successfully log in"


def test_json_missing_expected_result():

    json_data = """
    {
        "test_id": "TC_002",
        "title": "Verify login with valid credentials",
        "steps": [
            "Open login screen",
            "Enter valid username",
            "Enter valid password",
            "Tap Login Button"
        ]
    }
    """
    with pytest.raises(ValidationError) as exc_info:
        AITestCase.model_validate_json(json_data)

    errors = exc_info.value.errors()

    assert len(errors) == 1
    assert errors[0]["loc"] == ("expected_result",)
    assert errors[0]["type"] == "missing"

def test_malformed_json():

    json_data = """
    {
        "test_id": "TC_003",
        "title": "Verify login",
        "steps": ["Open login screen"],
        "expected_result": "Login successful",
    }
    """

    with pytest.raises(ValidationError) as exc_info:
        AITestCase.model_validate_json(json_data)

    errors = exc_info.value.errors()

    assert len(errors) == 1
    assert errors[0]["type"] == "json_invalid"


