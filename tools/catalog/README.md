# Catalog tooling

## generate_catalog.py
Generates `/.catalog/catalog.yaml` from Markdown front matter.

```bash
python3 tools/catalog/generate_catalog.py --repo-root . \
  --out .catalog/catalog.yaml --out-md .catalog/CATALOG.md
```

Check mode (CI):

```bash
python3 tools/catalog/generate_catalog.py --repo-root . --check
```
