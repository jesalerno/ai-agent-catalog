#!/usr/bin/env python3
"""Build /.catalog/CATALOG.md from /.catalog/catalog.yaml (no deps)."""

import argparse
from pathlib import Path


def parse_catalog_yaml(text: str) -> dict:
    lines = [
        ln.rstrip()
        for ln in text.splitlines()
        if ln.strip() and not ln.strip().startswith("#")
    ]
    out = {}
    stack = [(0, out)]

    def ensure(parent, key, is_list):
        if key not in parent:
            parent[key] = [] if is_list else {}
        return parent[key]

    for idx, ln in enumerate(lines):
        indent = len(ln) - len(ln.lstrip(" "))
        s = ln.strip()
        while len(stack) > 1 and stack[-1][0] > indent:
            stack.pop()
        parent = stack[-1][1]
        if s.startswith("- "):
            if not isinstance(parent, list):
                raise ValueError("YAML parse error at line: " + ln)
            item = s[2:]
            if ":" in item:
                k, v = item.split(":", 1)
                obj = {k.strip(): v.strip()}
                parent.append(obj)
                stack.append((indent + 2, obj))
            else:
                parent.append(item)
        else:
            if ":" not in s:
                raise ValueError("YAML parse error at line: " + ln)
            k, v = s.split(":", 1)
            k = k.strip()
            v = v.strip()
            if v == "":
                next_line = None
                for j in range(idx + 1, len(lines)):
                    if lines[j].strip() and not lines[j].strip().startswith("#"):
                        next_line = lines[j]
                        break
                if next_line is not None:
                    nindent = len(next_line) - len(next_line.lstrip(" "))
                    is_list = nindent > indent and next_line.strip().startswith("- ")
                else:
                    is_list = False
                container = ensure(parent, k, is_list)
                stack.append((indent + 2, container))
            else:
                parent[k] = int(v) if v.isdigit() else v
    return out


def flatten_entries(node):
    out = []
    if isinstance(node, list):
        for it in node:
            if isinstance(it, dict) and "path" in it:
                out.append(it)
            else:
                out.extend(flatten_entries(it))
    elif isinstance(node, dict):
        for v in node.values():
            out.extend(flatten_entries(v))
    return out


def build_catalog_md(cat: dict) -> str:
    name = cat.get("name", "catalog")
    ver = cat.get("version", 1)
    sections = cat.get("sections", {})

    def bucket(title, key):
        if key not in sections:
            return []
        items = flatten_entries({key: sections[key]})
        if not items:
            return []
        lines = [f"## {title}", ""]
        for it in items:
            nm = it.get("name", it.get("id", ""))
            path = it.get("path", "")
            lines.append(f"- [{nm}](../{path})")
        lines.append("")
        return lines

    md = [
        f"# Catalog Index ({name})",
        "",
        f"- Version: {ver}",
        "- Generated from: `/.catalog/catalog.yaml`",
        "",
    ]
    md += bucket("Instructions", "instructions")
    md += bucket("Skills", "skills")
    md += bucket("Standards", "standards")
    md += bucket("Compliance", "compliance")
    md += bucket("Schemas", "schemas")
    md += bucket("Bundles", "bundles")
    md += [
        "---",
        "",
        "Notes:",
        "- This is a discovery index. Canonical behavior and constraints remain in their respective files.",
    ]
    return "\n".join(md) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--catalog", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--repo-root", default=".")
    a = ap.parse_args()

    repo = Path(a.repo_root).resolve()
    c = (
        (repo / a.catalog).resolve()
        if not str(a.catalog).startswith("/")
        else Path(a.catalog).resolve()
    )
    o = (
        (repo / a.out).resolve()
        if not str(a.out).startswith("/")
        else Path(a.out).resolve()
    )

    cat = parse_catalog_yaml(c.read_text(encoding="utf-8"))
    o.parent.mkdir(parents=True, exist_ok=True)
    o.write_text(build_catalog_md(cat), encoding="utf-8")
    print("Wrote " + str(o))


if __name__ == "__main__":
    main()
