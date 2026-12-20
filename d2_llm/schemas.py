
from pydantic import BaseModel, Field
from typing import Literal


class FeedbackResult(BaseModel):

    sentiment: Literal[
        "positive",
        "negative",
        "mixed"
    ]

    category: Literal[
        "delivery",
        "product",
        "service",
        "other"
    ]

    explanation: str = Field(
        min_length=1,
        max_length=300
    )