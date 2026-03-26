#!/usr/bin/env python3
"""Validate .catalog/catalog.yaml and (optionally) verify CATALOG.md is up to date.

No external dependencies.
"""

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
        lines = ["## " + title, ""]
        for it in items:
            nm = it.get("name", it.get("id", ""))
            path = it.get("path", "")
            lines.append("- [" + nm + "](../" + path + ")")
        lines.append("")
        return lines

    md = [
        "# Catalog Index (" + name + ")",
        "",
        "- Version: " + str(ver),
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


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--catalog", required=True)
    ap.add_argument("--repo-root", default=".")
    ap.add_argument("--check-generated", default=None)
    a = ap.parse_args()

    repo = Path(a.repo_root).resolve()
    cpath = (repo / a.catalog).resolve()

    cat = parse_catalog_yaml(cpath.read_text(encoding="utf-8"))

    failures = 0
    for k in ("version", "name", "sections"):
        if k not in cat:
            print("Missing top-level key: " + k)
            failures += 1

    for e in flatten_entries(cat.get("sections", {})):
        for k in ("id", "name", "path"):
            if k not in e:
                print("Missing " + k + " in entry")
                failures += 1
        if "path" in e and not (repo / e["path"]).exists():
            print("Entry path not found: " + e["path"])
            failures += 1

    if a.check_generated:
        g = (repo / a.check_generated).resolve()
        if not g.exists():
            print("Generated file not found: " + str(g))
            failures += 1
        elif g.read_text(encoding="utf-8") != build_catalog_md(cat):
            print("CATALOG.md is out of date")
            failures += 1

    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
