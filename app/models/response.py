from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str
    app: str
    version: str


class ChatResponse(BaseModel):
    answer: str
    source: str
    intent: str
    guardrail_passed: bool
    trace_url: str | None = None