#!/bin/sh
set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
ROOT=$(CDPATH= cd -- "$SCRIPT_DIR/.." && pwd)
IMAGE=model-re-cycles-builder:latest
DOCKER=${DOCKER:-$(command -v docker 2>/dev/null || true)}

download_file() {
    url=$1
    destination=$2
    if [ ! -s "$destination" ]; then
        mkdir -p "$(dirname -- "$destination")"
        printf 'Downloading %s...\n' "$(basename -- "$destination")"
        curl -fL --retry 3 --output "$destination" "$url"
    fi
}

extract_firmware() {
    url=$1
    archive_name=$2
    firmware_name=$3
    destination="$ROOT/tools/official-firmwares/$firmware_name"

    if [ -s "$destination" ]; then
        return
    fi

    mkdir -p "$ROOT/tools/official-firmwares"
    temp_dir=$(mktemp -d "${TMPDIR:-/tmp}/model-re-cycles-init.XXXXXX")
    trap 'rm -rf "$temp_dir"' EXIT HUP INT TERM
    archive="$temp_dir/$archive_name"
    extract_dir="$temp_dir/extracted"
    mkdir -p "$extract_dir"

    printf 'Downloading and extracting %s...\n' "$firmware_name"
    curl -fL --retry 3 --output "$archive" "$url"
    unzip -q "$archive" -d "$extract_dir"
    syx_count=$(find "$extract_dir" -type f -name '*.syx' | wc -l | tr -d ' ')
    if [ "$syx_count" -ne 1 ]; then
        printf 'Expected one .syx file in %s, found %s.\n' "$archive_name" "$syx_count" >&2
        exit 1
    fi
    syx_path=$(find "$extract_dir" -type f -name '*.syx' -print)
    cp "$syx_path" "$destination"
    rm -rf "$temp_dir"
    trap - EXIT HUP INT TERM
}

download_file \
    'https://www.elektron.se/media/2026/06/Elektron_Transfer_1.10.4.dmg' \
    "$ROOT/tools/apps/Elektron_Transfer_1.10.4.dmg"
download_file \
    'https://github.com/elekloader/digiemu/releases/download/v0.4.1/digiemu-macos-arm64-0.4.1.dmg' \
    "$ROOT/tools/apps/digiemu-macos-arm64-0.4.1.dmg"
download_file \
    'https://www.elektron.se/media/2026/03/Transfer-User-Manual_ENG_OS1.10_260304.pdf' \
    "$ROOT/docs/manual/official/Transfer-User-Manual_ENG_OS1.10_260304.pdf"
download_file \
    'https://www.elektron.se/media/2024/10/Transfer-User-Manual_10006JPN-A.pdf' \
    "$ROOT/docs/manual/official/Transfer-User-Manual_10006JPN-A.pdf"
download_file \
    'https://www.elektron.se/media/2024/10/Model-Cycles-User-Manual_ENG_OS1.13_241030.pdf' \
    "$ROOT/docs/manual/official/Model-Cycles-User-Manual_ENG_OS1.13_241030.pdf"
download_file \
    'https://www.elektron.se/media/2025/01/Model-Cycles_User-Manual_JPN_OS1.11-2.pdf' \
    "$ROOT/docs/manual/official/Model-Cycles_User-Manual_JPN_OS1.11-2.pdf"
download_file \
    'https://www.elektron.se/media/2026/10/Syntakt-User-Manual_ENG_OS1.42_260930.pdf' \
    "$ROOT/docs/manual/official/Syntakt-User-Manual_ENG_OS1.42_260930.pdf"
download_file \
    'https://www.elektron.se/media/2025/09/Syntakt_User_Manual_JA_OS1.20_230303.pdf' \
    "$ROOT/docs/manual/official/Syntakt_User_Manual_JA_OS1.20_230303.pdf"
download_file \
    'https://www.elektron.se/media/2024/09/Syntakt_Quick_Guide_ENG_220928.pdf' \
    "$ROOT/docs/manual/official/Syntakt_Quick_Guide_ENG_220928.pdf"
extract_firmware \
    'https://www.elektron.se/media/2024/09/model-cycles_OS1.13.zip' \
    'model-cycles_OS1.13.zip' \
    'model-cycles_OS1.13.syx'
extract_firmware \
    'https://www.elektron.se/media/2026/10/Syntakt_OS1.42_dist.zip' \
    'Syntakt_OS1.42_dist.zip' \
    'Syntakt_OS1.42.syx'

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
