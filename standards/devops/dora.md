---
name: std-devops-dora
version: 1.0.0
status: draft
---

# DORA — DevOps Research and Assessment

Enforceable rules for measuring and improving software delivery performance
using the DORA Four Keys framework. These constraints apply to all teams that
deploy software to production. Metric definitions follow the research published
by the DORA program at Google Cloud.

## Background (Informative)

The Four Keys are the four metrics that DORA research has consistently shown to
distinguish high-performing software delivery teams:

| Metric | What it measures |
|---|---|
| **Deployment Frequency** | How often the team deploys to production |
| **Lead Time for Changes** | Time from code committed to code running in production |
| **Change Failure Rate** | Percentage of deployments that cause a production failure |
| **Time to Restore Service** | Time to recover from a production failure |

DORA research defines four performance tiers:

| Tier | Deployment Frequency | Lead Time | Change Failure Rate | Time to Restore |
|---|---|---|---|---|
| **Elite** | Multiple times per day | < 1 hour | < 5% | < 1 hour |
| **High** | 1×/day – 1×/week | 1 day – 1 week | 5–10% | < 1 day |
| **Medium** | 1×/week – 1×/month | 1 week – 1 month | 10–15% | < 1 day |
| **Low** | < 1×/month | 1–6 months | 16–30% | 1 week – 1 month |

## Requirements

### Measurement

- Every team that deploys to production MUST instrument and collect all Four
  Keys metrics.
- Metrics MUST be derived from authoritative system data (deployment pipelines,
  incident management tooling, version control). Self-reported or estimated
  values MUST NOT be used as the primary measurement source.
- Each metric MUST be measured at the deployment pipeline or service level, not
  aggregated across unrelated services.
- Teams MUST record metrics using the output structure defined in
  `schemas/json/dora-metrics-output.schema.json` to enable consistent
  cross-team reporting.

### Baseline and Targets

- Every team MUST establish a baseline for each of the Four Keys within 30 days
  of adopting this standard.
- Teams MUST set an improvement target for the current quarter for any metric
  that falls below the High tier threshold.
- Teams SHOULD document the constraints (architectural, organisational, or
  process) that prevent reaching a higher tier for each below-target metric.

### Review Cadence

- Four Keys metrics MUST be reviewed at least once per sprint or delivery cycle.
- A sustained regression of one full tier on any metric (measured over two
  consecutive review cycles) MUST trigger a root cause analysis.
- Metric trends and RCA outcomes MUST be shared with the team's engineering
  leadership.

### Change Failure Rate

- A Change Failure Rate above 15% MUST trigger a post-incident or post-deploy
  review process for every failing deployment until the rate returns below 15%.
- Deployments that trigger a rollback, hotfix, or P1/P2 incident MUST be
  counted as failures in the Change Failure Rate calculation.

### Time to Restore Service

- Teams MUST have a documented on-call and incident response process as a
  prerequisite for measuring Time to Restore.
- Time to Restore MUST be measured from the time an incident is opened (or
  impact confirmed) to the time service is restored to normal operation —
  not to the time a root cause is identified.

### Goodhart's Law Protection

- MUST NOT optimise metrics at the cost of the underlying capability they
  measure. Deploying trivial or empty commits to increase Deployment Frequency,
  or closing incidents prematurely to improve Time to Restore, are prohibited
  practices.
- Metric definitions MUST remain stable within a quarter. Changes to how a
  metric is calculated MUST be documented and the baseline reset.

## Related assets

- `schemas/json/dora-metrics-output.schema.json` — structured output schema
  for recording Four Keys measurements
- `standards/devops/ci-cd.md` — CI/CD pipeline standards that directly
  influence Deployment Frequency and Lead Time for Changes
- `standards/devops/release-management.md` — release process standards that
  influence Change Failure Rate
