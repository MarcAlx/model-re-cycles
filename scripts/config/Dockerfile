FROM debian:bookworm-slim

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONDONTWRITEBYTECODE=1 \
    M68K_CROSS=m68k-linux-gnu- \
    M68K_ELF_CROSS=m68k-linux-gnu-

RUN apt-get update \
    && apt-get install --no-install-recommends --yes \
        binutils-m68k-linux-gnu \
        build-essential \
        ca-certificates \
        cmake \
        gcc-m68k-linux-gnu \
        g++-m68k-linux-gnu \
        git \
        ninja-build \
        pkg-config \
        python3 \
        python3-pip \
        python3-unicorn \
    && rm -rf /var/lib/apt/lists/*

RUN python3 -m pip install --break-system-packages --no-cache-dir uv \
    && UV_PYTHON_INSTALL_DIR=/opt/uv-python uv python install 3.12

ENV UV_PYTHON_INSTALL_DIR=/opt/uv-python
WORKDIR /workspace
