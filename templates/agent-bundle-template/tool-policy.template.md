---
name: template-tool-policy
version: 0.1.0
status: stub
owner: team-name
target_models: generic
---

# Tool Policy Template

## Allowed tools
List tools the agent MAY use.

## Restricted tools
List tools the agent MUST NOT use and why.

## Execution guardrails
- Confirm intent before destructive operations.
- Prefer read-only actions before write actions.
- Use smallest safe change.

## Failure handling
Define fallback behavior when tools are unavailable or fail.
