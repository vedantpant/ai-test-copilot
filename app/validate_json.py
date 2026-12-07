from pathlib import Path
from app.models import TestCase

json_file = Path("data/sample_testcase.json")

json_data = json_file.read_text(encoding="utf-8")

test_case = TestCase.model_validate_json(json_data)

print("JSON validation successful!")
print(test_case.model_dump_json(indent=2))