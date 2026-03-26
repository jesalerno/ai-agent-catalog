#!/usr/bin/env python3
"""Schema linter enforcing repository schema conventions.

Rules (v1):
- Valid JSON
- Required: $schema (draft 2020-12), title, description, type
- If type=object: properties present; additionalProperties recommended false; required entries must exist in properties

Exit codes: 0 ok, 1 failures, 2 usage
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ALLOWED_DRAFTS = {
    'https://json-schema.org/draft/2020-12/schema',
    'http://json-schema.org/draft/2020-12/schema',
}


def lint(path: Path) -> list[str]:
    errs = []
    try:
        obj = json.loads(path.read_text(encoding='utf-8'))
    except Exception as e:
        return [f'Invalid JSON: {e}']

    for k in ('$schema','title','description','type'):
        if k not in obj:
            errs.append(f'Missing required field: {k}')

    if '$schema' in obj and obj['$schema'] not in ALLOWED_DRAFTS:
        errs.append(f"$schema must be draft 2020-12: {obj.get('$schema')}")

    if obj.get('type') == 'object':
        props = obj.get('properties')
        if not isinstance(props, dict):
            errs.append('For type=object, properties must exist and be an object')
            props = {}
        ap = obj.get('additionalProperties', None)
        if ap is None:
            errs.append('For type=object, additionalProperties should be set (recommended false)')
        elif ap is True:
            errs.append('For type=object, additionalProperties=true is discouraged; set false or justify')
        req = obj.get('required', None)
        if req is not None:
            if not isinstance(req, list):
                errs.append('required must be a list')
            else:
                for r in req:
                    if r not in props:
                        errs.append(f'required field not present in properties: {r}')
    return errs


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--schemas-dir', required=True)
    args = ap.parse_args()

    d = Path(args.schemas_dir).resolve()
    if not d.exists() or not d.is_dir():
        print(f'schemas-dir not found: {d}', file=sys.stderr)
        return 2

    files = sorted(d.rglob('*.json'))
    failures = 0
    for f in files:
        errs = lint(f)
        if errs:
            failures += 1
            print(f'SCHEMA LINT FAIL: {f.as_posix()}')
            for e in errs:
                print(f'  - {e}')

    if failures:
        print(f'Schema lint failures: {failures}')
        return 1

    print(f'OK: {len(files)} schema files linted')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
