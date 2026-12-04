#!/usr/bin/env python3
"""Build JSON patches from the curated sources and your official Model:Cycles OS 1.13.

    python3 src/builder/build.py --cycles official-firmwares/model-cycles_OS1.13.syx \\
        [--eurorack deps/eurorack] [--check]

    python3 src/builder/build.py --cycles official-firmwares/model-cycles_OS1.13.syx \\
        --syntakt official-firmwares/Syntakt_OS1.42.syx [--engines sd,cp,toy,bits,swarm]

Needs Python 3.8+ and an m68k cross toolchain. MCTE MACRO uses deps/eurorack by
default, including its stmlib submodule; override the path with --eurorack.
When building with Syntakt engines, MACRO and ACID are added to the same
machine set. Syntakt engine patches use your official Syntakt OS at
generation and apply time, and do not embed its firmware bytes. Generated
Cycles-derived patch data goes under output/patches/ and must stay local.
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
REPO_ROOT = HERE.parents[1]
TOOLS = HERE / "tools"
OUT = REPO_ROOT / "output" / "patches" / "model-cycles_OS1.13"
REF = REPO_ROOT / "references" / "MCTE" / "firmware" / "tweaks" / "model-cycles_OS1.13"
DEFAULT_EURORACK = REPO_ROOT / "deps" / "eurorack"
RUNS = [('gen_mod_settings', (), '12-mod-settings.json'), ('gen_sidechain', (), '63-sidechain.json'), ('gen_track_select', (), '64-track-select.json'), ('gen_sc_project', (), '65-sidechain-project.json'), ('gen_machine_click', (), '66-machine-click.json'), ('gen_lfo_polarity', (), '67-lfo-polarity.json'), ('gen_cpu_monitor', (), '61-cpu-monitor.json'), ('gen_midi_dump', (), '68-midi-dump.json'), ('gen_track_filter', ('--soft', '--release'), '48-track-filter-te.json'), ('gen_lfo2', ('--release',), '69-lfo2-te.json'), ('gen_boot_anim', ('--variant', 'te'), '43-boot-anim-te.json'), ('gen_multiline_browser', (), '44-multiline-browser.json'), ('gen_level_pan', (), '46-level-pan-values.json'), ('gen_usb_recover', (), '96-usb-recover.json'), ('gen_machines', ('--own', '--release'), '24-rel-*.json')]
SYNTAKT_ENGINES = ('sd', 'cp', 'toy', 'bits', 'swarm')
MCTE_MACHINE_TWEAK = 'rel-macro-acid-t9-t8-ubsaw-606-909-smp-gran-wave-rumbl-vacf-metl2-xmod-dx-growl-atmos-empty-bias-707-midi'
DATA = ['trig-preview', 'browser-scroll']
sys.path.insert(0, str(TOOLS))


def hashed(t, ids):
    """the form of ../firmware/tweaks : stock bytes as length + SHA-256, conflicts among these tweaks only"""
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
    ap.add_argument("--eurorack", default=str(DEFAULT_EURORACK),
                    help=f"pichenettes/eurorack checkout (default: {DEFAULT_EURORACK})")
    ap.add_argument("--syntakt", help="official Syntakt OS 1.42 or 1.41; add its engines with MCTE MACRO and ACID")
    ap.add_argument("--engines", default=",".join(SYNTAKT_ENGINES),
                     help="Syntakt engines in the generated machine set (default: all five)")
    ap.add_argument("--check", action="store_true", help="compare with the tweaks the patcher uses")
    ap.add_argument("--ref", default=str(REF), help=argparse.SUPPRESS)
    args = ap.parse_args()
    if not pathlib.Path(args.eurorack).is_dir():
        ap.error(f"eurorack checkout not found: {args.eurorack} (initialize deps/eurorack or pass --eurorack)")
    import os_file
    img = os_file.main_os_from_syx(args.cycles)
    ref = pathlib.Path(args.ref)
    OUT.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ref / "device.json", OUT / "device.json")
    for filename in ("02-trig-preview.json", "03-browser-scroll.json"):
        shutil.copy2(ref / filename, OUT / filename)
    for p in sorted((HERE / "inputs").glob("*.json")):
        (OUT / p.name).write_text(json.dumps(unhash(json.loads(p.read_text(encoding="utf-8")), img), indent=1)
                                  + "\n", encoding="utf-8")
    env = dict(os.environ)
    if "M68K_ELF_CROSS" not in env and not shutil.which("m68k-elf-gcc") and shutil.which("m68k-linux-gnu-gcc"):
        env["M68K_ELF_CROSS"] = "m68k-linux-gnu-"     # no m68k-elf-*: the Debian/Ubuntu cross compiler
    made = []
    selected_runs = RUNS[:-1] if args.syntakt else RUNS
    for gen, extra, name in selected_runs:
        cmd = [sys.executable, str(TOOLS / f"{gen}.py"), "--cycles", str(args.cycles), *extra]
        if gen == "gen_machines":
            cmd += ["--eurorack", args.eurorack]
        print("==", " ".join([gen, *extra]), flush=True)
        subprocess.run(cmd, check=True, cwd=HERE, env=env)
        made += sorted(OUT.glob(name))
    if args.syntakt:
        cmd = [sys.executable, str(TOOLS / "gen_syntakt_engines.py"), "--cycles", str(args.cycles),
               "--syntakt", str(args.syntakt), "--engines", args.engines,
               "--eurorack", args.eurorack]
        print("== Syntakt engines:", args.engines, flush=True)
        subprocess.run(cmd, check=True, cwd=HERE, env=env)
        selected = set(args.engines.split(","))
        expected = "syntakt-" + "-".join(e for e in SYNTAKT_ENGINES if e in selected)
        for p in OUT.glob("24-syntakt-*.json"):
            if json.loads(p.read_text(encoding="utf-8"))["id"] == expected:
                tweak = json.loads(p.read_text(encoding="utf-8"))
                tweak["conflicts"] = sorted(set(tweak.get("conflicts", ())) |
                                            {MCTE_MACHINE_TWEAK, "machine-click"})
                p.write_text(json.dumps(tweak, indent=1) + "\n", encoding="utf-8")
                made.append(p)
                break
        else:
            raise SystemExit(f"!! le générateur n'a pas produit le patch {expected}")
    if not args.check:
        return 0
    ids = {json.loads(p.read_text(encoding="utf-8"))["id"] for p in made} | set(DATA)
    bad = 0
    for p in made:
        mine = hashed(json.loads(p.read_text(encoding="utf-8")), ids)
        r = ref / p.name
        if args.syntakt and p.name.startswith("24-syntakt-") and not r.exists():
            print(f"  {p.name} : nouveau patch Syntakt, pas de référence MCTE")
            continue
        theirs = hashed(json.loads(r.read_text(encoding="utf-8")), ids) if r.exists() else None
        same = theirs is not None and all(mine.get(k) == theirs.get(k) for k in ("id", "writes", "symbols", "append"))
        print(f"  {p.name} : {'same' if same else 'DIFFERENT'}")
        bad += not same
    if bad:
        print(f"!! {bad} tweak(s) differ")
    elif args.syntakt:
        print("MCTE patches match their references; the Syntakt patch is new and has no MCTE reference")
    else:
        print("all tweaks rebuilt identically")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
