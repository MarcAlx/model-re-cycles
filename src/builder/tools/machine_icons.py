import pathlib
import struct

N = 34
VTABLE = 1074862024
DESC = 28
ICON_DIR = pathlib.Path(__file__).resolve().parent.parent / 'icons'


def icon_order(values):
    return tuple(dict.fromkeys(value for value in values if value is not None))


def icon_path(name):
    if not isinstance(name, str) or not name or pathlib.Path(name).name != name or pathlib.Path(name).suffix:
        raise SystemExit(f'!! icon must be a BMP basename without an extension: {name!r}')
    return ICON_DIR / f'{name}.bmp'


def _bmp_rows(name):
    path = icon_path(name)
    try:
        data = path.read_bytes()
    except OSError as e:
        raise SystemExit(f'!! cannot read icon {path}: {e}')
    if len(data) < 54 or data[:2] != b'BM':
        raise SystemExit(f'!! invalid BMP icon: {path}')
    offset = struct.unpack_from('<I', data, 10)[0]
    dib_size = struct.unpack_from('<I', data, 14)[0]
    if dib_size < 40 or len(data) < 14 + dib_size:
        raise SystemExit(f'!! unsupported BMP header: {path}')
    width, signed_height, planes, depth, compression = struct.unpack_from('<iiHHI', data, 18)
    if (width, abs(signed_height)) != (N, N) or planes != 1 or depth not in (1, 24, 32) or compression != 0:
        raise SystemExit(f'!! expected an uncompressed 34 x 34 BMP icon (1, 24, or 32 bpp): {path}')
    palette = data[14 + dib_size:offset] if depth == 1 else b''
    if depth == 1 and len(palette) < 8:
        raise SystemExit(f'!! missing BMP palette: {path}')
    colors = [palette[i:i + 3] for i in (0, 4)] if depth == 1 else None
    stride = ((width * depth + 31) // 32) * 4
    if offset + stride * N > len(data):
        raise SystemExit(f'!! truncated BMP pixels: {path}')
    rows = []
    for y in range(N):
        src_y = N - 1 - y if signed_height > 0 else y
        row = data[offset + src_y * stride:offset + (src_y + 1) * stride]
        chars = []
        for x in range(N):
            if depth == 1:
                index = (row[x // 8] >> (7 - x % 8)) & 1
                b, g, r = colors[index]
            else:
                pixel = x * (depth // 8)
                b, g, r = row[pixel:pixel + 3]
            chars.append('#' if (r + g + b) < 3 * 128 else '.')
        rows.append(''.join(chars))
    return rows


def icon_image(name):
    rows = _bmp_rows(name)
    words = (N + 31) // 32
    pixels = bytearray()
    for x in range(N):
        column = 0
        for y in range(N):
            if rows[y][x] == '#':
                column |= 1 << (32 * words - 1 - y)
        pixels.extend(column.to_bytes(4 * words, 'big'))
    return N, N, bytes(pixels)


def rows_bytes(art):
    if len(art) != N or any(len(row) != N for row in art):
        raise SystemExit('!! expected a 34 x 34 icon')
    out = bytearray()
    for row in (''.join(art[N - 1 - i][c] for i in range(N)) for c in range(N)):
        value = 0
        for i, char in enumerate(row):
            if char == '#':
                value |= 1 << (63 - i)
        out += value.to_bytes(8, 'big')
    return bytes(out)


def c_source(names):
    names = tuple(names)
    if not names:
        raise SystemExit('!! at least one BMP icon is required')

    def arr(data):
        return ', '.join(f'0x{x:02x}' for x in data)

    mask = rows_bytes(['#' * N] * N)
    lines = [
        '/* Generated from BMP icon files by tools/machine_icons.py. */',
        'typedef unsigned int u32;',
        'struct mi_bitmap { u32 vt, h, w, words; const unsigned char *bits, *mask; unsigned char flag, pad[3]; };',
        f'static const unsigned char mi_mask[{len(mask)}] __attribute__((aligned(4))) = {{ {arr(mask)} }};',
    ]
    for i, name in enumerate(names):
        pixels = rows_bytes(_bmp_rows(name))
        lines.append(f'static const unsigned char mi_bits_{i}[{len(pixels)}] __attribute__((aligned(4))) = {{ {arr(pixels)} }};')
    lines.append(f'struct mi_bitmap mi_icons[{len(names)}] = {{')
    for i in range(len(names)):
        lines.append(f'  {{ {VTABLE:#x}, {N}, {N}, {N + 31 >> 5}, mi_bits_{i}, mi_mask, 0, {{0, 0, 0}} }},')
    lines.append('};')
    return '\n'.join(lines) + '\n'


def index(name, order):
    return order.index(name)
