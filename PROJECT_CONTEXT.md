# Project Context

## Project Name

Agentic RAG Support Bot

## Goal

Build a resume-worthy AI customer support backend that answers e-commerce customer questions using verified sources.

The system will:
- Answer policy questions from policy documents
- Answer order questions from an orders database
- Route each question to the correct source
- Validate that answers are grounded in retrieved facts
- Expose everything through a FastAPI REST API
- Be developed locally first using AWS-compatible technologies
- Be deployed to AWS after the core system is stable

## Development Strategy

We will use a local-first, AWS-compatible development approach.

This means we will build and test locally first, but we will avoid local-only technologies that create painful rewrites later.

Allowed local development choices:

- Local PostgreSQL instead of AWS RDS PostgreSQL during development
- Local FastAPI/Uvicorn instead of EC2 during development
- Local document storage behind a storage interface before S3 integration
- Local console/file logging before CloudWatch integration
- Local ChromaDB because ChromaDB remains part of the final architecture

Not allowed:

- SQLite for the main order database
- Hardcoded local file paths inside business logic
- Code that assumes local-only storage
- Secrets committed to Git
- AWS-specific code scattered across business logic without abstraction

## Final AWS Architecture

| Service | Purpose |
|---|---|
| EC2 | Host FastAPI + LangGraph app |
| S3 | Store policy PDFs |
| RDS PostgreSQL | Store mock order data |
| IAM | Least-privilege AWS access |
| CloudWatch | Basic logs and monitoring |
| Secrets Manager | Optional later for production-style secret storage |

## Core Technologies

- Python
- FastAPI
- LangGraph
- Gemini API
- ChromaDB
- Sentence Transformers
- PostgreSQL
- AWS RDS PostgreSQL
- AWS S3
- AWS EC2
- LangSmith
- Pydantic

## Important Decision

We are not building a throwaway local app.

We are building an AWS-ready app locally.

The connection style, configuration style, schema, and code structure should remain compatible with AWS deployment.

Example:

```text
Local PostgreSQL DATABASE_URL:
postgresql://support_user:password@localhost:5432/support_bot

AWS RDS PostgreSQL DATABASE_URL:
postgresql://support_user:password@rds-endpoint:5432/support_bot