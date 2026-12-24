#!/usr/bin/env python3
"""Generate the latching mute patch from the official Model:Cycles OS."""

import argparse
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / 'emu'))
import build
import os_file as T

BASE = 0x40000400
DEVICE_SHA256 = 'cc99d4f0175d34d1e91d046e6ec85a5e8ab58ab9edbb3c24406acd48cb99ee98'
OUT = HERE.parent / 'tweaks' / 'model-cycles_OS1.13' / '01-latching-mute.json'
PATCHES = (
    (143265, '04d6c0c946716aac894fc1653383543a91faab601302cf011607c82f06304651', 1, bytes.fromhex('f9')),
    (143267, 'f6a95b72ed0cfb7ed8f0f06d44b2c35be6cc300cc3273dc656ef4e646474c440', 3, bytes.fromhex('1486c6')),
    (143642, '4acd7c9697a37a9cff865c775a2c084a98eb2638bb2f864c9a776fa1d93f8ef1', 8, bytes.fromhex('4ef9401483284e71')),
    (1050693, '698e3921142914c6e80bd621cd14414ac19e8a801de7ffb62d834e6c8157b706', 3, bytes.fromhex('148744')),
    (1343272, None, 104, bytes.fromhex('4eb9400cf9a82f004eb94006bb18588f4a00664e487800014eb94007faf4588f4a806630487800024eb94007faf4588f4a80662e487800034eb94007faf4588f4a80661e487800044eb94007faf4588f4a80660e2f024eb9400740ca4ef9400235224ef94002357e')),
    (1344098, None, 348, bytes.fromhex('2f0a2f02242f0010246f000c2f024eb94007240c588f7201b280662e2f024eb940072470588f4a0067324eb9401486fc4a8066284e714e714e7120522f0a206800284e90588f420060142f4200102f4a000c241f245f4ef940075f3c7001241f245f4e754879404a8cb848780002487800184eb9400cfaf42f004eb940005f864fef0010201200800100000024804eb9400cfaf44ef9400233a61039401487ed671c1039401487ec6624203940a78e2890b9401487e00c80000004006410487800024eb94007faf4588f4a80670a700113c0401487ed4e754239401487ed70004e752f02242f000c2f024eb94007240c588f7201b0816700003a1039401487ed670000522f024eb9400724a0588f4a0067000042487800014eb94007faf4588f4a8067000030700113c0401487ec600000242f024eb9400724a0588f4a00670000144239401487ec203940a78e2823c0401487e0241f4ef940148662')),
    (1344480, None, 4, bytes.fromhex('00000000')),
    (1344492, None, 2, bytes.fromhex('0000')),
)


def build_tweak(stock):
    writes = []
    for off, old_sha256, old_len, new in PATCHES:
        old = stock[off:off + old_len]
        if len(old) != old_len:
            raise SystemExit(f'!! patch range is outside the MAIN OS at {off:#x}')
        if old_sha256 and build.sha(old) != old_sha256:
            raise SystemExit(f'!! unexpected original bytes at {BASE + off:#x}')
        if old_sha256 is None and old != b'\xff' * old_len:
            raise SystemExit(f'!! code cave is not empty at {BASE + off:#x}')
        writes.append({'off': off, 'old': old.hex(), 'new': new.hex()})
    return {
        'id': 'latching-mute',
        'order': 1,
        'name': 'Latching track mute',
        'description': [
            'Hold TRK and tap FUNC: mute mode latches and the FUNC key lights up.',
            'A short tap on FUNC alone leaves the mode.',
            'Other FUNC combinations keep their usual behavior while mute mode is latched.',
            'TRK, RETRIG and PATTERN bank select keep working while the mode is latched.',
        ],
        'device': 'Model:Cycles',
        'os': '1.13',
        'section': 3,
        'writes': writes,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cycles', required=True, help='official model-cycles_OS1.13.syx')
    parser.add_argument('--out', type=pathlib.Path, default=OUT, help='generated JSON path')
    parser.add_argument('--check', action='store_true', help='compare with the existing generated JSON')
    args = parser.parse_args()
    stock = T.main_os_from_syx(args.cycles)
    if build.sha(stock) != DEVICE_SHA256:
        raise SystemExit('!! not the official Model:Cycles OS 1.13 MAIN OS')
    tweak = build_tweak(stock)
    build.apply_writes(stock, [tweak])
    text = json.dumps(tweak, indent=1, ensure_ascii=False) + '\n'
    if args.check:
        ok = args.out.is_file() and args.out.read_text(encoding='utf-8') == text
        print(f"  {args.out.name} {'is current' if ok else 'DIFFERS from generated output'}")
        raise SystemExit(0 if ok else 1)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(text, encoding='utf-8')
    print(f"  wrote {args.out} ({len(tweak['writes'])} writes)")


if __name__ == '__main__':
    main()
