"""Build the PPPCCC Monom ColdFire payload for the aggregate machine patch."""
from __future__ import annotations

import pathlib
import sys

import machine_icons


def build(stock_image: bytes, icons=None) -> tuple[int, bytes, list[tuple[int, bytes]], int, int]:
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
    C.icon = machine_icons.icon_image

    import g2_mono as mono
    import g2_sampler as sampler
    import g2_strings as strings

    icons = icons or {}
    sampler.ICON_FILE = icons.get('SMP')
    strings.ICON_FILE = icons.get('Vlvt')
    mono.ICON_FILE = icons.get('Monom')

    _, sampler_symbols, _ = sampler.build()
    _, _, string_symbols, _ = strings.build(sampler_symbols)
    code, data, symbols, _ = mono.build(string_symbols)
    payload = code + data
    if len(payload) > mono.ROOM:
        raise SystemExit(f"Monom PPPCCC payload is too large: {len(payload)} > {mono.ROOM}")
    return mono.ORG, payload, [], symbols["MUPD"], symbols["MRND"]
