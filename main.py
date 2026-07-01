from fastapi import FastAPI
from app.models.request import ChatRequest
from app.models.response import ChatResponse, HealthResponse

app = FastAPI(
    title="Agentic RAG Support Bot",
    description="AWS-backed AI customer support backend using FastAPI, LangGraph, RAG, and guardrails.",
    version="0.1.0",
)


@app.get("/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    return HealthResponse(
        status="ok",
        app="agentic-rag-support-bot",
        version="0.1.0",
    )


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    return ChatResponse(
        answer="FastAPI scaffold is working. Agent logic will be added in a later phase.",
        source="stub",
        intent="unknown",
        guardrail_passed=False,
        trace_url=None,
    )