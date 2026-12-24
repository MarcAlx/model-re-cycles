#!/usr/bin/env python3
"""Applies MCTE / model-re-cycles JSON patches to an official Model:Cycles OS 1.13
SysEx file and writes the rebuilt firmware image (default: output/syx/model-re-cycles.syx).

Inspired by references/MCTE/firmware/patch.py and references/MCTE/firmware/tools/build.py.
"""
from __future__ import annotations

import argparse
import array
import collections
import hashlib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))

import aplib_grow  # noqa: E402
from mtlib import aplib, container, syx  # noqa: E402
from mtlib.syx import BYTES_PER_MSG, unwrap, wrap  # noqa: E402

DEFAULT_INPUT = ROOT / "tools" / "official-firmwares" / "model-cycles_OS1.13.syx"
DEFAULT_SYNTAKT = ROOT / "tools" / "official-firmwares" / "Syntakt_OS1.42.syx"
DEFAULT_OUTPUT = ROOT / "output" / "syx" / "model-re-cycles.syx"
DEFAULT_TWEAKS_DIR = ROOT / "output" / "patches"

SYNTAKT_OFFICIAL = {
    "1.42": "ded3c59fdb909eb9e2c3307b30a486452c8fa6947b12c14e0ce35a187b7f37c1",
    "1.41": "8e2488f462c4a5656396a895f113bcd415e9900fa8709340dccf45d4cb9ed19e",
}
SYNTAKT_DSP_SHA256 = "daf6451cf9587c0b628e901b7bb6b25f4e2633d448c534c0c181dd35ec783bc2"
SYNTAKT_PRODUCT, SYNTAKT_V, SYNTAKT_C0 = (0x16, 0x35, 0x2C)

MODS = [
    "rel-macro-acid-t9-t8-ubsaw-606-909-smp-gran-wave-rumbl-vacf-metl2-xmod-dx-growl-atmos-empty-bias-707-midi",
    "latching-mute",
    "browser-scroll",
    "trig-preview",
    "boot-anim-te",
    "multiline-browser",
    "level-pan-values",
    "mod-settings",
    "cpu-monitor",
    "track-filter-te",
    "usb-recover",
    "lfo-polarity",
    "sidechain",
    "track-select",
    "sidechain-project",
    "machine-click",
    "midi-dump",
    "lfo2-te",
]
EXPECT_MAIN_OS = "87067de64fc694622ac320043773f217dec9462b20b2c6bc998981aa3206e590"

BASE = 0x40000400
END_LIMIT = 0x40200000
HEX_RE = re.compile(r"(?:[0-9a-fA-F]{2})*")


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def unhex(s: str) -> bytes:
    if not isinstance(s, str) or not HEX_RE.fullmatch(s):
        raise SystemExit(f"!! invalid hex string: {str(s)[:24]}")
    return bytes.fromhex(s)


def old_len(w: dict) -> int:
    return len(bytes.fromhex(w["old"])) if "old" in w else w["old_len"]


def old_is(w: dict, cur: bytes) -> bool:
    if "old" in w:
        return cur == bytes.fromhex(w["old"])
    return len(cur) == w["old_len"] and sha(cur) == w["old_sha256"]


def load_tweaks(tweaks_dir: pathlib.Path):
    device_file = tweaks_dir / "device.json"
    if not device_file.is_file():
        raise SystemExit(f"!! missing device.json in {tweaks_dir}")
    dev = json.loads(device_file.read_text(encoding="utf-8"))
    tweaks = {}
    for f in sorted(tweaks_dir.glob("[0-9]*.json")):
        t = json.loads(f.read_text(encoding="utf-8"))
        tweaks[t["id"]] = t
    return dev, tweaks


def cmd_list(tweaks_dir: pathlib.Path, dev: dict, tweaks: dict) -> None:
    print(f"{dev['device']} OS {dev['os']} ({tweaks_dir})")
    for t in tweaks.values():
        excl = f"  (conflicts with: {', '.join(t['conflicts'])})" if t.get("conflicts") else ""
        print(f"  {t['id']:20} {t['name']}{excl}")


def check_conflicts(chosen: list) -> None:
    ids = {t["id"] for t in chosen}
    for t in chosen:
        for other in t.get("conflicts", []):
            if other in ids:
                raise SystemExit(f"!! {t['id']} and {other} conflict (both touch the same bytes)")
        for need in t.get("requires", []):
            if need not in ids:
                raise SystemExit(f"!! {t['id']} also requires {need}")


def cave_zones(main_os: bytes, chosen: list):
    zones = {}
    for t in chosen:
        for w in t["writes"]:
            old = bytes.fromhex(w.get("old", ""))
            if len(old) < 2 or old.count(0xFF) != len(old):
                continue
            lo, hi = w["off"], w["off"] + len(old)
            while lo > 0 and main_os[lo - 1] == 0xFF:
                lo -= 1
            zones[lo] = max(hi, zones.get(lo, hi))
    return sorted(zones.items())


def refs_into(main_os: bytes, zones):
    w = array.array("H", main_os[:len(main_os) & ~1])
    if sys.byteorder == "little":
        w.byteswap()
    vz = [(lo + BASE, hi + BASE) for lo, hi in zones]
    lo_all, hi_all = min(a for a, _ in vz), max(b for _, b in vz)

    def inside(tgt: int) -> bool:
        return lo_all <= tgt < hi_all and any(a <= tgt < b for a, b in vz)

    def s16(x: int) -> int:
        return x - 0x10000 if x & 0x8000 else x

    sure, doubt = [], []
    n = len(w)
    for i in range(n - 1):
        x, va = w[i], BASE + 2 * i
        v = (x << 16) | w[i + 1]
        if inside(v):
            sure.append((va, v, "32-bit constant"))
        t = None
        if (x & 0x3F) == 0x3A and (
            (x & 0xF1FF) == 0x41FA
            or x in (0x487A, 0x4EFA, 0x4EBA)
            or ((x & 0xC000) == 0 and (x & 0x3000))
        ):
            t, kind = va + 2 + s16(w[i + 1]), "(d16,PC) addressing"
        elif (x & 0xF000) == 0x6000:
            d8 = x & 0xFF
            if d8 == 0:
                t = va + 2 + s16(w[i + 1])
            elif d8 == 0xFF:
                t = va + 2 + ((((w[i + 1] << 16) | (w[i + 2] if i + 2 < n else 0)) ^ 0x80000000) - 0x80000000)
            else:
                t = va + 2 + (d8 - 0x100 if d8 & 0x80 else d8)
            kind = "branch"
        if t is not None and inside(t):
            doubt.append((va, t, kind))
    return sure, doubt


def known_ref(known, chosen, zones, hit):
    va, tgt, _ = hit
    zlo, zhi = next((lo, hi) for lo, hi in zones if lo + BASE <= tgt < hi + BASE)
    for k in known or ():
        if int(k["ref"], 16) != va:
            continue
        lo, hi = int(k["lo"], 16) - BASE, int(k["hi"], 16) - BASE
        spans = [(w["off"], w["off"] + old_len(w)) for t in chosen for w in t["writes"]]
        if all(lo <= a and b <= hi for a, b in spans if a < zhi and b > zlo):
            return k
    return None


def check_caves(main_os: bytes, chosen: list, force: bool, dirty: bytearray, patched: bytes, known=None) -> None:
    zones = cave_zones(main_os, chosen)
    if not zones:
        return
    sure, doubt = refs_into(main_os, zones)

    def rewritten(hit) -> bool:
        o = hit[0] - BASE
        if not any(dirty[o:o + 4]):
            return False
        if hit[2] == "32-bit constant":
            v = int.from_bytes(patched[o:o + 4], "big")
            if any(lo + BASE <= v < hi + BASE for lo, hi in zones):
                return False
        return True

    sure = [h for h in sure if not rewritten(h)]
    doubt = [h for h in doubt if not rewritten(h)]
    if known:
        sure = [h for h in sure if not known_ref(known, chosen, zones, h)]
    if not sure:
        return
    print("!! original image points into a 0xFF cave used by a tweak:")
    for va, tgt, kind in sure:
        print(f"   0x{va:08x}: {kind} -> 0x{tgt:08x}")
    if not force:
        raise SystemExit("!! refusing to overwrite referenced cave (use --force-cave to override)")


def apply_writes(main_os: bytes, chosen: list):
    data = bytearray(main_os)
    dirty = bytearray(len(main_os))
    for t in chosen:
        for w in t["writes"]:
            off = w["off"]
            n_old = old_len(w)
            new = unhex(w["new"])
            if not isinstance(off, int) or isinstance(off, bool) or off < 0 or off + n_old > len(data):
                raise SystemExit(f"!! {t['id']}: write out of section 3 bounds (off {off})")
            cur = bytes(data[off:off + n_old])
            ok = old_is(w, cur)
            if cur == new and not ok:
                continue
            if not ok:
                raise SystemExit(
                    f"!! {t['id']} @ {off}: unexpected original bytes ({n_old} B, found {cur.hex()[:64]})"
                )
            data[off:off + len(new)] = new
            for k in range(off, off + len(new)):
                dirty[k] = 1
    return bytes(data), dirty


def load_syntakt_dsp(path: pathlib.Path, expect_info: dict | None = None) -> bytes:
    if not path.is_file():
        raise SystemExit(f"!! Syntakt OS firmware not found: {path}")
    raw = path.read_bytes()
    allowed = expect_info.get("os", SYNTAKT_OFFICIAL) if expect_info else SYNTAKT_OFFICIAL
    if sha(raw) not in allowed.values():
        raise SystemExit(f"!! {path} is not an official Syntakt OS ({' or '.join(allowed)})")
    msgs = syx._split(raw)
    if len(msgs) < 3:
        raise SystemExit("!! not a valid Syntakt SysEx file")
    head, data = msgs[0], msgs[1:-1]
    if head[1:4] != syx.ELEKTRON or head[4] != SYNTAKT_PRODUCT:
        raise SystemExit("!! not a Syntakt SysEx file")
    streams = collections.defaultdict(list)
    for n, m in enumerate(data):
        if len(m) != syx.MSG_LEN or m[syx.CS_OFF] != syx.checksum(m, SYNTAKT_V, SYNTAKT_C0 - m[7]):
            raise SystemExit(f"!! Syntakt packet {n}: invalid checksum")
        streams[m[7]].append(m)
    body = b"".join(syx.unpack7(m[syx.PAYLOAD_OFF:syx.PAYLOAD_END]) for k in sorted(streams) for m in streams[k])
    c = container.parse(body)
    sec_id = expect_info.get("section", 7) if expect_info else 7
    s = next((sec for sec in c["sections"] if sec["id"] == sec_id), None)
    if s is None:
        raise SystemExit(f"!! Syntakt section {sec_id} not found")
    chunk = c["blob"][s["off"]:s["off"] + s["size"]]
    try:
        img = aplib.depack(chunk)[0]
    except Exception:
        img = chunk
    expect_sha = expect_info.get("section_sha256", SYNTAKT_DSP_SHA256) if expect_info else SYNTAKT_DSP_SHA256
    if sha(img) != expect_sha:
        raise SystemExit(f"!! unexpected Syntakt section {sec_id} SHA-256")
    return img


def payload_runtime(t: dict, main_os: bytes, st_img: bytes | None = None) -> bytes:
    ap_ = t["append"]
    dest, size = int(ap_["dest"], 16), ap_["size"]
    out = bytearray(size)
    for part in ap_["parts"]:
        at = int(part["dest"], 16) - dest
        if "syntakt" in part:
            if st_img is None:
                raise SystemExit(f"!! {t['id']}: requires --syntakt Syntakt_OS1.42.syx")
            lo, hi = (int(x, 16) for x in part["syntakt"])
            chunk = st_img[lo - BASE:hi - BASE]
        elif "cycles" in part:
            lo, hi = (int(x, 16) for x in part["cycles"])
            chunk = main_os[lo - BASE:hi - BASE]
        else:
            chunk = unhex(part["hex"])
        out[at:at + len(chunk)] = chunk
    for va, old, new in ap_["reloc"]:
        at = int(va, 16) - dest
        o, n = unhex(old), unhex(new)
        if len(o) != 4 or len(n) != 4 or not 0 <= at <= len(out) - 4:
            raise SystemExit(f"!! reloc {va}: expected 4 bytes inside payload")
        if out[at:at + 4] != o:
            raise SystemExit(f"!! reloc {va}: expected {old}, found {out[at:at + 4].hex()}")
        out[at:at + 4] = n
    return bytes(out)


def payload_image(t: dict, runtime: bytes) -> bytes:
    ap_ = t["append"]
    if "compress" in ap_:
        if ap_["compress"] != "aplib":
            raise SystemExit(f"!! {t['id']}: unsupported compression {ap_['compress']!r}")
        if "syntakt" in ap_:
            return aplib_grow.pack_dense(runtime)
        chunk = aplib_grow.pack(runtime)
        if ap_.get("stored") and len(chunk) != ap_["stored"]:
            dense = aplib_grow.pack_dense(runtime)
            if len(dense) <= len(chunk):
                chunk = dense
        return chunk
    if "pack" not in ap_:
        return runtime
    dest, out, kept = int(ap_["dest"], 16), bytearray(), bytearray(runtime)
    for a, n in ap_["pack"]:
        at = int(a, 16) - dest
        out += runtime[at:at + n]
        kept[at:at + n] = bytes(n)
    if any(kept):
        raise SystemExit(f"!! {t['id']}: non-zero bytes outside packed slices")
    return bytes(out)


def build_payload(chosen: list, main_os: bytes, st_img: bytes | None = None) -> bytes:
    apps = sorted((t for t in chosen if t.get("append")), key=lambda t: t["order"])
    if not apps:
        return b""
    out = bytearray()
    for t in apps:
        ap_ = t["append"]
        if BASE + len(main_os) + len(out) != int(ap_["at"], 16):
            raise SystemExit(f"!! {t['id']}: image does not end at {ap_['at']}")
        rt = payload_runtime(t, main_os, st_img)
        chunk = payload_image(t, rt)
        out += chunk
        print(f"  payload {t['id']}: {ap_['size']} B -> {len(chunk)} B ({len(ap_['reloc'])} relocs)")
    if BASE + len(main_os) + len(out) > END_LIMIT:
        raise SystemExit(f"!! grown OS exceeds {END_LIMIT:#x}")
    return bytes(out)


def default_tweak_ids(tweaks: dict) -> list[str]:
    if MODS[0] in tweaks:
        return list(MODS)
    rel = [tid for tid in tweaks if tid.startswith("rel-syntakt-")] or [tid for tid in tweaks if tid.startswith("rel-")]
    if len(rel) != 1:
        raise SystemExit(f"!! expected one release machine tweak in tweaks-dir, found: {rel}")
    return [rel[0], *MODS[1:]]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("-i", "--input", default=str(DEFAULT_INPUT), help=f"official OS .syx (default: {DEFAULT_INPUT})")
    ap.add_argument("--syntakt", default=str(DEFAULT_SYNTAKT), help=f"official Syntakt OS .syx (default: {DEFAULT_SYNTAKT})")
    ap.add_argument("-o", "--output", default=str(DEFAULT_OUTPUT), help=f"output .syx (default: {DEFAULT_OUTPUT})")
    ap.add_argument(
        "--tweaks-dir",
        default=str(DEFAULT_TWEAKS_DIR),
        help=f"directory of tweak JSON files (default: {DEFAULT_TWEAKS_DIR})",
    )
    ap.add_argument("-t", "--tweaks", help="comma-separated list of tweak ids (default: MCTE patch set)")
    ap.add_argument("--all", action="store_true", help="apply all tweaks in --tweaks-dir")
    ap.add_argument("--list", action="store_true", help="list available tweaks and exit")
    ap.add_argument("--expect-mainos", help="expected SHA-256 of the patched MAIN OS")
    ap.add_argument("--force-cave", action="store_true", help="ignore referenced 0xFF cave warnings")
    args = ap.parse_args()

    tweaks_dir = pathlib.Path(args.tweaks_dir).expanduser()
    dev, tweaks = load_tweaks(tweaks_dir)
    if args.list:
        cmd_list(tweaks_dir, dev, tweaks)
        return 0

    in_path = pathlib.Path(args.input).expanduser()
    if not in_path.is_file():
        print(f"!! input firmware not found: {in_path}", file=sys.stderr)
        return 1

    raw = in_path.read_bytes()
    stream, info = unwrap(raw)
    c = container.parse(stream)
    s3 = next(s for s in c["sections"] if s["id"] == 3)
    main_os, ops = aplib.depack(c["blob"][s3["off"]:s3["off"] + s3["size"]])

    if sha(raw) != dev["stock_syx_sha256"] and sha(main_os) != dev["section_sha256"]:
        raise SystemExit("!! input file does not match official Model:Cycles OS 1.13")
    if sha(main_os) != dev["section_sha256"]:
        raise SystemExit("!! section 3 SHA-256 does not match reference MAIN OS")
    print(f"Target: {dev['device']} OS {dev['os']}")

    using_default_set = not args.all and not args.tweaks
    if args.all:
        chosen = list(tweaks.values())
    else:
        wanted = default_tweak_ids(tweaks) if using_default_set else [x.strip() for x in args.tweaks.split(",") if x.strip()]
        chosen = []
        for tid in wanted:
            if tid not in tweaks:
                raise SystemExit(f"!! unknown tweak: {tid}")
            chosen.append(tweaks[tid])

    check_conflicts(chosen)
    chosen.sort(key=lambda t: t["order"])
    for t in chosen:
        print(f"  + {t['id']}: {t['name']}")

    st_needs = [t["append"].get("syntakt") for t in chosen if t.get("append") and ("syntakt" in t["append"] or any("syntakt" in p for p in t["append"]["parts"]))]
    st_img = load_syntakt_dsp(pathlib.Path(args.syntakt).expanduser(), st_needs[0]) if st_needs else None

    patched, dirty = apply_writes(main_os, chosen)
    check_caves(main_os, chosen, args.force_cave, dirty, patched, dev.get("cave_refs_ok"))
    payload = build_payload(chosen, main_os, st_img)
    orig_len = len(patched)
    if payload:
        patched = patched + payload
        dirty = dirty + bytearray(b"\x01") * len(payload)

    main_sha = sha(patched)
    print(f"  {sum(dirty)} bytes modified out of {len(patched)}")
    print(f"  patched MAIN OS SHA-256: {main_sha}")

    expect_sha = args.expect_mainos
    if expect_sha is None and using_default_set and all(m in tweaks for m in MODS):
        expect_sha = EXPECT_MAIN_OS
    if expect_sha and main_sha != expect_sha.lower():
        raise SystemExit(f"!! patched MAIN OS SHA-256 mismatch (expected {expect_sha.lower()})")

    if payload:
        new_s3 = aplib_grow.repack_grow(patched, ops, dirty, orig_len)
        if aplib.depack(new_s3)[0] != patched:
            raise SystemExit("!! grown OS repack verification failed")
    else:
        new_s3 = aplib.repack(patched, ops, dirty)

    msg = c["blob"][:len(c["blob"]) - container.DIGEST_LEN]
    expect = c["blob"][len(c["blob"]) - container.DIGEST_LEN:]
    plain = []
    for s in c["sections"]:
        try:
            plain.append(aplib.depack(c["blob"][s["off"]:s["off"] + s["size"]])[0])
        except Exception:
            pass
    key = container.find_key(plain, msg, expect)
    if not key:
        raise SystemExit("!! HMAC key not found")

    blob = container.rebuild(c, {3: new_s3}, key)
    out_stream = container.build_stream(blob, BYTES_PER_MSG)
    out_raw = wrap(out_stream, info["product"], info["start_seq"])

    out_path = pathlib.Path(args.output).expanduser()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(out_raw)
    print(f"\nWrote {out_path} ({len(out_raw)} bytes)")
    print(f"  .syx SHA-256: {sha(out_raw)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
