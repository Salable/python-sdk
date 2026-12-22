#!/usr/bin/env bash
# Build one Kiota client per API version listed in versions.json, plus the entry
# points that select them. v1 is the plain client, Salable(...), in the package
# salable.sdk. Every later version is a factory on it, Salable.v2(...), in
# salable.sdk.v2. That mapping is permanent: Salable never moves to a newer version.
# See CONTRIBUTING.md.
#
# Each entry's spec is a URL or a path relative to the repository root. To build a
# version from another spec without editing the map, set SALABLE_SPEC_<VERSION>,
# for example SALABLE_SPEC_V1=./openapi.yaml.
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$root"

kiota="${KIOTA:-kiota}"
map="versions.json"

# versions.json documents its own fields under "about" and "fields". Only the
# "versions" list is read.
list="$(mktemp)"
trap 'rm -f "$list"' EXIT
jq '.versions' "$map" > "$list"
out="salable/sdk"
entry="salable/_versions.py"

jq -e '
  type == "array" and length > 0
  and all(.[];
    (.version | type == "string" and test("^v[0-9]+$"))
    and (.spec | type == "string" and length > 0)
    and (.status == "active" or .status == "deprecated")
    and ((.sunset // "2000-01-01") | type == "string" and test("^[0-9]{4}-[0-9]{2}-[0-9]{2}$")))
  and ([.[].version] | length == (unique | length))
  and any(.[]; .status == "active")
' "$list" > /dev/null || {
  echo "generate: \"versions\" in $map must be a non-empty list of {version: \"vN\", spec, status: active|deprecated, sunset?: YYYY-MM-DD} with unique versions and at least one active" >&2
  exit 1
}

rm -rf "$out" specs "$entry"
mkdir -p "$out" specs

newest_active="$(jq -r '[.[] | select(.status == "active") | .version] | sort_by(ltrimstr("v") | tonumber) | last' "$list")"

plain="v1"
has_plain=false
plain_warning=""
imports=""
factories=""
classes=""
names=""
exports=""

# Oldest first. v1 is generated into salable/sdk with --clean-output, so it has to
# run before the later versions are written beneath it.
while IFS=$'\t' read -r version spec status sunset; do
  upper="V${version#v}"
  override="SALABLE_SPEC_${upper}"
  spec="${!override:-$spec}"

  if [[ "$spec" =~ ^https?:// ]]; then
    curl -fsSL "$spec" -o "specs/$version.yaml"
    spec="specs/$version.yaml"
  fi
  [[ -f "$spec" ]] || { echo "generate: spec for $version not found at $spec" >&2; exit 1; }

  package="salable.sdk.$version"
  target="$out/$version"
  if [[ "$version" == "$plain" ]]; then
    package="salable.sdk"
    target="$out"
  fi

  "$kiota" generate \
    --openapi "$spec" \
    --output "$target" \
    --language python \
    --class-name Salable \
    --namespace-name "$package" \
    --clean-output \
    --exclude-backward-compatible \
    --log-level error

  warning=""
  if [[ "$status" == "deprecated" ]]; then
    message="Salable API $version is deprecated"
    [[ -n "$sunset" ]] && message+=" and stops working after $sunset"
    message+=". Use Salable.${newest_active}."
    warning="        warnings.warn(\"$message\", DeprecationWarning, stacklevel=2)"$'\n'
  fi

  names+="${names:+, }\"$version\""

  if [[ "$version" == "$plain" ]]; then
    has_plain=true
    plain_warning="$warning"
    imports+="from .sdk.models.error_response_body import ErrorResponseBody
from .sdk.salable import Salable as _ClientV1
"
    exports+=", \"ErrorResponseBody\""
    continue
  fi

  imports+="from .sdk.$version.salable import Salable as _Client$upper
"
  exports+=", \"Salable$upper\""
  factories+="
    @staticmethod
    def $version(
        api_key: str,
        *,
        base_url: str | None = None,
        http_client: httpx.AsyncClient | None = None,
        transport: httpx.AsyncBaseTransport | None = None,
    ) -> Salable$upper:
        \"\"\"Return a client for Salable API $version.

        Its request builders and models are the $version shapes, and every request
        sends \`\`version: $version\`\`.
        \"\"\"
${warning}        return Salable$upper(
            api_key, base_url=base_url, http_client=http_client, transport=transport
        )
"
  classes+="

class Salable$upper(SalableBase):
    \"\"\"Client for Salable API $version. Create one with \`\`Salable.$version(...)\`\`.\"\"\"

    def __init__(
        self,
        api_key: str,
        *,
        base_url: str | None = None,
        http_client: httpx.AsyncClient | None = None,
        transport: httpx.AsyncBaseTransport | None = None,
    ) -> None:
        super().__init__(
            api_key,
            \"$version\",
            base_url=base_url,
            http_client=http_client,
            transport=transport,
        )
        self.api = _Client$upper(self._adapter).api
"
done < <(jq -r 'sort_by(.version | ltrimstr("v") | tonumber) | .[] | [.version, .spec, .status, (.sunset // "")] | join("\t")' "$list")

# import is a Python keyword, so Kiota names the navigator import_.
# The HTTP path stays /api/products/import.

# Kiota writes enum members with a trailing comma, which makes each value a
# one-item tuple. Strip that comma so str enums serialize as their string.
python3 - <<'PY'
from pathlib import Path
import re

pattern = re.compile(r'^(?P<indent>\s+\w+\s*=\s*)(?P<value>"[^"]*")\s*,\s*$')
for path in Path("salable/sdk").rglob("*.py"):
    original = path.read_text()
    lines: list[str] = []
    changed = False
    for line in original.splitlines(keepends=True):
        newline = "\n" if line.endswith("\n") else ""
        body = line[:-1] if newline else line
        match = pattern.match(body)
        if match:
            body = f"{match.group('indent')}{match.group('value')}"
            changed = True
        lines.append(body + newline)
    if changed:
        path.write_text("".join(lines))
PY

# Kiota does not write package markers. A directory under salable/ is not
# importable without one, because salable itself is a regular package.
find salable/sdk -type d -exec sh -c 'test -f "$1/__init__.py" || : > "$1/__init__.py"' sh {} \;

if $has_plain; then
  salable="class Salable(SalableBase):
    \"\"\"Async client for the Salable API.

    \`\`Salable(\"your-api-key\")\`\` is the $plain client: its request builders and models
    are the $plain shapes, and every request sends \`\`version: $plain\`\`. Later API
    versions are separate clients created from here, for example \`\`Salable.v2(...)\`\`.
    \"\"\"

    def __init__(
        self,
        api_key: str,
        *,
        base_url: str | None = None,
        http_client: httpx.AsyncClient | None = None,
        transport: httpx.AsyncBaseTransport | None = None,
    ) -> None:
${plain_warning}        super().__init__(
            api_key,
            \"$plain\",
            base_url=base_url,
            http_client=http_client,
            transport=transport,
        )
        self.api = _ClientV1(self._adapter).api
$factories"
else
  salable="class Salable:
    \"\"\"Entry points for the Salable API clients, for example \`\`Salable.v2(...)\`\`.

    API $plain has been removed from this package, so \`\`Salable(...)\`\` cannot be created.
    \"\"\"

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        raise TypeError(
            \"salable: API $plain was removed from this package. Use Salable.${newest_active}(...).\"
        )
$factories"
fi

cat > "$entry" <<PY
"""Written by scripts/generate.sh from versions.json. Do not edit."""

from __future__ import annotations

import warnings
from typing import Any

import httpx

from ._base import SalableBase
$imports
API_VERSIONS: tuple[str, ...] = ($names,)
"""API versions this package was built with, oldest first."""

__all__ = ["API_VERSIONS", "Salable"$exports]


$salable$classes
PY
