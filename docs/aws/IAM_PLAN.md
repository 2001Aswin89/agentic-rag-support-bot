# IAM Plan

## Goal

Use least-privilege access.

Least privilege means each AWS user, role, or service gets only the permissions it needs.

## Local Development

For local development, we may use an IAM user with limited S3 access.

Required permissions:

- Read policy document from S3
- Optionally upload policy document to S3 during setup

## EC2 Runtime

For EC2, prefer an IAM role attached to the instance.

The EC2 app should be able to:

- Read the policy PDF from S3
- Write logs through normal system/CloudWatch configuration if needed

## S3 Permissions

The app needs:

```text
s3:GetObject