from ollama import chat
from app.models import TestCase

def generate_test_case(requirement: str) -> TestCase:

    response = chat(
        model="qwen3:8B",
        messages=[
            {
                "role": "user",
                "content": (
                    "Generate exactly one test case for this requirement: "
                    f"{requirement}. "
                    "Use only the stated requirements and return JSON."
                )
            }
        ],
        format=TestCase.model_json_schema()
    )

    test_case = TestCase.model_validate_json(response.message.content)

    return test_case

if __name__ == "__main__":

    requirement = (
        "A registered user can log in using a valid email and password. "
        "Successful login navigates to the home screen."
    )

    test_case = generate_test_case(requirement)

    print("LLM response validated successfully")

    print(test_case.model_dump_json(indent=2))