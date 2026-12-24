#!/bin/sh
set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(CDPATH= cd -- "$SCRIPT_DIR/.." && pwd)
IMAGE=model-re-cycles-builder:latest
FIRMWARE="$ROOT/output/syx/model-re-cycles.syx"
BASELINE="$ROOT/tools/official-firmwares/model-cycles_OS1.13.syx"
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
    printf '%s\n' 'Docker CLI not found. Start Docker Desktop or install Docker Engine, then rerun ./scripts/test.sh.' >&2
    exit 1
fi
PATH=$(dirname -- "$DOCKER"):$PATH
export PATH

if [ ! -f "$FIRMWARE" ]; then
    printf 'Missing modified firmware: %s\nRun ./scripts/build.sh and ./scripts/patch.sh first.\n' "$FIRMWARE" >&2
    exit 1
fi
if [ ! -f "$BASELINE" ]; then
    printf 'Missing official Model:Cycles OS for comparison: %s\n' "$BASELINE" >&2
    exit 1
fi

# Build/refresh the shared image. The test stays entirely in Docker, including
# its Python 3.12 environment and the patched Unicorn engine.
"$SCRIPT_DIR/init.sh"

exec "$DOCKER" run --rm \
    --pull=never \
    --platform linux/amd64 \
    --user "$(id -u):$(id -g)" \
    --volume "$ROOT:/workspace" \
    --workdir /workspace \
    --env HOME=/tmp \
    --env PYTHONDONTWRITEBYTECODE=1 \
    --env UV_PROJECT_ENVIRONMENT=/workspace/output/digiemu-docker-venv \
    --env UV_CACHE_DIR=/tmp/uv-cache \
    --env UV_LINK_MODE=copy \
    "$IMAGE" \
    /bin/sh -ec '
        cd /workspace/tools/digiemu
        uv sync --locked --project . --python 3.12
        if ! uv run --locked --project . python -m emu.unicorn_compat >/dev/null 2>&1; then
            echo "Installing the patched Unicorn engine in the Docker environment..."
            PYTHON=/workspace/output/digiemu-docker-venv/bin/python \
                tools/install-patched-unicorn.sh
        fi
        echo "Running digiemu firmware check against the official Model:Cycles OS..."
        exec uv run --locked --project . \
            python -m emu.portable \
            --home /workspace/output/digiemu-docker-home \
            --check /workspace/output/syx/model-re-cycles.syx \
            --baseline /workspace/tools/official-firmwares/model-cycles_OS1.13.syx
    '
