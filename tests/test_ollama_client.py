from unittest.mock import patch, MagicMock
import pytest
from app.models import TestCase as AITestCase
from app.ollama_client import generate_test_case
from pydantic import ValidationError

def test_generate_test_case_with_mock():

    mock_response = MagicMock()

    mock_response.message.content = """
    {
        "test_id": "TC_001",
        "title": "Valid Login",
        "steps": [
            "Open login screen",
            "Enter valid credentials",
            "Tap Login"
        ],
        "expected_result": "User navigates to home screen"
    }
    """

    with patch("app.ollama_client.chat",
               return_value=mock_response):

        result = generate_test_case(
            "User can log in using valid credentials."
        )

    assert isinstance(result, AITestCase)
    assert result.test_id == "TC_001"
    assert result.title == "Valid Login"
    assert len(result.steps) == 3
    assert result.expected_result == "User navigates to home screen"


def test_generate_test_case_with_invalid_response():

    mock_response = MagicMock()

    mock_response.message.content = """
    {
    "test_id": "TC_001",
    "title": "Valid Login",
    "steps": ["Enter incorrect password"]
    }
    """

    with patch("app.ollama_client.chat",
               return_value=mock_response):

        with pytest.raises(ValidationError) as exc_info:
            generate_test_case(
                "Invalid credentials must not allow login."
            )

        errors = exc_info.value.errors()

        assert len(errors) == 1
        assert errors[0]["loc"] == ("expected_result",)
        assert errors[0]["type"] == "missing"


def test_generate_test_case_with_malformed_json():

    mock_response = MagicMock()

    mock_response.message.content = """
    {
        "test_id": "TC_001",
        "title": "Valid Login",
        "steps": ["Enter credentials"],
        "expected_result": "Login successful",
    }
    """

    with patch("app.ollama_client.chat",
               return_value=mock_response):
        with pytest.raises(ValidationError) as exc_info:
            generate_test_case(
                "User can log with valid credentials."
            )

    errors = exc_info.value.errors()

    assert len(errors) == 1
    assert errors[0]["type"] == "json_invalid"