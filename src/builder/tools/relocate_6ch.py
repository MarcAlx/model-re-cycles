"""Generate the USB-upgrade-safe six-channel patch from its base patch."""
import argparse
import json
import os
import pathlib

import sprites

BASE = 0x40000400
STUBS = [
    ("prime6", 0x4019b136,
     "4e71203c009000802540000424bcdead00017212e789254100204ef9400027fe", 0x400027e8, 0x400027fe),
    ("token6", 0x4019b182,
     "4e71204020042200e988e789d0812800484442444ef940002a4c", 0x40002a42, 0x40002a4c),
    ("tracks6", 0x4019b1e0,
     "4fefffd448d707ff2241781f2c03cc84e2886f000028247c8000185845f26c007e06241202c222c2"
     "45ea008053876600fff25286cc8453806e00ffdc4cd707ff4fef002c4ef940002a26", 0x40002a06, 0x40002a26),
    ("dstoff6", 0x4019b244,
     "2200e988e789d0812239404a05e8d2804ef9400029ee", 0x400029e4, 0x400029ee),
]
DESCRIPTORS = (0x4019b132, 0x4019b2b6)
MODE_TABLE = (0x4013e544, 0x4013e544 + 4 * 0x28)
CAVE = sprites.zone(0x4015c044)
RINGS = {
    0x4000253b: "0420",
    0x40002564: "9de821",
    0x400027b3: "0824",
    0x400029b9: "0820",
    0x400027d3: "90c4fc00a8",
    0x400029d2: "c2fc00a84e71",
    0x4000281f: "08b2",
}
DROPPED = (0x400027ce,)


def load_stubs(source):
    written = {}
    for write in source["writes"]:
        for index, value in enumerate(bytes.fromhex(write["new"])):
            written[write["off"] + BASE + index] = value
    out = []
    for name, va, hexcode, hook, ret in STUBS:
        code = bytes.fromhex(hexcode)
        uncovered = []
        for index, value in enumerate(code):
            got = written.get(va + index)
            if got is None:
                uncovered.append(va + index)
            elif got != value:
                raise SystemExit(
                    f"!! {name}: byte at 0x{va + index:08x} is {got:02x}, expected {value:02x} in source patch"
                )
        if len(uncovered) > 2:
            raise SystemExit(f"!! {name}: {len(uncovered)} source bytes are not covered")
        if code[-6:-4] != b"\x4e\xf9" or int.from_bytes(code[-4:], "big") != ret:
            raise SystemExit(f"!! {name}: invalid jump back to 0x{ret:08x}")
        out.append((name, va, code, hook, uncovered))
    return out


def centered(stubs, cave):
    lo, size = cave
    first = stubs[0][1]
    span = max(va + len(code) for _, va, code, _, _ in stubs) - first
    at = lo + (size - span) // 2
    return at - ((at - first) % 16)


def derive(source, cave, at=None):
    import usb_steady
    import voice_loop

    stubs = load_stubs(source)
    at = centered(stubs, cave) if at is None else at
    delta = at - stubs[0][1]
    if delta % 16:
        raise SystemExit(f"!! --at {at:#010x}: must preserve the original 16-byte alignment")
    lo, size = cave
    for name, va, code, _, _ in stubs:
        if not (lo <= va + delta and va + delta + len(code) <= lo + size):
            raise SystemExit(f"!! {name} would fall outside cave 0x{lo:08x}..0x{lo + size - 1:08x}")
    targets = {va: va + delta for _, va, _, _, _ in stubs}

    writes, dropped, hooks = [], [], 0
    for write in source["writes"]:
        va = write["off"] + BASE
        if DESCRIPTORS[0] <= va < DESCRIPTORS[1] or MODE_TABLE[0] <= va < MODE_TABLE[1]:
            dropped.append(va)
            continue
        new = bytes.fromhex(write["new"])
        if new[:2] == b"\x4e\xf9" and int.from_bytes(new[2:6], "big") in targets:
            new = new[:2] + targets[int.from_bytes(new[2:6], "big")].to_bytes(4, "big") + new[6:]
            hooks += 1
        writes.append({"off": write["off"], "old": write["old"], "new": new.hex()})
    if hooks != 4 or len(dropped) != 13:
        raise SystemExit(f"!! unexpected derivation: {hooks} hooks, {len(dropped)} dropped writes; expected 4 and 13")

    fixed = set()
    for write in writes:
        va = write["off"] + BASE
        if va in RINGS:
            new = RINGS[va]
            if len(new) != len(write["new"]):
                raise SystemExit(f"!! {va:#010x}: unexpected ring write size")
            write["new"] = new
            fixed.add(va)
    if fixed != set(RINGS):
        missing = sorted(set(RINGS) - fixed)
        raise SystemExit(f"!! ring writes not found: {list(map(hex, missing))}")

    count = len(writes)
    writes = [write for write in writes if write["off"] + BASE not in DROPPED]
    if len(writes) != count - len(DROPPED):
        raise SystemExit("!! expected ring write to remove was not found")
    end = lo
    for name, va, code, _, _ in stubs:
        if name == "tracks6":
            room = min(next_va for _, next_va, _, _, _ in stubs if next_va > va) - va
            code, _ = usb_steady.assemble("tracks6.S", va + delta)
            if len(code) > room:
                raise SystemExit(f"!! tracks6.S: {len(code)} bytes exceed the {room}-byte slot")
        writes.append({"off": va + delta - BASE, "old": "ff" * len(code), "new": code.hex()})
        end = max(end, va + delta + len(code))
    if end > usb_steady.FEED_AT or lo != usb_steady.MASK:
        raise SystemExit(f"!! stubs end at {end:#010x}, past feed.S at {usb_steady.FEED_AT:#010x}")

    writes += usb_steady.writes()
    writes += voice_loop.writes()
    writes.sort(key=lambda write: write["off"])
    return {
        "id": "6ch-usbup",
        "order": 11,
        "name": "Sortie multipiste 6 canaux, upgrade USB conserve",
        "description": [
            "Meme sortie 6 canaux que 6ch-multiout, stubs loges dans la cave",
            f"0x{lo:08x} au lieu des descripteurs USB CDC et MIDI seule (notes/13).",
            "Cette cave est le masque 0xFF d'un sprite : le sprite est redirige vers un masque",
            "identique (meme rendu), voir tools/sprites.py et notes/14.",
            "Descripteurs et table des modes USB restent d'origine : CONFIG > UPGRADE par USB fonctionne.",
            "Flux USB robuste (notes/35) : chaque bloc part au debut de l'interruption suivante, a heure fixe,",
            "au lieu de juste apres son calcul ; file alignee au demarrage ; ring de 9 cases au lieu de 8 ;",
            "copie des 6 pistes deroulee (memes octets). Preuve : tools/emu/test_usb_in.py.",
            "Boucle des voix : division des pistes par 2 plus courte (tools/voice_loop.py, notes/36), memes valeurs.",
            f"Genere par tools/relocate_6ch.py depuis 6ch-multiout (decalage des stubs : {delta:#x}).",
        ],
        "device": source["device"],
        "os": source["os"],
        "section": source["section"],
        "conflicts": ["6ch-multiout"],
        "writes": writes,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cycles", required=True, type=pathlib.Path,
                        help="official Model:Cycles OS 1.13 .syx path")
    parser.add_argument("--src", required=True, type=pathlib.Path,
                        help="generated 10-6ch-multiout.json path")
    parser.add_argument("--out", required=True, type=pathlib.Path,
                        help="generated 11-6ch-usbup.json path")
    args = parser.parse_args()
    os.environ["MC_CYCLES"] = str(args.cycles)
    source = json.loads(args.src.read_text(encoding="utf-8"))
    tweak = derive(source, CAVE)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(tweak, indent=1) + "\n", encoding="utf-8")
    print(f"Wrote {tweak['id']} ({len(tweak['writes'])} writes) to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
