
---

## `docs/aws/DEPLOYMENT_PLAN.md`

```md
# Deployment Plan

## Final Target

Deploy the FastAPI application on AWS EC2.

## Deployment Flow

```text
GitHub Repository
  |
  v
EC2 Instance
  |
  v
Clone Repo
  |
  v
Create Python Virtual Environment
  |
  v
Install Dependencies
  |
  v
Set Environment Variables
  |
  v
Run Uvicorn