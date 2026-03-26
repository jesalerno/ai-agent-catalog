#!/usr/bin/env python3
"""Generate /.catalog/catalog.yaml from front matter.

Design goals:
- No external dependencies.
- Deterministic output (stable ordering).
- YAML subset compatible with this repo's lightweight parser.

What is indexed (default):
- instructions/**.md
- skills/**.md
- standards/**.md
- compliance/**.md
- bundles/**.md

Front matter parsing:
- Only supports simple 'key: value' pairs in the first YAML block.
- If a file has no front matter, it is skipped by default.

Usage:
  python3 tools/catalog/generate_catalog.py --repo-root . \
    --out .catalog/catalog.yaml --out-md .catalog/CATALOG.md

Check mode (CI):
  python3 tools/catalog/generate_catalog.py --repo-root . --check
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path
from typing import Dict, List, Tuple

FRONT_MATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)

CANON_TOPS = [
    "instructions",
    "skills",
    "standards",
    "compliance",
    "bundles",
]


def parse_front_matter(text: str) -> Dict[str, str]:
    m = FRONT_MATTER_RE.search(text)
    if not m:
        return {}
    block = m.group(1)
    out: Dict[str, str] = {}
    for line in block.splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        if ':' not in line:
            continue
        k, v = line.split(':', 1)
        out[k.strip()] = v.strip().strip('"').strip("'")
    return out


def classify(rel: Path) -> Tuple[str, str]:
    """Return (top_section, sub_section) for catalog placement."""
    parts = rel.parts
    top = parts[0]
    sub = "misc"

    if top == 'instructions':
        if len(parts) >= 2:
            d = parts[1]
            if d == 'general':
                sub = 'general'
            elif d == 'role-based':
                sub = 'role_based'
            elif d == 'task-based':
                sub = 'task_based'
            elif d == 'product-specific':
                sub = 'product_specific'
            else:
                sub = d.replace('-', '_')
    elif top == 'skills':
        sub = parts[1].replace('-', '_') if len(parts) >= 2 else 'misc'
    elif top == 'standards':
        sub = parts[1].replace('-', '_') if len(parts) >= 2 else 'misc'
    elif top == 'compliance':
        # keep compliance readable
        if len(parts) >= 2:
            if parts[1] == 'control-library':
                if len(parts) >= 3 and parts[2] == 'controls':
                    sub = 'controls'
                elif len(parts) >= 3 and parts[2] == 'mappings':
                    sub = 'mappings'
                else:
                    sub = 'control_library'
            elif parts[1] == 'workflows':
                sub = 'workflows'
            elif parts[1] == 'evidence-templates':
                sub = 'evidence_templates'
            else:
                sub = parts[1].replace('-', '_')
    elif top == 'bundles':
        sub = parts[1].replace('-', '_') if len(parts) >= 2 else 'misc'

    return top, sub


def entry_from_file(repo_root: Path, rel: Path) -> Dict[str, str]:
    txt = (repo_root / rel).read_text(encoding='utf-8', errors='replace')
    fm = parse_front_matter(txt)

    # Determine stable id/name
    entry_id = fm.get('id') or fm.get('name') or rel.stem
    title = fm.get('title') or fm.get('name') or rel.stem.replace('-', ' ').replace('_', ' ')

    e: Dict[str, str] = {
        'id': entry_id,
        'name': title,
        'path': rel.as_posix(),
    }

    if 'version' in fm:
        e['version'] = fm['version']
    if 'schema' in fm:
        e['schema'] = fm['schema']

    return e


def stable_sort_key(e: Dict[str, str]) -> Tuple[str, str]:
    return (e.get('id', ''), e.get('path', ''))


def emit_yaml(catalog: Dict) -> str:
    """Emit YAML with 2-space indentation and list-of-mappings."""
    lines: List[str] = []

    def w(line: str = ""):
        lines.append(line)

    w(f"version: {catalog['version']}")
    w(f"name: {catalog['name']}")
    w("")
    w("sections:")

    sections = catalog['sections']

    def emit_section(top: str, node, indent: int):
        sp = ' ' * indent
        if isinstance(node, dict):
            w(f"{sp}{top}:")
            # ordered keys
            for k in sorted(node.keys()):
                emit_section(k, node[k], indent + 2)
        elif isinstance(node, list):
            w(f"{sp}{top}:")
            for item in node:
                w(f"{sp}  - id: {item['id']}")
                w(f"{sp}    name: {item['name']}")
                w(f"{sp}    path: {item['path']}")
                if 'version' in item:
                    w(f"{sp}    version: {item['version']}")
                if 'schema' in item:
                    w(f"{sp}    schema: {item['schema']}")
        else:
            # shouldn't happen
            w(f"{sp}{top}: {node}")

    for top in sorted(sections.keys()):
        emit_section(top, sections[top], 2)

    return "\n".join(lines) + "\n"


def build_catalog(repo_root: Path, include_no_front_matter: bool = False) -> Dict:
    sections: Dict[str, Dict] = {}

    for top in CANON_TOPS:
        base = repo_root / top
        if not base.exists():
            continue
        for p in sorted(base.rglob('*.md')):
            rel = p.relative_to(repo_root)
            txt = p.read_text(encoding='utf-8', errors='replace')
            fm = parse_front_matter(txt)
            if not fm and not include_no_front_matter:
                continue

            t, sub = classify(rel)
            sections.setdefault(t, {})
            sections[t].setdefault(sub, [])
            sections[t][sub].append(entry_from_file(repo_root, rel))

    # stable sort each list
    for t in sections:
        for sub in sections[t]:
            if isinstance(sections[t][sub], list):
                sections[t][sub] = sorted(sections[t][sub], key=stable_sort_key)

    return {
        'version': 1,
        'name': 'ai-agent-catalog',
        'sections': sections,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo-root', default='.', help='Repo root')
    ap.add_argument('--out', default='.catalog/catalog.yaml', help='Output catalog.yaml path (relative to repo root)')
    ap.add_argument('--out-md', default='.catalog/CATALOG.md', help='Output CATALOG.md path (relative to repo root)')
    ap.add_argument('--include-no-front-matter', action='store_true', help='Index files without front matter (uses filename defaults)')
    ap.add_argument('--check', action='store_true', help='Fail if generated outputs differ from committed files')
    args = ap.parse_args()

    repo_root = Path(args.repo_root).resolve()
    catalog = build_catalog(repo_root, include_no_front_matter=args.include_no_front_matter)
    yaml_text = emit_yaml(catalog)

    out_yaml = (repo_root / args.out).resolve()
    out_md = (repo_root / args.out_md).resolve()
    out_yaml.parent.mkdir(parents=True, exist_ok=True)

    # Build markdown via existing build_catalog.py if present; otherwise generate minimal markdown.
    md_text = None
    build_script = repo_root / 'tools' / 'catalog' / 'build_catalog.py'
    if build_script.exists():
        # Import-free invocation by spawning python
        import subprocess
        # Write yaml first (or temp in check mode)
        if not args.check:
            out_yaml.write_text(yaml_text, encoding='utf-8')
            subprocess.run(['python3', str(build_script), '--catalog', str(Path(args.out)), '--out', str(Path(args.out_md)), '--repo-root', str(repo_root)], check=True)
            return 0
        else:
            # In check mode, compare without mutating
            current_yaml = out_yaml.read_text(encoding='utf-8') if out_yaml.exists() else ''
            if current_yaml != yaml_text:
                print('catalog.yaml out of date (run generate_catalog.py)')
                return 1
            # Ensure md is current by generating to temp
            import tempfile
            with tempfile.TemporaryDirectory() as td:
                tmp_yaml = Path(td) / 'catalog.yaml'
                tmp_md = Path(td) / 'CATALOG.md'
                tmp_yaml.write_text(yaml_text, encoding='utf-8')
                subprocess.run(['python3', str(build_script), '--catalog', str(tmp_yaml), '--out', str(tmp_md), '--repo-root', str(repo_root)], check=True)
                expected_md = tmp_md.read_text(encoding='utf-8')
            current_md = out_md.read_text(encoding='utf-8') if out_md.exists() else ''
            if current_md != expected_md:
                print('CATALOG.md out of date (run build_catalog.py)')
                return 1
            return 0

    # Fallback: write yaml and exit
    if args.check:
        current_yaml = out_yaml.read_text(encoding='utf-8') if out_yaml.exists() else ''
        if current_yaml != yaml_text:
            print('catalog.yaml out of date')
            return 1
        return 0

    out_yaml.write_text(yaml_text, encoding='utf-8')
    print(f'Wrote {out_yaml}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
