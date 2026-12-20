
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Literal

from structured_output import classify_feedback


app = FastAPI(
    title="AI Feedback Classification API",
    description="Classifies customer feedback using a local LLM.",
    version="1.0.0"
)


class FeedbackRequest(BaseModel):

    feedback: str = Field(
        min_length=3,
        max_length=2000
    )


class FeedbackResponse(BaseModel):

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

    explanation: str


@app.get("/")
def home():

    return {
        "message": "AI Feedback Classification API is running."
    }


@app.get("/health")
def health():

    return {
        "status": "healthy"
    }


@app.post("/classify", response_model=FeedbackResponse)
def classify(request: FeedbackRequest):

    try:

        result = classify_feedback(request.feedback)

        return result

    except RuntimeError as error:

        raise HTTPException(
            status_code=503,
            detail=str(error)
        )