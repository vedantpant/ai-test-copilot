from pydantic import BaseModel, Field, StringConstraints
from typing import Annotated

NonEmptyString = Annotated[
    str,
    StringConstraints(
        strip_whitespace=True,
        min_length=1
    )
]

class TestCase(BaseModel):

    test_id: NonEmptyString
    title: NonEmptyString
    steps: list[NonEmptyString] = Field(min_length=1)
    expected_result: NonEmptyString