"""Recompression aPLib (variante Elektron, tools/mtlib/aplib.py) d'une section AGRANDIE (notes/17).

mtlib.aplib.repack ré-émet le flux d'origine et passe en littéraux les octets modifiés ; il ne sait pas
ajouter d'octets après la fin. repack_grow fait la même chose pour la partie d'origine, puis compresse la
partie ajoutée avec un compresseur glouton simple (correspondances de 4 octets et plus, dans la partie
ajoutée seulement). Mêmes règles d'encodage que _Writer.match : décalage >= 1, longueur >= 2
(>= 3 au-delà de FAR_THRESHOLD), réutilisation du dernier décalage quand il est égal.
"""
from mtlib import aplib

MIN_MATCH = 4
MAX_MATCH = 0xFFFF
WINDOW = 1 << 20


def _tail(w, data, start, last_off):
    n = len(data)
    table = {}
    i = start
    while i < n:
        best_len = best_off = 0
        if i + MIN_MATCH <= n:
            key = data[i:i + MIN_MATCH]
            cand = table.get(key)
            if cand is not None and i - cand <= WINDOW:
                length = MIN_MATCH
                limit = min(n - i, MAX_MATCH)
                while length < limit and data[cand + length] == data[i + length]:
                    length += 1
                best_len, best_off = length, i - cand
            table[key] = i
        if best_len >= MIN_MATCH:
            w.match(best_off, best_len, last_off)
            last_off = best_off
            for k in range(i + 1, min(i + best_len, n - MIN_MATCH + 1)):
                table[data[k:k + MIN_MATCH]] = k
            i += best_len
        else:
            w.literal(data[i])
            i += 1
    return last_off


def repack_grow(data, ops, dirty, orig_len):
    """Comme aplib.repack pour data[:orig_len] (dirty couvre tout data), puis la partie ajoutée."""
    w = aplib._Writer()
    last_off = 1
    lo = dirty.find(b"\x01", 0, orig_len)
    hi = dirty.rfind(b"\x01", 0, orig_len)
    if lo < 0:
        lo = hi = -1
    for kind, pos, off, n in ops:
        if kind == aplib.LITERAL:
            w.literal(data[pos])
            continue
        end = pos + n
        src = pos - off
        touched = False
        if lo >= 0 and src <= hi and end > lo:
            touched = (dirty.find(b"\x01", pos, end) >= 0 or dirty.find(b"\x01", src, src + n) >= 0)
        if touched:
            for k in range(pos, end):
                w.literal(data[k])
        else:
            w.match(off, n, last_off)
            last_off = off
    _tail(w, data, orig_len, last_off)
    w.end()
    body = w.o
    stream_len = len(body) - aplib.SECT_HDR
    body[0:4] = stream_len.to_bytes(4, "big")
    body[4:8] = (sum(body[aplib.SECT_HDR:]) & 0xFFFFFFFF).to_bytes(4, "big")
    return bytes(body)


def pack(data):
    """Flux aPLib (même variante, même compresseur glouton que la partie ajoutée), SANS l'en-tête de 8 o : charge
    utile rangée compressée dans l'image (append.compress = "aplib", notes/50), décompressée au démarrage par
    tools/machines/syntakt_bridge/stub.S (APLIB). Même algorithme octet pour octet que aplibPack de
    docs/flasher/builder.js."""
    w = aplib._Writer()
    _tail(w, data, 0, 1)
    w.end()
    return bytes(w.o[aplib.SECT_HDR:])


def _match_bits(off, n, last_off):
    """Exact bit cost of encoding match (off, n) in Elektron's aPLib format."""
    if off == last_off:
        ob = 2
    else:
        hi = (off + aplib.OFFSET_BIAS) >> 8
        ob = 2 * (hi.bit_length() - 1) + 8
    base = n - 1 - (1 if off > aplib.FAR_THRESHOLD else 0)
    if base < 1:
        return 1 << 30
    lb = 2 if base <= 3 else 2 + 2 * ((base - 2).bit_length() - 1)
    return 1 + ob + lb


def pack_dense(data, depth=64):
    """Bit-cost-aware, lazy-matching Elektron aPLib compressor (verified by depack)."""
    w = aplib._Writer()
    chains2 = {}
    chains3 = {}
    i, last, n = 0, 1, len(data)

    def best_at(pos, prev_last):
        best_gain = best_len = best_off = 0
        min_reuse = 2 if prev_last <= aplib.FAR_THRESHOLD else 3
        if pos >= prev_last and pos + min_reuse <= n:
            sp = pos - prev_last
            if data[sp:sp + min_reuse] == data[pos:pos + min_reuse]:
                l = min_reuse
                lim = min(n - pos, MAX_MATCH)
                while l < lim and data[sp + l] == data[pos + l]:
                    l += 1
                gain = 9 * l - _match_bits(prev_last, l, prev_last)
                if gain > best_gain:
                    best_gain, best_len, best_off = gain, l, prev_last
        if pos + 2 <= n:
            c2 = chains2.get((data[pos] << 8) | data[pos + 1])
            if c2 is not None and 1 <= pos - c2 <= 256 and pos - c2 != prev_last:
                l = 2
                lim = min(n - pos, MAX_MATCH)
                while l < lim and data[c2 + l] == data[pos + l]:
                    l += 1
                off = pos - c2
                gain = 9 * l - _match_bits(off, l, prev_last)
                if gain > best_gain:
                    best_gain, best_len, best_off = gain, l, off
        if pos + 3 <= n:
            cands = chains3.get(data[pos:pos + 3])
            if cands:
                lim = min(n - pos, MAX_MATCH)
                for c in reversed(cands):
                    off = pos - c
                    if off < 1 or off > WINDOW:
                        break
                    l = 3
                    while l < lim and data[c + l] == data[pos + l]:
                        l += 1
                    gain = 9 * l - _match_bits(off, l, prev_last)
                    if gain > best_gain or (gain == best_gain and off == prev_last):
                        best_gain, best_len, best_off = gain, l, off
        return best_gain, best_len, best_off

    while i < n:
        g, bl, bo = best_at(i, last)
        if g > 0 and i + 1 < n:
            g2, _, _ = best_at(i + 1, last)
            if g2 > g + 9:
                g = 0
        if g > 0:
            w.match(bo, bl, last)
            last = bo
            count = bl
        else:
            w.literal(data[i])
            count = 1
        for pos in range(i, i + count):
            if pos + 2 <= n:
                chains2[(data[pos] << 8) | data[pos + 1]] = pos
            if pos + 3 <= n:
                k3 = data[pos:pos + 3]
                h = chains3.get(k3)
                if h is None:
                    chains3[k3] = [pos]
                else:
                    h.append(pos)
                    if len(h) > depth:
                        del h[0]
        i += count
    w.end()
    res = bytes(w.o[aplib.SECT_HDR:])
    restored, _ = aplib.depack(
        len(res).to_bytes(4, "big") + (sum(res) & 0xFFFFFFFF).to_bytes(4, "big") + res
    )
    if bytes(restored) != bytes(data):
        raise RuntimeError("pack_dense roundtrip verification failed")
    return res
