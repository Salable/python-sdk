#!/usr/bin/env bash
# Regenerate salable/sdk from the pinned OpenAPI document.
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$root"

kiota="${KIOTA:-kiota}"

"$kiota" generate \
  --openapi ./openapi.yaml \
  --output ./salable/sdk \
  --language python \
  --class-name Salable \
  --namespace-name salable.sdk \
  --clean-output \
  --exclude-backward-compatible \
  --log-level error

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
