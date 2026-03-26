#!/usr/bin/env python3
"""Repo validator for AI Agent Catalog.

Checks:
- (Optional) YAML front matter presence for canonical content.
- Minimal front matter keys (name, version) when front matter exists.
- Product folder structure for instructions/product.
- Template metadata presence for `templates/**/*.template.md`.
- Schema references exist when front matter has `schema:`.
- Local markdown link integrity.
- JSON schemas are valid JSON and contain minimal fields.

Exit codes:
- 0: ok
- 1: validation failures
- 2: usage/IO error
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

CANONICAL_MD_DIRS = [
    "instructions",
    "skills",
    "standards",
    "compliance",
    "bundles",
    "examples",
    "templates",
    "evals",
    "security",
]
FRONT_MATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)
MD_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
TEMPLATE_REQUIRED_KEYS = ("name", "version", "status", "owner", "target_models")


def is_remote_link(t: str) -> bool:
    t = t.strip()
    return (
        t.startswith("http://") or t.startswith("https://") or t.startswith("mailto:")
    )


def strip_fragment_and_query(target: str) -> str:
    target = target.split("#", 1)[0]
    target = target.split("?", 1)[0]
    return target


def parse_front_matter(md_text: str) -> dict:
    m = FRONT_MATTER_RE.search(md_text)
    if not m:
        return {}
    block = m.group(1)
    out = {}
    for line in block.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        k, v = line.split(":", 1)
        out[k.strip()] = v.strip().strip('"').strip("'")
    return out


@dataclass
class Finding:
    path: Path
    message: str


def collect_md_files(repo_root: Path) -> list[Path]:
    md = []
    for d in CANONICAL_MD_DIRS:
        p = repo_root / d
        if p.exists():
            md.extend([x for x in p.rglob("*.md") if x.is_file()])
    md.extend([x for x in repo_root.glob("*.md") if x.is_file()])
    return sorted(set(md))


def validate_front_matter(
    repo_root: Path, md_files: list[Path], strict: bool
) -> list[Finding]:
    findings = []
    enforce_dirs = {"instructions", "skills", "standards", "compliance", "bundles"}
    for f in md_files:
        rel = f.relative_to(repo_root)
        top = rel.parts[0] if rel.parts else ""
        if top not in enforce_dirs:
            continue
        text = f.read_text(encoding="utf-8", errors="replace")
        has = bool(FRONT_MATTER_RE.search(text))
        if strict and not has:
            findings.append(Finding(rel, "Missing YAML front matter (--- ... ---)"))
            continue
        if has:
            fm = parse_front_matter(text)
            for key in ("name", "version"):
                if key not in fm:
                    findings.append(
                        Finding(rel, f"Front matter missing recommended key: {key}")
                    )
            if "schema" in fm:
                sp = (repo_root / fm["schema"]).resolve()
                if not sp.exists():
                    findings.append(
                        Finding(rel, f"Referenced schema not found: {fm['schema']}")
                    )
    return findings


def validate_markdown_links(repo_root: Path, md_files: list[Path]) -> list[Finding]:
    findings = []
    for f in md_files:
        rel = f.relative_to(repo_root)
        text = f.read_text(encoding="utf-8", errors="replace")
        for target in MD_LINK_RE.findall(text):
            target = target.strip()
            if not target or is_remote_link(target) or target.startswith("#"):
                continue
            local = strip_fragment_and_query(target)
            if local.startswith("vscode:"):
                continue
            candidate = (f.parent / local).resolve()
            try:
                candidate.relative_to(repo_root.resolve())
            except Exception:
                findings.append(Finding(rel, f"Link escapes repo root: {target}"))
                continue
            if not candidate.exists():
                if local.startswith("/"):
                    alt = (repo_root / local.lstrip("/")).resolve()
                    if alt.exists():
                        continue
                findings.append(Finding(rel, f"Broken local link: {target}"))
    return findings


def validate_json_schemas(repo_root: Path) -> list[Finding]:
    findings = []
    d = repo_root / "schemas" / "json"
    if not d.exists():
        return findings
    for f in d.rglob("*.json"):
        rel = f.relative_to(repo_root)
        try:
            obj = json.loads(f.read_text(encoding="utf-8"))
        except Exception as e:
            findings.append(Finding(rel, f"Invalid JSON: {e}"))
            continue
        for k in ("$schema", "title", "type"):
            if k not in obj:
                findings.append(Finding(rel, f"Schema missing required field: {k}"))
    return findings


def validate_template_metadata(repo_root: Path) -> list[Finding]:
    findings = []
    template_root = repo_root / "templates"
    if not template_root.exists():
        return findings

    for f in sorted(template_root.rglob("*.template.md")):
        rel = f.relative_to(repo_root)
        text = f.read_text(encoding="utf-8", errors="replace")
        if not FRONT_MATTER_RE.search(text):
            findings.append(Finding(rel, "Template file missing YAML front matter"))
            continue

        fm = parse_front_matter(text)
        for key in TEMPLATE_REQUIRED_KEYS:
            if key not in fm or not str(fm[key]).strip():
                findings.append(
                    Finding(rel, f"Template front matter missing required key: {key}")
                )
    return findings


def validate_product_folder_structure(repo_root: Path) -> list[Finding]:
    findings = []
    product_root = repo_root / "instructions" / "product"
    if not product_root.exists():
        findings.append(Finding(Path("instructions/product"), "Directory is missing"))
        return findings

    allowed_files = {"README.md", "product-template.md"}
    for child in sorted(product_root.iterdir()):
        rel = child.relative_to(repo_root)
        if child.is_dir():
            findings.append(
                Finding(rel, "Unexpected directory; instructions/product must be flat")
            )
            continue
        if child.name not in allowed_files:
            findings.append(
                Finding(
                    rel,
                    "Unexpected file; only README.md and product-template.md are allowed",
                )
            )

    template_path = product_root / "product-template.md"
    if not template_path.exists():
        findings.append(
            Finding(
                Path("instructions/product/product-template.md"),
                "Missing required generic product template",
            )
        )
        return findings

    text = template_path.read_text(encoding="utf-8", errors="replace")
    if not FRONT_MATTER_RE.search(text):
        findings.append(
            Finding(
                Path("instructions/product/product-template.md"),
                "Missing YAML front matter (--- ... ---)",
            )
        )
        return findings

    fm = parse_front_matter(text)
    for key in ("name", "version", "status"):
        if key not in fm or not str(fm[key]).strip():
            findings.append(
                Finding(
                    Path("instructions/product/product-template.md"),
                    f"Template front matter missing required key: {key}",
                )
            )

    return findings


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default=".")
    ap.add_argument("--strict-front-matter", action="store_true")
    ap.add_argument("--no-links", action="store_true")
    ap.add_argument("--no-schemas", action="store_true")
    ap.add_argument("--no-template-checks", action="store_true")
    args = ap.parse_args()

    repo_root = Path(args.repo).resolve()
    if not repo_root.exists():
        print(f"Repo not found: {repo_root}", file=sys.stderr)
        return 2

    md_files = collect_md_files(repo_root)
    findings = []
    findings.extend(
        validate_front_matter(repo_root, md_files, strict=args.strict_front_matter)
    )
    if not args.no_links:
        findings.extend(validate_markdown_links(repo_root, md_files))
    if not args.no_schemas:
        findings.extend(validate_json_schemas(repo_root))
    if not args.no_template_checks:
        findings.extend(validate_template_metadata(repo_root))
    findings.extend(validate_product_folder_structure(repo_root))

    if findings:
        print("VALIDATION FAILURES:")
        for f in findings:
            print(f"- {f.path}: {f.message}")
        return 1

    print(f"OK: {len(md_files)} markdown files checked")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
