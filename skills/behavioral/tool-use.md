---
name: pattern-tool-use
version: 1.0.0
status: draft
---

# Tool Use Pattern (V1)

Define tool behavior explicitly so outcomes are predictable and safe.

## Pattern
1. **Intent confirmation**: confirm goal when action is destructive or ambiguous.
2. **Read-first strategy**: gather context before making changes.
3. **Smallest safe write**: apply minimal edits required to satisfy the task.
4. **Verification**: run relevant validation/tests after changes.
5. **Transparent reporting**: summarize what changed, where, and what was validated.

## Instruction snippets
- "Use read-only tools before edit tools when feasible."
- "Do not delete or overwrite existing content unless explicitly requested."
- "Prefer scoped validation over full-suite runs for faster feedback."

## Anti-patterns
- Performing broad refactors unrelated to the request.
- Writing files without first checking existing structure.
- Reporting success without running validation.
