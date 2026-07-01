# AWS Architecture

## Goal

Design the project around AWS from the beginning.

We will not build with local SQLite or local policy file storage and replace them later.

## AWS Services

| Service | Purpose |
|---|---|
| EC2 | Hosts the FastAPI + LangGraph backend |
| S3 | Stores policy PDF documents |
| RDS PostgreSQL | Stores order, order item, and delivery data |
| IAM | Controls least-privilege access |
| CloudWatch | Captures logs and basic monitoring |
| Secrets Manager | Optional later for production-grade secrets |

## Runtime Architecture

```text
User
  |
  v
EC2 Instance
  |
  v
FastAPI App
  |
  v
LangGraph Agent
  |
  |-- Policy Query -> S3 -> ChromaDB
  |
  |-- Order Query -> RDS PostgreSQL
  |
  v
Gemini LLM
  |
  v
Guardrail Validation
  |
  v
API Response