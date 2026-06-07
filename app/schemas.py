from pydantic import BaseModel, Field
from typing import List


class EntityExtraction(BaseModel):
    """
    Structured output schema enforced by Instructor.
    """

    companies: List[str] = Field(
        default_factory=list,
        description="Explicit business or corporate entities mentioned in the text."
    )

    technologies: List[str] = Field(
        default_factory=list,
        description="Programming languages, frameworks, hardware architectures, or computing concepts."
    )

    sentiment_score: float = Field(
        default=0.0,
        description="Sentiment value between -1.0 and 1.0."
    )


class BenchmarkRequest(BaseModel):
    text: str = Field(
        ...,
        description="Raw text to process."
    )

    model_name: str = Field(
        ...,
        description="Ollama model identifier (e.g. llama3.2, phi3, mistral)."
    )