#!/usr/bin/env python3
"""Rebuilds every tweak of the Techno Edition from these sources and YOUR official model-cycles_OS1.13.syx,
writes the JSON patches to output/patches/ (or --out), and (--check) compares them with the MCTE references
in references/MCTE/firmware/tweaks/model-cycles_OS1.13/.
"""
import argparse
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
TOOLS = HERE / "tools"
WORK_ROOT = HERE / "tweaks"
WORK = WORK_ROOT / "model-cycles_OS1.13"
DEFAULT_OUT = ROOT / "output" / "patches"
DEFAULT_SYNTAKT = ROOT / "tools" / "official-firmwares" / "Syntakt_OS1.42.syx"
REF = ROOT / "references" / "MCTE" / "firmware" / "tweaks" / "model-cycles_OS1.13"
RUNS = [
    ('gen_latching_mute', (), '01-latching-mute.json'),
    ('gen_mod_settings', (), '12-mod-settings.json'),
    ('gen_sidechain', (), '63-sidechain.json'),
    ('gen_track_select', (), '64-track-select.json'),
    ('gen_sc_project', (), '65-sidechain-project.json'),
    ('gen_cpu_monitor', (), '61-cpu-monitor.json'),
    ('gen_machine_click', (), '66-machine-click.json'),
    ('gen_lfo_polarity', (), '67-lfo-polarity.json'),
    ('gen_midi_dump', (), '68-midi-dump.json'),
    ('gen_track_filter', ('--soft', '--release'), '48-track-filter-te.json'),
    ('gen_lfo2', ('--release',), '69-lfo2-te.json'),
    ('gen_boot_anim', ('--variant', 'te'), '43-boot-anim-te.json'),
    ('gen_multiline_browser', (), '44-multiline-browser.json'),
    ('gen_level_pan', (), '46-level-pan-values.json'),
    ('gen_usb_recover', (), '96-usb-recover.json'),
    ('gen_machines', ('--own', '--release'), '24-rel-*.json'),
]
DATA_FILES = ('02-trig-preview.json', '03-browser-scroll.json')
DATA = ['trig-preview', 'browser-scroll']
sys.path.insert(0, str(TOOLS))


def hashed(t, ids):
    """the form of references/MCTE/firmware/tweaks : stock bytes as length + SHA-256, conflicts among these tweaks only"""
    t = json.loads(json.dumps(t))
    for w in t.get("writes", []):
        if "old" in w:
            old = bytes.fromhex(w["old"])
            if old and old.count(0xFF) != len(old) and old.count(0) != len(old):
                w["old_len"], w["old_sha256"] = len(old), hashlib.sha256(old).hexdigest()
                del w["old"]
    if "conflicts" in t:
        t["conflicts"] = [c for c in t["conflicts"] if c in ids]
        if not t["conflicts"]:
            del t["conflicts"]
    return t


def unhash(t, img):
    for w in t["writes"]:
        if "old_sha256" in w:
            b = img[w["off"]:w["off"] + w["old_len"]]
            if hashlib.sha256(b).hexdigest() != w["old_sha256"]:
                raise SystemExit("!! not the official MAIN OS 1.13")
            w["old"] = b.hex()
            del w["old_len"], w["old_sha256"]
    return t


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cycles", required=True, help="the official model-cycles_OS1.13.syx from elektron.se")
    ap.add_argument("--eurorack", required=True, help="clone of pichenettes/eurorack (MACRO)")
    ap.add_argument("--syntakt", default=str(DEFAULT_SYNTAKT), help="official Syntakt OS 1.42 .syx from elektron.se")
    ap.add_argument("--out", default=str(DEFAULT_OUT), help=f"output directory (default: {DEFAULT_OUT})")
    ap.add_argument("--check", action="store_true", help="compare with the MCTE reference tweaks")
    ap.add_argument("--ref", default=str(REF), help=argparse.SUPPRESS)
    args = ap.parse_args()
    import os_file
    img = os_file.main_os_from_syx(args.cycles)
    ref = pathlib.Path(args.ref)
    out_dir = pathlib.Path(args.out)

    shutil.rmtree(WORK_ROOT, ignore_errors=True)
    WORK.mkdir(parents=True, exist_ok=True)
    made_names = []
    try:
        shutil.copy2(ref / "device.json", WORK / "device.json")
        for p in sorted((HERE / "inputs").glob("*.json")):
            (WORK / p.name).write_text(
                json.dumps(unhash(json.loads(p.read_text(encoding="utf-8")), img), indent=1) + "\n",
                encoding="utf-8",
            )
        env = dict(os.environ)
        env.setdefault("GIT_CONFIG_COUNT", "1")
        env.setdefault("GIT_CONFIG_KEY_0", "safe.directory")
        env.setdefault("GIT_CONFIG_VALUE_0", "*")
        has_m68k_elf = bool(shutil.which("m68k-elf-gcc"))
        if shutil.which("m68k-linux-gnu-gcc"):
            env["M68K_ELF_CROSS"] = "m68k-linux-gnu-"
        elif has_m68k_elf:
            env["M68K_ELF_CROSS"] = "m68k-elf-"
        multiout = WORK / "10-6ch-multiout.json"
        subprocess.run(
            [sys.executable, str(TOOLS / "gen_6ch_multiout.py"), "--cycles", str(args.cycles), "--out", str(multiout)],
            check=True,
            cwd=HERE,
            env=env,
        )
        made_names.append(multiout.name)
        usbup = WORK / "11-6ch-usbup.json"
        subprocess.run(
            [sys.executable, str(TOOLS / "relocate_6ch.py"), "--cycles", str(args.cycles),
             "--src", str(multiout), "--out", str(usbup)],
            check=True,
            cwd=HERE,
            env=env,
        )
        made_names.append(usbup.name)
        for gen, extra, name in RUNS:
            cmd = [sys.executable, str(TOOLS / f"{gen}.py"), "--cycles", str(args.cycles), *extra]
            if gen == "gen_machines":
                cmd += ["--eurorack", args.eurorack, "--syntakt", args.syntakt]
            run_env = dict(env)
            if gen == "gen_mod_settings" and has_m68k_elf:
                run_env["M68K_CROSS"] = "m68k-elf-"
            print("==", " ".join([gen, *extra]), flush=True)
            subprocess.run(cmd, check=True, cwd=HERE, env=run_env)
            made_names += [p.name for p in sorted(WORK.glob(name))]

        out_dir.mkdir(parents=True, exist_ok=True)
        for old_p in out_dir.glob("24-*.json"):
            old_p.unlink()
        shutil.copy2(WORK / "device.json", out_dir / "device.json")
        for fn in DATA_FILES:
            src = ref / fn
            if src.exists():
                (out_dir / fn).write_text(
                    json.dumps(unhash(json.loads(src.read_text(encoding="utf-8")), img), indent=1) + "\n",
                    encoding="utf-8",
                )
        for fn in made_names:
            shutil.copy2(WORK / fn, out_dir / fn)
        print(f"Wrote {len(made_names) + len(DATA_FILES) + 1} files to {out_dir}")
    finally:
        shutil.rmtree(WORK_ROOT, ignore_errors=True)

    if not args.check:
        return 0
    made = [out_dir / fn for fn in made_names]
    ids = {json.loads(p.read_text(encoding="utf-8"))["id"] for p in made} | set(DATA)
    bad = 0
    for p in made:
        raw = json.loads(p.read_text(encoding="utf-8"))
        mine = hashed(raw, ids)
        r = ref / p.name
        if r.exists():
            theirs = hashed(json.loads(r.read_text(encoding="utf-8")), ids)
            same = all(mine.get(k) == theirs.get(k) for k in ("id", "writes", "symbols", "append"))
            print(f"  {p.name} : {'same' if same else 'DIFFERENT'}")
            bad += not same
        elif p.name in ("10-6ch-multiout.json", "11-6ch-usbup.json"):
            ok = bool(raw.get("writes")) and all(
                img[w["off"]:w["off"] + len(bytes.fromhex(w["old"]))] == bytes.fromhex(w["old"])
                for w in raw["writes"] if "old" in w
            )
            print(f"  {p.name} : {'built (local six-channel sources)' if ok else 'INVALID'}")
            bad += not ok
        elif p.name.startswith("24-rel-syntakt-"):
            ok = bool(raw.get("writes")) and bool(raw.get("append", {}).get("syntakt")) and all(
                img[w["off"]:w["off"] + len(bytes.fromhex(w["old"]))] == bytes.fromhex(w["old"])
                for w in raw["writes"] if "old" in w
            )
            print(f"  {p.name} : {'built (syntakt + mcte)' if ok else 'INVALID'}")
            bad += not ok
        else:
            print(f"  {p.name} : MISSING REF")
            bad += 1
    print("all tweaks rebuilt identically" if not bad else f"!! {bad} tweak(s) differ")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
