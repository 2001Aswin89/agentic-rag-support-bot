
---

## `IMPLEMENTATION_PLAN.md`

```md
# Implementation Plan

## Updated Strategy

We will build locally first using AWS-compatible technologies, then deploy to AWS later.

This avoids unnecessary AWS cost and debugging friction during early development while keeping the final AWS deployment clean.

## Branch Flow

Main branches:

```text
main
dev
feature/*
docs/*
fix/*