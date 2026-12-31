"""Build the PPPCCC Vlvt ColdFire payload for the aggregate machine patch."""
from __future__ import annotations

import pathlib
import sys

import machine_icons


def build(stock_image: bytes, icons=None) -> tuple[int, bytes, list[tuple[int, bytes]], list[tuple[int, bytes]], int, int]:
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

    import g2_sampler as sampler
    import g2_strings as strings

    icons = icons or {}
    sampler.ICON_FILE = icons.get('SMP')
    strings.ICON_FILE = icons.get('Vlvt')

    if C.PAY != 0x43000000:
        raise SystemExit(f"unexpected PPPCCC payload base: {C.PAY:#x}")
    sampler_parts, sampler_symbols, _ = sampler.build()
    own_flags = strings.ORG + strings.ROOM - 8
    strings.KW = dict(strings.KW, OWN=own_flags)
    code, data, symbols, _ = strings.build(sampler_symbols)
    payload = code + data
    if len(payload) > strings.ROOM - 8:
        raise SystemExit(f"Vlvt PPPCCC payload is too large: {len(payload)} > {strings.ROOM - 8}")
    flags = (own_flags, bytes(8))
    sampler_payloads = [(sampler.PX_ORG, sampler_parts["PX"])]
    return strings.ORG, payload, sorted(sampler_payloads), [flags], symbols["SUPD8"], symbols["SRND8"]
