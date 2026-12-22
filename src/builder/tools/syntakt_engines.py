"""Syntakt DSP engine analyzer, relocator, and SRAM layout builder.

Extracted and adapted from references/Modded-Cycles (gen_sdvintage_exact.py,
gen_syntakt_machines.py, gen_syntakt_engines.py) so all five Syntakt engines
(SD VINTAGE, CP VINTAGE, SY TOY, SY BITS, SY SWARM) can be included alongside
the existing MCTE machines.
"""
import pathlib
import re
import tempfile

import os_dsp
import toolchain as gx

BASE = gx.BASE
ST_CODE = (0x40000400, 0x4004f6e0)
ST_BSS = (0x4404f000, 0x44050000)

CATALOG = {
    "sd": dict(
        label="SD VINTAGE",
        name="SDVtg",
        engine=6,
        update=0x40008074,
        render=0x4000847a,
        image=1,
        decay=33,
        knobs=(
            ("Inharm", "INHM", 0),
            ("Freq Complex", "FCMP", 110),
            ("Pitch Sweep", "SWEP", 74),
            ("Mod Envelope", "MENV", 80),
        ),
    ),
    "cp": dict(
        label="CP VINTAGE",
        name="CPVtg",
        engine=7,
        update=0x40008580,
        render=0x40008988,
        image=3,
        decay=32,
        knobs=(
            ("Body Char", "BODY", 24),
            ("Balance", "BAL", 25),
            ("Spacing Crunch", "SPCR", 46),
            ("Body Envelope", "BENV", 37),
        ),
    ),
    "toy": dict(
        label="SY TOY",
        name="SYToy",
        engine=8,
        update=0x40008ae8,
        render=0x40008d58,
        image=4,
        decay=60,
        knobs=(
            ("Form", "FORM", 24),
            ("Impact", "IMP", 60),
            ("Bright", "BRIG", 110),
            ("Partial Decay", "PART", 64),
        ),
        code_end=0x40008e0c,
        tables_high=((0x4003be38, 0x4003de38),),
        imm={0x800098ec},
    ),
    "bits": dict(
        label="SY BITS",
        name="SYBit",
        engine=9,
        update=0x40008e0c,
        render=0x400091e0,
        image=4,
        decay=60,
        knobs=(
            ("Detune", "DET", 52, 40, 88),
            ("Balance", "BAL", 102),
            ("Rate Redux", "SRR", 0),
            ("Waveform", "WAVE", 21),
        ),
        punch_on=80,
        roots=(0x40006646,),
        code_end=0x400092ec,
        tables_high=((0x4003de38, 0x4003ee38),),
        imm={
            0x80004f74,
            0x80005778,
            0x80005f7c,
            0x80006780,
            0x80006f84,
            0x80007788,
            0x8000c888,
            0x8000d08c,
            0x8000d890,
            0x8000e094,
            0x8000a064,
        },
    ),
    "swarm": dict(
        label="SY SWARM",
        name="SYSwm",
        engine=10,
        update=0x400092ec,
        render=0x400096e8,
        image=5,
        decay=75,
        knobs=(
            ("Noise Mod", "NMOD", 20),
            ("Detune Anim", "ANIM", 15),
            ("Detune", "DET", 70),
            ("Osc Mix", "MIX", 127),
        ),
        punch_off=2,
        punch_on=1,
        code_end=0x400097dc,
        tables_high=((0x4003ee38, 0x40040038),),
        imm={0x80009c58, 0x80009cec, 0x80009d80, 0x80009e14},
    ),
}

BASE_GEN = "toy"
CODE_START = 0x40002544
TABLES_LOW = (
    (0x4000e488, 0x40010490),
    (0x40014980, 0x40016b90),
    (0x40028438, 0x4003be38),
)

BASE_ROOTS = (0x40008074, 0x4000847a, 0x40003ee0, 0x4000255e, 0x40002544)
BASE_IMM_ADDR = {
    0x4404f954,
    0x80004b70,
    0x80008c60,
    0x8000945c,
    0x80009580,
    0x800096a4,
    0x800097c8,
    0x8000a080,
    0x8000a484,
    0x40014b80,
    0x40015b80,
    0x4000f48c,
    0x4000e488,
    0x80004a50,
    0x80004a70,
    0x80004af0,
}
IMM_NUM = {0x80000000}
BRANCH = re.compile(r"b(ra|sr|cc|cs|eq|ne|ge|gt|le|lt|hi|ls|mi|pl|vc|vs)[swl]?$")

SCRATCH_POOL = (0x8000beb8, 0x8000c8e8)
SRAM_MAP = (
    (0x80008c60, 0x8000945c, SCRATCH_POOL[0]),
    (0x8000945c, 0x80009c58, SCRATCH_POOL[0] + 128),
    (0x80009c58, 0x80009ea8, SCRATCH_POOL[0] + 2008),
    (0x80004b70, 0x80004f74, 0x8000eee4),
)
SCRATCH_HEADS = ((0x80008c60, 292, 7), (0x8000945c, 292, 7), (0x80009c58, 148, 4))
SINE = SRAM_MAP[3]

CHORD_BANKS = ((0x80001c5c, 0x800074b4), (0x8000cac0, 0x8000eae0))
SRAM_TABLES = (
    (0x8000a080, 0x8000a888),
    (0x80006f84, 0x80007788),
)
GUARD = 16
VOICES = 6
ST_VSTRIDE = 1800

CY_SRAM_INIT = ((0x4019b590, 0x401a2a50, 0x80000000), (0x401a2a50, 0x401aa140, 0x80008000))


def sram_moved(a):
    for lo, hi, dst in SRAM_MAP:
        if lo <= a < hi:
            return a - lo + dst
    return None


def sram_init(image, init, a, n):
    for lo, hi, dst in init:
        if dst <= a and a + n <= dst + hi - lo:
            return bytes(image[lo - BASE + a - dst:][:n])
    return None


def check_sram_map(img, st_img):
    heads = sorted((sram_moved(s + k * step), s + k * step) for s, step, n in SCRATCH_HEADS for k in range(n))
    for (a, sa), (b, sb) in zip(heads, heads[1:]):
        if a + 128 > b:
            raise SystemExit(f"!! scratch buffers {sa:#x} and {sb:#x} overlap in SRAM")
    if heads[0][0] < SCRATCH_POOL[0] or heads[-1][0] + 128 > SCRATCH_POOL[1]:
        raise SystemExit("!! scratch buffers outside Cycles scratch pool")
    lo, hi, dst = SINE
    if sram_init(st_img, gx.ST_SRAM_INIT, lo, hi - lo) != sram_init(img, CY_SRAM_INIT, dst, hi - lo):
        raise SystemExit("!! Syntakt sine table differs from Cycles")


def generation(codes):
    order = list(CATALOG)
    return tuple(order[: max(order.index(BASE_GEN), max(order.index(c) for c in codes)) + 1])


def disasm(img, tmp):
    path = tmp / "sec7.bin"
    path.write_bytes(img)
    out = gx.run(
        [
            gx.CROSS + "objdump",
            "-D",
            "-b",
            "binary",
            "-m",
            "m68k:isa-c:emac",
            f"--adjust-vma={BASE:#x}",
            f"--start-address={ST_CODE[0]:#x}",
            f"--stop-address={ST_CODE[1]:#x}",
            str(path),
        ]
    )
    ins = {}
    for line in out.splitlines():
        m = re.match(r"\s*([0-9a-f]+):\t([0-9a-f ]+)\t(\S+)\s*(.*)$", line)
        if m:
            ins[int(m.group(1), 16)] = (len(m.group(2).replace(" ", "")) // 2, m.group(3), m.group(4).strip())
    return ins


def values(ops, immediates=True):
    out = [int(x, 16) for x in re.findall(r"0x([0-9a-f]+)", ops)]
    if immediates:
        out += [int(x) & 0xFFFFFFFF for x in re.findall(r"#(-?\d+)", ops)]
    return out


def closure(ins, roots):
    funcs, insns, todo = set(), set(), list(roots)
    while todo:
        f = todo.pop()
        if f in funcs:
            continue
        funcs.add(f)
        stack, seen = [f], set()
        while stack:
            a = stack.pop()
            if a in seen or a not in ins:
                continue
            seen.add(a)
            insns.add(a)
            size, mn, ops = ins[a]
            for v in values(ops):
                if not ST_CODE[0] <= v < ST_CODE[1] or v not in ins:
                    continue
                if mn in ("jsr", "bsrw", "bsrl", "bsrs"):
                    todo.append(v)
                elif (mn == "lea" and "%pc@" in ops) or (mn == "lea" and re.search(r",%a[0-6]$", ops)):
                    prev = max((p for p in ins if p < v), default=None)
                    if prev is not None and ins[prev][1] in ("rts", "rte"):
                        todo.append(v)
                elif BRANCH.match(mn) or mn == "jmp":
                    stack.append(v)
            if mn in ("rts", "rte") or mn in ("bra", "bras", "braw", "bral", "jmp"):
                continue
            stack.append(a + size)
    return funcs, insns


def code_blocks(ins, insns):
    runs = []
    for a in sorted(insns):
        if runs and a - runs[-1][1] <= 2:
            runs[-1][1] = a + ins[a][0]
        else:
            runs.append([a, a + ins[a][0]])
    return [tuple(r) for r in runs]


def st_sram_src(a):
    for lo, hi, dst in gx.ST_SRAM_INIT:
        if dst <= a < dst + hi - lo:
            return lo + a - dst
    raise SystemExit(f"!! {a:#x} outside Syntakt initialized SRAM")


def layout(gen, blocks, pay, tables_at):
    banks, at = [], pay
    for lo, hi in CHORD_BANKS:
        banks.append((at, lo, hi - lo))
        at += hi - lo
    stage_end = at
    stage, pads, at = [], [], pay
    for lo, hi in blocks:
        if (lo - at) % 4:
            pads.append(at)
            at += 2
        stage.append((lo, hi, at))
        at += hi - lo
    tabs = []
    for lo, hi in SRAM_TABLES:
        at += (lo - GUARD - at) % 4
        tabs.append((lo, hi, at + GUARD))
        at += hi - lo + 2 * GUARD
    voices = []
    for b0, _, n in banks:
        at = max(at, b0)
        while len(voices) < VOICES and (at + 7) // 8 * 8 + ST_VSTRIDE <= b0 + n:
            at = (at + 7) // 8 * 8
            voices.append(at)
            at += ST_VSTRIDE
        if at > b0 + n:
            raise SystemExit(f"!! Syntakt SRAM code/tables overflow: {at - b0} B")
    if len(voices) < VOICES:
        raise SystemExit(f"!! only {len(voices)} Syntakt voices fit in SRAM")

    def run(x):
        for b0, r0, n in banks:
            if b0 <= x < b0 + n:
                return x - b0 + r0
        return x

    copies = (
        list(stage)
        + [(st_sram_src(lo - GUARD), st_sram_src(hi + GUARD), dst - GUARD) for lo, hi, dst in tabs]
        + [
            (st_sram_src(0x80000000 + ST_VSTRIDE * i), st_sram_src(0x80000000 + ST_VSTRIDE * (i + 1)), v)
            for i, v in enumerate(voices)
        ]
    )
    high = tuple(t for c in gen for t in CATALOG[c].get("tables_high", ()))
    sdram, at = [], stage_end
    dst_sram = pay + 0x20000
    st_bss_at = pay + 0x30000
    for group, limit in ((TABLES_LOW, dst_sram), (high, None)):
        if limit is None:
            at = tables_at
        for lo, hi in group:
            at += (lo - at) % 8
            sdram.append((lo, hi, at))
            at += hi - lo
        if limit is not None and at > limit:
            raise SystemExit(f"!! TABLES_LOW overflow: {at:#x} > {limit:#x}")
    copies += sdram
    chord_at = (at + 0xFF) & ~0xFF
    end = chord_at + sum(hi - lo for lo, hi in CHORD_BANKS)
    move = (
        [(lo, hi, run(dst)) for lo, hi, dst in stage]
        + [(lo, hi, run(dst)) for lo, hi, dst in tabs]
        + sdram
        + [*SRAM_MAP, (0x80000000, 0x80010000, dst_sram), (*ST_BSS, st_bss_at)]
    )
    return dict(
        copies=copies,
        move=tuple(move),
        stage=stage,
        pads=pads,
        stage_end=stage_end,
        run=run,
        banks=banks,
        voices=[run(v) for v in voices],
        chord_at=chord_at,
        end=(end + 0xFF) & ~0xFF,
    )


def relocations(st_img, ins, insns, segments, pc_ok, imm_addr):
    def move(v):
        for lo, hi, dst in segments:
            if lo <= v < hi:
                return v - lo + dst
        return None

    relocs, ambiguous = [], []
    for a in sorted(insns):
        size, mn, ops = ins[a]
        if BRANCH.match(mn):
            continue
        raw = st_img[a - BASE:a - BASE + size]
        if "%pc@" in ops:
            for v in values(ops, immediates=False):
                if not any(lo <= v < hi for lo, hi in pc_ok):
                    raise SystemExit(f"!! {a:#x} {mn} {ops}: PC-relative target outside copied code")
        absolute = set(values(ops, immediates=False))
        for v in set(values(ops)):
            if v not in absolute and v not in imm_addr:
                if (ST_CODE[0] <= v < ST_CODE[1] or 0x80000000 <= v < 0x80010000 or ST_BSS[0] <= v < ST_BSS[1]) and v not in IMM_NUM:
                    ambiguous.append(f"{a:#x} {mn} {ops}: immediate {v:#x}")
                continue
            new = move(v)
            if new is None:
                if ST_CODE[0] <= v < 0x44100000 or 0x80000000 <= v < 0x80010000 or 0xFC000000 <= v < 0xFD000000:
                    raise SystemExit(f"!! {a:#x} {mn} {ops}: address {v:#x} outside copied ranges")
                continue
            pat = v.to_bytes(4, "big")
            k = raw.find(pat)
            if k < 0:
                if "%pc@" in ops:
                    continue
                raise SystemExit(f"!! {a:#x} {mn} {ops}: field for {v:#x} not found")
            if raw.find(pat, k + 1) >= 0:
                raise SystemExit(f"!! {a:#x}: {v:#x} appears twice in instruction")
            relocs.append((a + k, v, new))
    if ambiguous:
        raise SystemExit("!! ambiguous immediates:\n   " + "\n   ".join(ambiguous))
    return relocs


def code_patches(st_img, ins, insns, lay, relocs, pay):
    lo0, hi0 = pay, lay["stage_end"]
    orig = bytearray(hi0 - lo0)
    for lo, hi, dst in lay["copies"]:
        if lo0 <= dst < hi0:
            orig[dst - lo0:dst - lo0 + hi - lo] = st_img[lo - BASE:hi - BASE]
    for a in lay["pads"]:
        orig[a - lo0:a - lo0 + 2] = b"\x4e\x71"
    new = bytearray(orig)

    def stage_of(va):
        return next(dst + va - lo for lo, hi, dst in lay["stage"] if lo <= va < hi)

    def run_of(va):
        return lay["run"](stage_of(va))

    for va, old, nv in relocs:
        at = stage_of(va) - lo0
        if new[at:at + 4] != old.to_bytes(4, "big"):
            raise SystemExit(f"!! relocation mismatch at {va:#x}")
        new[at:at + 4] = nv.to_bytes(4, "big")
    moved = 0
    for a in sorted(insns):
        size, mn, ops = ins[a]
        branch = bool(BRANCH.match(mn))
        if not branch and "%pc@" not in ops:
            continue
        t = values(ops, immediates=False)[0]
        raw = st_img[a - BASE:a - BASE + size]
        if branch:
            k, n = (1, 1) if size == 2 else (2, 2) if size == 4 else (2, 4)
            base = 2
        else:
            k = next((k for k in range(2, size - 1, 2) if int.from_bytes(raw[k:k + 2], "big", signed=True) == t - (a + k)), None)
            if k is None:
                raise SystemExit(f"!! {a:#x} {mn} {ops}: PC-relative disp not found")
            n, base = 2, k
        if int.from_bytes(raw[k:k + n], "big", signed=True) != t - (a + base):
            raise SystemExit(f"!! {a:#x} {mn} {ops}: unexpected disp")
        d = run_of(t) - (run_of(a) + base)
        if not -(1 << (8 * n - 1)) <= d < 1 << (8 * n - 1) or (n == 1 and d in (0, -1)):
            raise SystemExit(f"!! {a:#x} {mn} {ops}: new disp {d} out of range")
        if d != t - (a + base):
            moved += 1
            at = stage_of(a) + k - lo0
            new[at:at + n] = d.to_bytes(n, "big", signed=True)
    patches, p = [], 0
    while p < len(new):
        if new[p] != orig[p]:
            if p + 4 > len(new):
                raise SystemExit("!! patch crosses end of staging area")
            patches.append((lo0 + p, bytes(orig[p:p + 4]), bytes(new[p:p + 4])))
            p += 4
        else:
            p += 1
    return patches, moved


_ANALYSIS = {}


def analyse(st_img, gen, pay, tables_at):
    roots = BASE_ROOTS + tuple(x for c in gen for x in (CATALOG[c]["update"], CATALOG[c]["render"], *CATALOG[c].get("roots", ())))
    imm_addr = set(BASE_IMM_ADDR) | {a for c in gen for a in CATALOG[c].get("imm", ())}
    key = (gen, pay, tables_at)
    if key not in _ANALYSIS:
        with tempfile.TemporaryDirectory() as d:
            ins = disasm(st_img, pathlib.Path(d))
        funcs, insns = closure(ins, roots)
        code = (CODE_START, max(CATALOG[c].get("code_end", 0) for c in gen))
        if not all(code[0] <= a < code[1] for a in insns):
            bad = [hex(a) for a in sorted(insns) if not code[0] <= a < code[1]][:4]
            raise SystemExit(f"!! code outside expected range: {bad}")
        missed = sorted(
            {
                v
                for a in insns
                if ins[a][1] == "lea"
                for v in values(ins[a][2], immediates=False)
                if ST_CODE[0] <= v < code[1] and v in ins and v not in insns
            }
        )
        if missed:
            raise SystemExit(f"!! unfollowed function pointers: {[hex(v) for v in missed]}")
        blocks = code_blocks(ins, insns)
        lay = layout(gen, blocks, pay, tables_at)
        relocs = relocations(st_img, ins, insns, lay["move"], blocks, imm_addr)
        patches, moved = code_patches(st_img, ins, insns, lay, relocs, pay)
        _ANALYSIS[key] = dict(
            lay=lay,
            blocks=blocks,
            patches=patches,
            moved=moved,
            relocs=len(relocs),
            funcs=len(funcs),
            code_bytes=sum(ins[a][0] for a in insns),
        )
    return _ANALYSIS[key]
