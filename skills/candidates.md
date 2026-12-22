# Candidate skills (not used yet)

> Last verified: 2026-12-21 · Level: web · Basis: the author's guide of that date, from docs and search results; no skill on this page was run on real work

These skills cover what Pocock does not. **None is proven here.** Test each on a real task, with and without it, before it moves to the [catalog](README.md). Read a skill before you install it: it runs with the agent's permissions.

[All skills](README.md) · [Conflicts](tradeoffs.md#known-conflicts)

## Design, Python, agents

| Scenario | Skill | Source | Do not use with |
|---|---|---|---|
| Backend architecture: database, cache, queue, scale | `system-design` | [TomDamri1](https://github.com/TomDamri1/AI-and-System-Design) | `codebase-design` |
| LLM architecture: agents, RAG, MCP, guardrails | `ai-engineering` | [TomDamri1](https://github.com/TomDamri1/AI-and-System-Design) | `system-design` |
| Python environment, lint and format | `uv`, `ruff` | [Astral](https://github.com/astral-sh/agent-plugins) | `ty`, if the project uses mypy |
| Build an MCP server | `mcp-builder-portable` | adapted from [Anthropic](https://github.com/anthropics/skills), not in a public repo | `ai-engineering` |
| Create or test a skill | `skill-creator-portable` | adapted from [Anthropic](https://github.com/anthropics/skills), not in a public repo | `writing-for-agents` |
| Product evals | `evals-start` | [Hamel Husain and Shreya Shankar](https://hamel.dev/blog/posts/evals-skills/) | `ai-engineering` |
| Text that people read | `humanizer` | [blader/humanizer](https://github.com/blader/humanizer) | Caveman |

`system-design` and `ai-engineering` are installed on the author's machine since 2026-12-22 (commit `5ce132b`, Markdown and one standard-library script, read before install). Installed is not tested.

## Databases

| Scenario | Skill | Source |
|---|---|---|
| Postgres schema, indexes, queries, RLS | `supabase-postgres-best-practices` | [Supabase](https://github.com/supabase/agent-skills) |
| Aurora PostgreSQL cluster, capacity, cost | `amazon-aurora-postgresql` | [AWS](https://github.com/aws/agent-toolkit-for-aws) |
| DynamoDB keys, access patterns, cost | `amazon-dynamodb` | [AWS](https://github.com/aws/agent-toolkit-for-aws) |
| ClickHouse ingestion and modeling | `clickhouse-architecture-advisor` | [ClickHouse](https://github.com/ClickHouse/agent-skills) |
| ClickHouse tables, queries, inserts | `clickhouse-best-practices` | [ClickHouse](https://github.com/ClickHouse/agent-skills) |

## Cloud and Kubernetes

| Scenario | Skill | Source |
|---|---|---|
| Manifests, Helm, RBAC, failing pods | `kubernetes-specialist` | [Jeffallan](https://github.com/Jeffallan/claude-skills) |
| EKS, Karpenter, ECR | `aws-containers` | [AWS](https://github.com/aws/agent-toolkit-for-aws) |
| EC2, launch templates, Auto Scaling | `aws-compute` | AWS |
| AMI for self-hosted runners | `amazon-ec2-image-builder` | AWS |
| Networking | `aws-networking` | AWS |
| CloudWatch and CloudTrail | `aws-observability` | AWS |
| Lambda and API Gateway | `aws-serverless` | AWS |
| IAM | `aws-iam` | AWS |
| Secrets Manager | `aws-secrets-manager` | AWS |
| S3 | `aws-storage` | AWS |
| Athena queries | `querying-data-lake` | AWS |
| Glue ingestion | `ingesting-into-data-lake` | AWS |
| AKS | `azure-kubernetes` | [Microsoft](https://github.com/microsoft/agent-skills) |

## CI and observability

| Scenario | Skill | Source |
|---|---|---|
| Failing GitHub Actions check | `gh-fix-ci` | [OpenAI](https://github.com/openai/skills) |
| GitHub Actions workflow security | `github-actions-hardening` | [GitHub](https://github.com/github/awesome-copilot) |
| `.gitlab-ci.yml` | `gitlab-ci-skill` | [GitLab](https://about.gitlab.com/gitlab-ci-skill/) |
| GitLab logs and pipelines | the skill built into `glab` | [GitLab](https://gitlab.com/gitlab-org/ai/skills) |
| PromQL, dashboards, alerts and SLOs | `promql`, `dashboarding`, `alerting-irm` | [Grafana](https://github.com/grafana/skills) |

## UI exploration

| Scenario | Skill | Note |
|---|---|---|
| Compare visual directions before code | [SuperDesign](https://github.com/superdesigndev/superdesign-skill) | Needs an account. Only Impeccable writes `DESIGN.md` |
| Find generic AI look in a UI | [unslop-anything](https://github.com/erkamyaman/unslop-anything) | The detector runs in CI without AI: `npx unslop-anything detect src/` |

## Offensive security

Use only with written authorization and a defined scope, staging preferred. Never start one on your own.

| Scenario | Skill | Note |
|---|---|---|
| Pentest of a running application | [artex-skill](https://github.com/chu0119/artex-skill) | Its limits are instructions, not a technical block |
| Full attack simulation | [decepticon](https://github.com/PurpleAILAB/Decepticon) | Runs in a sandbox, needs Docker |

## Where to install

| Where | Skills |
|---|---|
| Every AWS repository | `aws-iam`, `aws-secrets-manager` |
| Infrastructure and Kubernetes | `kubernetes-specialist`, `aws-containers`, `aws-networking`, `aws-observability` |
| APIs and Lambda | `aws-serverless` |
| Data on S3, Glue, Athena | `aws-storage`, `ingesting-into-data-lake`, `querying-data-lake` |
| Grafana | `promql`, `dashboarding`, `alerting-irm` |
| GitHub or GitLab | `gh-fix-ci` and `github-actions-hardening`, or `gitlab-ci-skill` |
| Self-hosted runners on EC2 | `aws-compute`, `amazon-ec2-image-builder` |
| LLM products | `evals-start` |

Not recommended here: Terraform skills, Hugging Face skills and Addy Osmani's Agent Skills (same lifecycle as Pocock).

## Routing block for `AGENTS.md`

Copy only the lines for the skills your repository has.

```markdown
## Skill routing
Precedence: user request > these rules > skill. One skill per step.
- SQL, schema or migration on Postgres or Aurora: supabase-postgres-best-practices
- DynamoDB: amazon-dynamodb. List access patterns before keys. Avoid Scan.
- ClickHouse: clickhouse-architecture-advisor for design, clickhouse-best-practices for SQL
- Manifests, Helm, RBAC, failing pods: kubernetes-specialist
- AWS services: the aws-* skill for that service
- Production databases are read-only. A migration needs approval and a rollback plan.
- Never read or print a secret value.
- Creating, changing or deleting a cloud or cluster resource needs approval.
- Check the git remote before touching a pipeline.
```
