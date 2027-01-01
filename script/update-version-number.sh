#!/usr/bin/env bash
set -euo pipefail

if [[ $# -ne 1 ]]; then
  printf 'Usage: %s VERSION\n' "$0" >&2
  exit 2
fi

version="$1"
if [[ ! "$version" =~ ^[0-9A-Za-z][0-9A-Za-z.+-]*$ ]]; then
  printf 'Invalid version: %s\n' "$version" >&2
  printf 'Use letters, numbers, dots, plus signs, or hyphens.\n' >&2
  exit 2
fi

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

python3 - "$repo_root" "$version" <<'PY'
import os
import re
import sys
import tempfile

repo_root, version = sys.argv[1:]
metadata_path = os.path.join(repo_root, "metadata.json")
readme_path = os.path.join(repo_root, "README.md")

def read_text(path):
    with open(path, "r", encoding="utf-8", newline="") as source:
        return source.read()

metadata = read_text(metadata_path)
readme = read_text(readme_path)

metadata_pattern = re.compile(
    r'(?m)^([ \t]*"versionNumber"[ \t]*:[ \t]*")[^"\r\n]*(")'
)
badge_pattern = re.compile(
    r'!\[https://img\.shields\.io/badge/v-'
    r'([0-9A-Za-z][0-9A-Za-z.+-]*)-red\]'
    r'\(https://img\.shields\.io/badge/v-'
    r'([0-9A-Za-z][0-9A-Za-z.+-]*)-red\)'
)

if len(metadata_pattern.findall(metadata)) != 1:
    raise SystemExit("Expected exactly one versionNumber in metadata.json")

badges = list(badge_pattern.finditer(readme))
if len(badges) != 1:
    raise SystemExit("Expected exactly one version badge in README.md")
if badges[0].group(1) != badges[0].group(2):
    raise SystemExit("The README.md version badge URLs do not match")

updated_metadata = metadata_pattern.sub(
    lambda match: f"{match.group(1)}{version}{match.group(2)}", metadata
)
badge_replacement = (
    f"![https://img.shields.io/badge/v-{version}-red]"
    f"(https://img.shields.io/badge/v-{version}-red)"
)
updated_readme = badge_pattern.sub(lambda _: badge_replacement, readme, count=1)

def atomic_write(path, content):
    directory = os.path.dirname(path)
    mode = os.stat(path).st_mode & 0o777
    fd, temporary_path = tempfile.mkstemp(prefix=".version-update-", dir=directory)
    try:
        os.fchmod(fd, mode)
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as output:
            output.write(content)
            output.flush()
            os.fsync(output.fileno())
        os.replace(temporary_path, path)
    except BaseException:
        try:
            os.unlink(temporary_path)
        except FileNotFoundError:
            pass
        raise

atomic_write(metadata_path, updated_metadata)
atomic_write(readme_path, updated_readme)
print(f"Updated metadata.json and README.md to {version}")
PY

"$repo_root/scripts/render-boot-preview.sh"
