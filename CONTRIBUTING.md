# Contributing

The supported Python versions are 3.10, 3.11, 3.12, and 3.13.

## Generated client

Do not edit files under `salable/sdk/`. Kiota overwrites that tree. Changes that should survive regeneration belong in `salable/__init__.py` or in `openapi.yaml`.

`openapi.yaml` is the pinned description. The drift check generates from this file and fails if `salable/sdk/` does not match it.

A dispatched release downloads the published spec, prepares it, regenerates the client, and commits that result as `fix: openapi spec updated`. To refresh the description locally:

```bash
curl -fsSL https://salable.app/openapi.yaml -o openapi.yaml
SOURCE=openapi.yaml ruby scripts/prepare-openapi.rb
```

`scripts/prepare-openapi.rb` is safe to run again. It names anonymous object schemas, types `limit` as an integer and `includeArchived` as a boolean, adds 403 and 404 error bodies, and adds discriminators where object unions already expose a unique `const` property.

Regenerate the client with [Kiota](https://github.com/microsoft/kiota) 1.35:

```bash
./scripts/generate.sh
```

The script also strips the trailing commas Kiota writes on enum members, which would otherwise make those values tuples, and adds the `__init__.py` files the package needs. Commit `openapi.yaml` and `salable/sdk/` (including `salable/sdk/kiota-lock.json`) together.

`import` is a Python keyword, so the `/api/products/import` navigator is `import_()`. The HTTP path stays `/api/products/import`.

## Checks

```bash
pip install -e ".[dev]"
ruff check salable/__init__.py tests
ruff format --check salable/__init__.py tests
mypy
pytest
```

## Commits and versions

Use conventional commits. `feat` and `fix` drive minor and patch releases. A breaking spec change uses `feat!:` or a `BREAKING CHANGE:` footer.

The first public releases are `0.x`. Those versions can still change shape. While the version is `0.x`, a breaking change bumps the minor version. `1.0.0` is the compatibility promise, after the OpenAPI names have settled. Turn `major_on_zero` on in `pyproject.toml` when that promise is ready.

## Releases

Pushes to `beta` and `main` run `.github/workflows/release.yml` after the tests pass. `beta` publishes a prerelease such as `0.1.0-beta.1` (PyPI normalizes that to `0.1.0b1`). `main` publishes a stable release. There are no tags yet, so the first release is calculated from `0.0.0` plus the conventional commits on the branch.

The version commit message includes `[skip ci]`, so that push does not start another run.

PyPI publishing uses a GitHub Actions OpenID Connect trusted publisher. The publish job is the `pypi` GitHub environment in `release.yml`. On PyPI, add a pending publisher for project `salable-sdk` with owner `Salable`, repository `python-sdk`, workflow filename `release.yml`, and environment name `pypi`.
