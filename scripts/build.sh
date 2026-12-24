#!/bin/sh
set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(CDPATH= cd -- "$SCRIPT_DIR/.." && pwd)
FIRMWARES="$ROOT/tools/official-firmwares"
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

syntakt="$FIRMWARES/Syntakt_OS1.42.syx"
if [ ! -f "$syntakt" ]; then
    printf 'Missing official Syntakt OS: %s\n' "$syntakt" >&2
    exit 1
fi

default_eurorack=$(CDPATH= cd -- "$ROOT/deps/eurorack" && pwd)
eurorack=${EURORACK_DIR:-$default_eurorack}
if [ ! -d "$eurorack" ]; then
    printf 'Eurorack source directory not found: %s\n' "$eurorack" >&2
    exit 1
fi
eurorack=$(CDPATH= cd -- "$eurorack" && pwd)

platform=$("$DOCKER" image inspect --format '{{.Os}}/{{.Architecture}}' "$IMAGE" 2>/dev/null || true)
has_toolchains=false
if [ "$platform" = linux/amd64 ] && "$DOCKER" run --rm --pull=never --platform linux/amd64 "$IMAGE" \
    sh -c 'command -v m68k-elf-gcc >/dev/null 2>&1 && m68k-linux-gnu-gcc -dumpversion 2>/dev/null | grep -q "^13"' >/dev/null 2>&1; then
    has_toolchains=true
fi
if [ "$has_toolchains" != true ]; then
    printf 'Toolchain image %s is missing or outdated; building it now.\n' "$IMAGE"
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

if [ "$eurorack" = "$default_eurorack" ]; then
    exec "$DOCKER" run --rm \
        --pull=never \
        --platform linux/amd64 \
        --user "$(id -u):$(id -g)" \
        --volume "$ROOT:/workspace" \
        --workdir /workspace \
        "$IMAGE" \
        python3 /workspace/src/builder/build.py \
        --cycles /workspace/tools/official-firmwares/model-cycles_OS1.13.syx \
        --syntakt /workspace/tools/official-firmwares/Syntakt_OS1.42.syx \
        --eurorack /workspace/deps/eurorack \
        "$@"
else
    exec "$DOCKER" run --rm \
        --pull=never \
        --platform linux/amd64 \
        --user "$(id -u):$(id -g)" \
        --volume "$ROOT:/workspace" \
        --volume "$eurorack:/eurorack:ro" \
        --workdir /workspace \
        "$IMAGE" \
        python3 /workspace/src/builder/build.py \
        --cycles /workspace/tools/official-firmwares/model-cycles_OS1.13.syx \
        --syntakt /workspace/tools/official-firmwares/Syntakt_OS1.42.syx \
        --eurorack /eurorack \
        "$@"
fi
