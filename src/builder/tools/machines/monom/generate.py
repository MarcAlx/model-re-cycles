"""Build the PPPCCC Monom ColdFire payload for the aggregate machine patch."""
from __future__ import annotations

import pathlib
import struct
import sys


def _icon(path: pathlib.Path) -> tuple[int, int, bytes]:
    raw = path.read_bytes()
    if raw[:2] != b"BM":
        raise SystemExit(f"unsupported bitmap: {path}")
    pixels_at = struct.unpack_from("<I", raw, 10)[0]
    width, signed_height = struct.unpack_from("<ii", raw, 18)
    bits, compression = struct.unpack_from("<HH", raw, 28)
    if bits != 1 or compression != 0:
        raise SystemExit(f"expected an uncompressed 1-bit bitmap: {path}")
    height = abs(signed_height)
    stride = ((width + 31) // 32) * 4
    palette = (raw[pixels_at - 8:pixels_at - 4], raw[pixels_at - 4:pixels_at])
    colors = [sum(entry[:3]) / 3 for entry in palette]
    out = bytearray()
    words = (height + 31) // 32
    for x in range(width):
        column = 0
        for y in range(height):
            file_y = height - 1 - y if signed_height > 0 else y
            bit = (raw[pixels_at + file_y * stride + x // 8] >> (7 - x % 8)) & 1
            if colors[bit] < 128:
                column |= 1 << (32 * words - 1 - y)
        out.extend(column.to_bytes(4 * words, "big"))
    return width, height, bytes(out)


def build(stock_image: bytes) -> tuple[int, bytes, list[tuple[int, bytes]], int, int]:
    """Return the PPPCCC payload and its update/render entry points."""
    machines = pathlib.Path(__file__).resolve().parents[1]
    source = machines / "pppccc" / "src" / "v2"
    if not source.is_dir():
        raise SystemExit(f"vendored PPPCCC source is missing: {source}")
    sys.path.insert(0, str(source.parent))
    sys.path.insert(0, str(source))
    import common as C

    # The project build image does not ship PPPCCC's optional Capstone checker.
    C.check_cf = lambda code, base: None
    C.gen_solo.ORIG_IMAGE = stock_image
    C.icon = _icon

    import g2_mono as mono
    import g2_sampler as sampler
    import g2_strings as strings

    _, sampler_symbols, _ = sampler.build()
    _, _, string_symbols, _ = strings.build(sampler_symbols)
    code, data, symbols, _ = mono.build(string_symbols)
    payload = code + data
    if len(payload) > mono.ROOM:
        raise SystemExit(f"Monom PPPCCC payload is too large: {len(payload)} > {mono.ROOM}")
    return mono.ORG, payload, [], symbols["MUPD"], symbols["MRND"]
