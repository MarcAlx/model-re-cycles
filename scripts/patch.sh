#!/bin/sh
set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(CDPATH= cd -- "$SCRIPT_DIR/.." && pwd)
FIRMWARES="$ROOT/official-firmwares"
PYTHON=${PYTHON:-python3}

mkdir -p "$ROOT/output/syx"

cycles="$FIRMWARES/model-cycles_OS1.13.syx"
if [ ! -f "$cycles" ]; then
    printf 'Missing official Model:Cycles OS: %s\n' "$cycles" >&2
    exit 1
fi

set -- --input "$cycles" "$@"
syntakt=
for candidate in "$FIRMWARES"/Syntakt_OS*.syx; do
    if [ -f "$candidate" ]; then
        if [ -n "$syntakt" ]; then
            printf 'More than one Syntakt OS found in %s; keep only the version to use.\n' "$FIRMWARES" >&2
            exit 1
        fi
        syntakt=$candidate
    fi
done

if [ -n "$syntakt" ]; then
    set -- --syntakt "$syntakt" "$@"
fi

exec "$PYTHON" "$ROOT/src/patcher/patch.py" "$@"
