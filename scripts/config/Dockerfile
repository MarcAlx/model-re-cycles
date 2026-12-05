FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONDONTWRITEBYTECODE=1 \
    M68K_CROSS=m68k-linux-gnu- \
    M68K_ELF_CROSS=m68k-elf- \
    PATH="/opt/m68k-elf/bin:${PATH}" \
    UV_PYTHON_INSTALL_DIR=/opt/uv-python

ARG BINUTILS_VERSION=2.47
ARG GCC_VERSION=16.2.0

RUN apt-get update \
    && apt-get install --no-install-recommends --yes \
        binutils-m68k-linux-gnu \
        bison \
        build-essential \
        ca-certificates \
        cmake \
        curl \
        flex \
        g++-m68k-linux-gnu \
        gcc-m68k-linux-gnu \
        git \
        libgmp-dev \
        libisl-dev \
        libmpc-dev \
        libmpfr-dev \
        ninja-build \
        pkg-config \
        python3 \
        python3-pip \
        python3-unicorn \
        texinfo \
        xz-utils \
        zlib1g-dev \
    && rm -rf /var/lib/apt/lists/*

RUN set -eux; \
    mkdir -p /tmp/src /tmp/build-binutils /tmp/build-gcc; \
    curl -fsSL --retry 3 "https://ftpmirror.gnu.org/gnu/binutils/binutils-${BINUTILS_VERSION}.tar.xz" \
        | tar -xJ -C /tmp/src; \
    cd /tmp/build-binutils; \
    "/tmp/src/binutils-${BINUTILS_VERSION}/configure" \
        --target=m68k-elf \
        --prefix=/opt/m68k-elf \
        --disable-nls \
        --disable-werror; \
    make -j"$(nproc)"; \
    make install; \
    curl -fsSL --retry 3 "https://ftpmirror.gnu.org/gnu/gcc/gcc-${GCC_VERSION}/gcc-${GCC_VERSION}.tar.xz" \
        | tar -xJ -C /tmp/src; \
    cd /tmp/build-gcc; \
    "/tmp/src/gcc-${GCC_VERSION}/configure" \
        --target=m68k-elf \
        --prefix=/opt/m68k-elf \
        --enable-languages=c \
        --without-headers \
        --with-newlib \
        --disable-nls \
        --disable-shared \
        --disable-threads \
        --disable-libssp \
        --disable-libquadmath \
        --disable-libgomp \
        --disable-libatomic \
        --disable-multilib; \
    make -j"$(nproc)" all-gcc; \
    make install-gcc; \
    rm -rf /tmp/src /tmp/build-binutils /tmp/build-gcc

RUN python3 -m pip install --break-system-packages --no-cache-dir uv \
    && uv python install 3.12

WORKDIR /workspace
