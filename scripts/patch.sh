#!/bin/sh
set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(CDPATH= cd -- "$SCRIPT_DIR/.." && pwd)
FIRMWARES="$ROOT/tools/official-firmwares"
PYTHON=${PYTHON:-python3}

mkdir -p "$ROOT/output/syx"

cycles="$FIRMWARES/model-cycles_OS1.13.syx"
if [ ! -f "$cycles" ]; then
    printf 'Missing official Model:Cycles OS: %s\n' "$cycles" >&2
    exit 1
fi

syntakt="$FIRMWARES/Syntakt_OS1.42.syx"
if [ -f "$syntakt" ]; then
    set -- --input "$cycles" --syntakt "$syntakt" "$@"
else
    set -- --input "$cycles" "$@"
fi

exec "$PYTHON" "$ROOT/src/patcher/patch.py" "$@"
