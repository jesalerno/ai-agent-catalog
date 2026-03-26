# Bundles

Tool/model-specific entry points that assemble canonical content from other directories.

Keep thin — bundles reference content, they don't duplicate it. Each bundle lists the files to include for a specific AI tool.

See [ARCHITECTURE.md](../ARCHITECTURE.md) for how bundles compose layers.

## Available bundles
- `copilot/` — GitHub Copilot (VS Code)
- `claude/` — Claude Code/Cowork
- `gemini/` — Gemini
- `openai/` — OpenAI/Codex
