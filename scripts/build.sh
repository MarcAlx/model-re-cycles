#!/bin/sh
set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(CDPATH= cd -- "$SCRIPT_DIR/.." && pwd)
FIRMWARES="$ROOT/official-firmwares"
IMAGE=model-re-cycles-builder:latest
DOCKER=${DOCKER:-$(command -v docker 2>/dev/null || true)}

if [ -z "$DOCKER" ]; then
    for candidate in "$HOME/.docker/bin/docker" /Applications/Docker.app/Contents/Resources/bin/docker; do
        if [ -x "$candidate" ]; then
            DOCKER=$candidate
            break
        fi
    done
fi
if [ -z "$DOCKER" ] || [ ! -x "$DOCKER" ]; then
    printf '%s\n' 'Docker CLI not found. Start Docker Desktop or install Docker Engine, then rerun ./scripts/build.sh.' >&2
    exit 1
fi
PATH=$(dirname -- "$DOCKER"):$PATH
export PATH

mkdir -p "$ROOT/output/patches"

cycles="$FIRMWARES/model-cycles_OS1.13.syx"
if [ ! -f "$cycles" ]; then
    printf 'Missing official Model:Cycles OS: %s\n' "$cycles" >&2
    exit 1
fi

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

eurorack=${EURORACK_DIR:-$ROOT/deps/eurorack}
if [ ! -d "$eurorack" ]; then
    printf 'Eurorack source directory not found: %s\n' "$eurorack" >&2
    exit 1
fi
eurorack=$(CDPATH= cd -- "$eurorack" && pwd)
if [ -n "$syntakt" ]; then
    set -- --syntakt /workspace/official-firmwares/"$(basename -- "$syntakt")" "$@"
fi

platform=$("$DOCKER" image inspect --format '{{.Os}}/{{.Architecture}}' "$IMAGE" 2>/dev/null || true)
if [ "$platform" != linux/amd64 ]; then
    printf 'Toolchain image %s is missing or is not linux/amd64; building it now.\n' "$IMAGE"
    if ! "$SCRIPT_DIR/init.sh"; then
        printf '%s\n' 'Could not build the Docker toolchain image; stopping before docker run.' >&2
        exit 1
    fi
fi
platform=$("$DOCKER" image inspect --format '{{.Os}}/{{.Architecture}}' "$IMAGE" 2>/dev/null || true)
if [ "$platform" != linux/amd64 ]; then
    printf 'Docker image %s is still unavailable in the active context. Run ./scripts/init.sh and check the active Docker context.\n' "$IMAGE" >&2
    exit 1
fi

exec "$DOCKER" run --rm \
    --pull=never \
    --platform linux/amd64 \
    --user "$(id -u):$(id -g)" \
    --volume "$ROOT:/workspace" \
    --volume "$eurorack:/eurorack:ro" \
    --workdir /workspace \
    "$IMAGE" \
    python3 /workspace/src/builder/build.py \
    --cycles /workspace/official-firmwares/model-cycles_OS1.13.syx \
    --eurorack /eurorack \
    "$@"
