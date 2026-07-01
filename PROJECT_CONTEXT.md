# Project Context

## Project Name

Agentic RAG Support Bot

## Goal

Build an AI customer support backend that answers e-commerce customer questions using verified sources.

The system will:
- Answer policy questions from policy documents
- Answer order questions from an orders database
- Route each question to the correct source
- Validate that answers are grounded in retrieved facts
- Expose everything through a FastAPI REST API
- Use AWS from the beginning, not as a later migration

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
- PostgreSQL on AWS RDS
- AWS S3
- AWS EC2
- LangSmith
- Pydantic

## Important Decision

We will not build with local SQLite or local policy files and swap later.

From the beginning:
- Policy documents live in S3
- Order data lives in RDS PostgreSQL
- The app is designed to run on EC2
- ChromaDB remains local file storage because OpenSearch has no practical free tier for this project

## Source Documents

This project is based on:
- Agentic RAG Support Bot implementation plan
- AWS Free Tier Swaps — Agentic Support Bot