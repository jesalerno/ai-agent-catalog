# Agent Bundle Template (V1)

Minimal starter for drafting a new agent instruction bundle.

## Usage
1. Copy this directory to a working location.
2. Replace placeholder values in front matter.
3. Customize prompt and tool policy text.
4. Move finalized files into canonical directories (`instructions/`, `bundles/`, `standards/` as needed).

## Files
- `system-prompt.template.md` — Base behavioral instruction template.
- `tool-policy.template.md` — Tool-use policy template.

## Required metadata (template files)
Use these keys in front matter while drafting:
- `name`
- `version`
- `status`
- `owner`
- `target_models`
