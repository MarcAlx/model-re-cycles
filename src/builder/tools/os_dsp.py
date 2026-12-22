import collections
import hashlib
import pathlib
import sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from mtlib import aplib, container, syx
OFFICIAL = {'1.42': 'ded3c59fdb909eb9e2c3307b30a486452c8fa6947b12c14e0ce35a187b7f37c1', '1.41': '8e2488f462c4a5656396a895f113bcd415e9900fa8709340dccf45d4cb9ed19e'}
DSP_SHA256 = 'daf6451cf9587c0b628e901b7bb6b25f4e2633d448c534c0c181dd35ec783bc2'
PRODUCT, V, C0 = (22, 53, 44)


def version(path):
    """Version of an official Syntakt OS .syx file, or None."""
    sha = hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()
    return next((v for v, h in OFFICIAL.items() if h == sha), None)


def load(path):
    """Official Syntakt_OS1.42.syx or 1.41 -> {section_id: unpacked bytes}."""
    raw = pathlib.Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() not in OFFICIAL.values():
        raise SystemExit(f"!! {path} is not an official Syntakt OS ({' or '.join(OFFICIAL)})")
    msgs = syx._split(raw)
    head, data = msgs[0], msgs[1:-1]
    if head[1:4] != syx.ELEKTRON or head[4] != PRODUCT:
        raise SystemExit("!! not a Syntakt SysEx file")
    streams = collections.defaultdict(list)
    for n, m in enumerate(data):
        if len(m) != syx.MSG_LEN or m[syx.CS_OFF] != syx.checksum(m, V, C0 - m[7]):
            raise SystemExit(f"!! packet {n}: invalid checksum")
        streams[m[7]].append(m)
    body = b"".join(syx.unpack7(m[syx.PAYLOAD_OFF:syx.PAYLOAD_END]) for k in sorted(streams) for m in streams[k])
    c = container.parse(body)
    out = {}
    for s in c["sections"]:
        st = c["blob"][s["off"]:s["off"] + s["size"]]
        try:
            out[s["id"]] = aplib.depack(st)[0]
        except Exception:
            out[s["id"]] = st
    return out


def dsp_image(path):
    """Verified Syntakt DSP firmware (section 7)."""
    img = load(path)[7]
    if hashlib.sha256(img).hexdigest() != DSP_SHA256:
        raise SystemExit("!! unexpected Syntakt section 7 SHA-256")
    return img
