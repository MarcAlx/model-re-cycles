"""Generate and validate the original six-channel USB patch."""
import argparse
import json
import pathlib

from machines.usb6.multiout_spec import PATCH_METADATA, WRITES

HERE = pathlib.Path(__file__).resolve().parent


def generate() -> dict:
    writes = []
    end = -1
    for offset, old_hex, new_hex in WRITES:
        old = bytes.fromhex(old_hex)
        new = bytes.fromhex(new_hex)
        if len(old) != len(new):
            raise SystemExit(f"!! 6ch-multiout: unequal write lengths at {offset:#x}")
        if offset < end:
            raise SystemExit(f"!! 6ch-multiout: overlapping or unsorted write at {offset:#x}")
        end = offset + len(old)
        writes.append({"off": offset, "old": old_hex, "new": new_hex})
    return {**PATCH_METADATA, "writes": writes}


def validate_cycles(path: pathlib.Path, tweak: dict) -> None:
    import os_file

    image = os_file.main_os_from_syx(str(path))
    for write in tweak["writes"]:
        old = bytes.fromhex(write["old"])
        if image[write["off"]:write["off"] + len(old)] != old:
            raise SystemExit(f"!! 6ch-multiout: stock bytes differ at {write['off']:#x}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cycles", type=pathlib.Path, help="optional official Model:Cycles OS 1.13 .syx validation")
    parser.add_argument("--out", required=True, type=pathlib.Path, help="generated patch JSON path")
    args = parser.parse_args()
    tweak = generate()
    if args.cycles:
        validate_cycles(args.cycles, tweak)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(tweak, indent=1) + "\n", encoding="utf-8")
    print(f"Wrote {tweak['id']} ({len(tweak['writes'])} writes) to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
