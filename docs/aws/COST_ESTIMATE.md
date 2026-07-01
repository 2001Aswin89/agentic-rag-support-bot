
---

## `docs/aws/COST_ESTIMATE.md`

```md
# AWS Cost Estimate

## Goal

Keep this project Free Tier friendly wherever possible.

## Services

| Service | Free Tier Friendly | Risk |
|---|---:|---|
| EC2 t2.micro / t3.micro | Yes | Leaving multiple instances running |
| RDS PostgreSQL db.t3.micro | Yes | Running more than one DB instance |
| S3 | Yes | Large uploads or public access mistakes |
| IAM | Yes | No cost |
| CloudWatch | Partially | High log volume |
| Secrets Manager | Limited/possibly paid | Use later only if needed |

## Important Cost Rules

- Run only one EC2 instance.
- Run only one RDS instance.
- Stop/delete unused resources.
- Do not use OpenSearch because it is not free-tier friendly.
- Keep S3 files small.
- Avoid high-volume CloudWatch logs.

## Cleanup Checklist

When pausing the project:

- Stop EC2
- Stop RDS if not needed
- Delete test S3 objects if unnecessary
- Check AWS Billing Dashboard
- Check Free Tier usage page