
---

## `docs/aws/AWS_ARCHITECTURE.md`

```md
# AWS Architecture

## Goal

Design the project so it can be deployed to AWS cleanly after local development is stable.

We will develop locally first, but every local component must have a clear AWS production equivalent.

## Development Strategy

This project follows a local-first, AWS-compatible strategy.

That means:

- We debug locally first
- We avoid unnecessary AWS usage during early development
- We use technologies that map cleanly to AWS services
- We keep AWS-specific details behind configuration or small infrastructure adapters
- We avoid rewrites during deployment

## Local-to-AWS Mapping

| Local Development | AWS Deployment |
|---|---|
| Local FastAPI with Uvicorn | FastAPI with Uvicorn on EC2 |
| Local PostgreSQL | RDS PostgreSQL |
| Local policy document through storage abstraction | S3 policy document through same abstraction |
| Local console/file logs | CloudWatch logs |
| `.env` secrets | `.env` on EC2 first, Secrets Manager optional later |
| ChromaDB local file store | ChromaDB on EC2 disk |

## AWS Services

| Service | Purpose |
|---|---|
| EC2 | Hosts the FastAPI + LangGraph backend |
| S3 | Stores policy PDF documents |
| RDS PostgreSQL | Stores order, order item, and delivery data |
| IAM | Controls least-privilege access |
| CloudWatch | Captures logs and basic monitoring |
| Secrets Manager | Optional later for production-grade secrets |

## Local Runtime Architecture

```text
User
  |
  v
FastAPI running locally
  |
  v
LangGraph Agent
  |
  |-- Policy Query -> Local Storage Adapter -> ChromaDB
  |
  |-- Order Query -> Local PostgreSQL
  |
  v
Gemini LLM
  |
  v
Guardrail Validation
  |
  v
API Response


## AWS Runtime Architecture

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
  |-- Policy Query -> S3 Storage Adapter -> ChromaDB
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