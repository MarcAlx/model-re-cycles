FROM debian:bookworm-slim

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONDONTWRITEBYTECODE=1 \
    M68K_CROSS=m68k-linux-gnu- \
    M68K_ELF_CROSS=m68k-linux-gnu-

RUN apt-get update \
    && apt-get install --no-install-recommends --yes \
        binutils-m68k-linux-gnu \
        ca-certificates \
        gcc-m68k-linux-gnu \
        g++-m68k-linux-gnu \
        python3 \
        python3-unicorn \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace
