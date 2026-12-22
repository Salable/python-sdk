# Contributing

The supported Python versions are 3.10, 3.11, 3.12, and 3.13.

## API versions

`versions.json` lists the API versions this package ships. The PR and release workflows build exactly what it lists:

```json
{
  "about": "...",
  "fields": { "version": "...", "spec": "...", "status": "...", "sunset": "..." },
  "versions": [
    { "version": "v1", "spec": "https://salable.app/openapi.yaml", "status": "deprecated", "sunset": "2027-06-30" },
    { "version": "v2", "spec": "https://salable.app/openapi.v2.yaml", "status": "active" }
  ]
}
```

`about` and `fields` are documentation: they describe each property and when to change it, and the scripts ignore them. Only `versions` is read.

| Field | Meaning |
|-------|---------|
| `version` | `v` and a number. It is the value sent on the `version` header. `v1` is the plain client, `Salable(...)`. Any other version is a factory on it: `v2` gives `Salable.v2(...)`. |
| `spec` | URL of that version's OpenAPI description, or a path relative to the repository root. |
| `status` | `active` or `deprecated`. At least one entry must be active. |
| `sunset` | Optional `YYYY-MM-DD`. Quoted in the deprecation warning. |

To change what is published, edit this file and let the workflows run. No other file needs to change to add or deprecate a version.

`Salable(...)` is `v1` permanently. Do not repoint it at a newer version: a package upgrade would then change which API version existing code calls, with no error where the shapes happen to match.

| Change | Edit | Commit type |
|--------|------|-------------|
| Add a version | Add an entry | `feat:` |
| Deprecate a version | Set `status` to `deprecated`, and `sunset` if there is a date | `feat:` |
| Remove a version | Delete the entry | `feat!:` |

Removing a version also means moving the hand-written tests and the README examples off it. Once `v1` is removed, `Salable(...)` raises a `TypeError`; `Salable` remains as the home of the `Salable.v2(...)` entry points.

## Generated client

`salable/sdk/` and `salable/_versions.py` are not committed, and git ignores them. Do not edit those files. `scripts/generate.sh` rebuilds them from `versions.json`:

- `salable/sdk/`: the Kiota client for `v1`. Later versions are beneath it, in `salable/sdk/v2/`, `salable/sdk/v3/`.
- `salable/_versions.py`: the `Salable` client for `v1`, the `Salable.v2(...)` entry points and `SalableV2` client classes for later versions, and `API_VERSIONS`.

Everything the versions share (authentication, retries, the User-Agent, the version header) is hand-written in `salable/_base.py` and does not name a version. Changes that should survive regeneration belong there. Changes to the API surface belong in the published spec; the SDK generates from it unmodified.

The specs are not committed either. `generate.sh` downloads each one into `specs/` on every run. It needs [Kiota](https://github.com/microsoft/kiota) 1.40, `jq`, and `curl`:

```bash
./scripts/generate.sh
```

The script also strips the trailing commas Kiota writes on enum members, which would otherwise make those values tuples, and adds the `__init__.py` files the package needs.

The wheel and the source distribution include the generated client even though git ignores it. setuptools packages what is on disk, so generate before you build.

`import` is a Python keyword, so the `/api/products/import` navigator is `import_()`. The HTTP path stays `/api/products/import`.

## Checks

Generate first, then:

```bash
pip install -e ".[dev]"
ruff check salable/__init__.py salable/_base.py tests
ruff format --check salable/__init__.py salable/_base.py tests
mypy
pytest
```

One test checks every built version without naming any: each has an entry point, the right request builders, and sends its own `version` header.

## Commits and versions

Use conventional commits. `feat` and `fix` drive minor and patch releases. A breaking spec change uses `feat!:` or a `BREAKING CHANGE:` footer.

`1.0.0` is published from `main`. A breaking change after that is a major version.

A push to `main` or `beta` runs the Release SDK workflow. The Salable API pipeline dispatches it when the published spec changes, and you can also run it by hand from the Actions tab. Every run downloads the spec for each version in `versions.json` once, runs the pull request checks on every supported Python version against those specs, then generates, tests, and releases from the same files. A dispatched run adds an empty `fix: openapi spec updated` commit so a patch version is cut.

## Publishing

`beta` publishes a prerelease such as `1.0.0-beta.1` (PyPI normalizes that to `1.0.0b1`). `main` publishes a stable release.

The version commit message includes `[skip ci]`, so that push does not start another run.

PyPI publishing uses a GitHub Actions OpenID Connect trusted publisher. The release job runs in the `pypi` GitHub environment in `release.yml`. On PyPI, add a pending publisher for project `salable-sdk` with owner `Salable`, repository `python-sdk`, workflow filename `release.yml`, and environment name `pypi`.
