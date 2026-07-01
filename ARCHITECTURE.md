# Architecture

## High-Level Flow

```text
User
  |
  v
FastAPI REST API
  |
  v
LangGraph Agent
  |
  |-- Intent Classifier
  |
  |-- Policy Query Path
  |     |
  |     |-- Download/read policy PDF from S3
  |     |-- Chunk + embed document text
  |     |-- Store/search vectors in ChromaDB
  |
  |-- Order Query Path
  |     |
  |     |-- Extract order ID
  |     |-- Query RDS PostgreSQL
  |
  |-- Answer Generator
  |
  |-- Guardrail Validator
  |
  v
Structured API Response