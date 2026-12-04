#!/bin/sh
set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(CDPATH= cd -- "$SCRIPT_DIR/.." && pwd)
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
    printf '%s\n' 'Docker CLI not found. Start Docker Desktop or install Docker Engine, then rerun ./scripts/init.sh.' >&2
    exit 1
fi
PATH=$(dirname -- "$DOCKER"):$PATH
export PATH

if ! "$DOCKER" info >/dev/null 2>&1; then
    printf '%s\n' 'Docker CLI was found, but the daemon is not running. Start Docker Desktop/Engine, then rerun ./scripts/init.sh.' >&2
    exit 1
fi

printf 'Building the Linux toolchain image (%s)...\n' "$IMAGE"
DOCKER_DEFAULT_PLATFORM=linux/amd64 "$DOCKER" build --tag "$IMAGE" --file "$SCRIPT_DIR/config/Dockerfile" "$SCRIPT_DIR/config"
platform=$("$DOCKER" image inspect --format '{{.Os}}/{{.Architecture}}' "$IMAGE")
if [ "$platform" != linux/amd64 ]; then
    printf 'Built image has unexpected platform %s (expected linux/amd64).\n' "$platform" >&2
    exit 1
fi
printf '%s\n' 'Ready: Linux m68k toolchain and Python build dependencies are available in Docker.'
