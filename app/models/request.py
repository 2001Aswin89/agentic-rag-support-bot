from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(
        ...,
        min_length=1,
        description="Customer's natural language question.",
    )
    session_id: str | None = Field(
        default=None,
        description="Optional session identifier for future conversation memory.",
    )