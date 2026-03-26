# Validators

## validate_repo.py
Runs repo checks (front matter, schema references, link integrity, minimal schema checks).

```bash
python3 tools/validators/validate_repo.py --repo .
```

## lint_schemas.py
Lints JSON schemas for repo conventions.

```bash
python3 tools/validators/lint_schemas.py --schemas-dir schemas/json
```

## validate_catalog.py
Validates `.catalog/catalog.yaml` and checks whether `.catalog/CATALOG.md` is up to date.

```bash
python3 tools/validators/validate_catalog.py --catalog .catalog/catalog.yaml --check-generated .catalog/CATALOG.md
```
