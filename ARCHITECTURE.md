
---

## `ARCHITECTURE.md`

```md
# Architecture

## Development vs Production

This project uses the same architecture shape in both local development and AWS deployment.

The goal is to avoid rewriting the application when moving to AWS.

## Local Development Architecture

```text
User
  |
  v
FastAPI running locally with Uvicorn
  |
  v
LangGraph Agent
  |
  |-- Intent Classifier
  |
  |-- Policy Query Path
  |     |
  |     |-- Local document loader / later S3 loader
  |     |-- ChromaDB vector store
  |
  |-- Order Query Path
  |     |
  |     |-- Local PostgreSQL
  |
  |-- Answer Generator
  |
  |-- Guardrail Validator
  |
  v
Structured API Response