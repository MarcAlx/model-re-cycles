#!/usr/bin/env python3
"""Render frame previews for the current Model:Cycles boot animation."""

import ast
import json
import pathlib
import sys

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError as exc:
    raise SystemExit("Pillow is required. Install it with: python3 -m pip install Pillow") from exc


ROOT = pathlib.Path(__file__).resolve().parents[3]
GENERATOR = ROOT / "src/builder/tools/gen_boot_anim.py"
OUT = ROOT / "output/bootanim"
MANUAL_IMAGE = ROOT / "docs/manual/model-re-cycles/img/boot-screen.png"


def generator_values():
    """Read the animation's font and variant constants without importing its build dependencies."""
    tree = ast.parse(GENERATOR.read_text(encoding="utf-8"))
    config = json.loads((ROOT / "metadata.json").read_text(encoding="utf-8"))
    version = config.get("versionNumber") if isinstance(config, dict) else None
    name = config.get("name") if isinstance(config, dict) else None
    if not isinstance(version, str) or not version:
        raise SystemExit("metadata.json must define a non-empty string versionNumber")
    if not isinstance(name, str) or not name:
        raise SystemExit("metadata.json must define a non-empty string name")
    values = {"RELEASE_VERSION": version, "PROJECT_NAME": name}
    for node in tree.body:
        if not isinstance(node, ast.Assign) or len(node.targets) != 1:
            continue
        target = node.targets[0]
        if not isinstance(target, ast.Name) or target.id not in {"FONT", "VARIANTS", "NF", "TYPE"}:
            continue
        values[target.id] = eval(compile(ast.Expression(node.value), str(GENERATOR), "eval"), {"__builtins__": {}, "dict": dict}, values)
    variant = values["VARIANTS"]["te"]
    return values["FONT"], variant, values["NF"], values["TYPE"], name


def render():
    font, variant, nframes, type_frame, project_name = generator_values()
    width, height = 128, 64
    side, gap, top = variant["side"], variant["gap"], variant["ly"]
    left = (width - 2 * side - gap) // 2
    centers_x = (left + side // 2, left + side + gap + side // 2)
    centers_y = (top + side // 2, top + side + gap + side // 2)
    squares = ((centers_x[0], centers_y[0], 4), (centers_x[0], centers_y[1], 10),
               (centers_x[1], centers_y[1], 16), (centers_x[1], centers_y[0], 24))
    grow = variant["grow"]
    lines = variant["lines"]
    line_y = variant["ty"]
    hold = variant["hold"]
    ink, paper = (20, 22, 65), (181, 184, 222)

    def rounded_square(image, cx, cy, size, color=1):
        if size <= 0:
            return
        x0, y0 = cx - size // 2, cy - size // 2
        for x in range(size):
            edge = min(x, size - 1 - x)
            cut = max(0, 2 - edge) if size >= 12 else (1 if size >= 5 and edge == 0 else 0)
            for y in range(cut, size - cut):
                image.putpixel((x0 + x, y0 + y), color)

    text_chars = []
    unsupported = sorted({ch for line in lines for ch in line if ch not in font})
    if unsupported:
        raise SystemExit(f"Boot preview font is missing glyphs: {', '.join(unsupported)}")
    for line, y in zip(lines, line_y):
        glyphs = [font[ch] for ch in line]
        line_width = sum(max(map(len, glyph)) for glyph in glyphs) + len(line) - 1
        x = (width - line_width) // 2 if y != 12 else width - 2 - line_width
        for glyph in glyphs:
            text_chars.append((x, y, glyph))
            x += max(map(len, glyph)) + 1

    def frame(index):
        image = Image.new("1", (width, height), 0)
        for cx, cy, start in squares:
            age = index - start
            if age >= 0:
                rounded_square(image, cx, cy, side if age >= len(grow) else grow[age])
        age = index - 34
        if age >= 0:
            rounded_square(image, centers_x[1], centers_y[0], min(variant["hole"], 2 + 2 * age), 0)
            if age >= 4:
                rounded_square(image, centers_x[1], centers_y[0], variant["core"])
        visible = max(0, min(len(text_chars), index - type_frame + 1))
        for x, y, glyph in text_chars[:visible]:
            for glyph_y, row in enumerate(glyph):
                for glyph_x, pixel in enumerate(row):
                    if pixel == "#":
                        image.putpixel((x + glyph_x, y + glyph_y), 1)
        return image

    OUT.mkdir(parents=True, exist_ok=True)
    scale, columns = 2, 8
    cell_w, cell_h = width * scale, height * scale
    try:
        label_font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 11)
    except OSError:
        label_font = ImageFont.load_default()
    sheet = Image.new("RGB", (columns * (cell_w + 4), ((nframes + columns - 1) // columns) * (cell_h + 18)), (245, 245, 249))
    draw = ImageDraw.Draw(sheet)
    frames = []
    for index in range(nframes):
        mask = frame(index).resize((width * 4, height * 4), Image.Resampling.NEAREST)
        colored = Image.new("RGB", mask.size, paper)
        colored.paste(ink, mask=mask)
        frames.append(colored)
        x = (index % columns) * (cell_w + 4) + 2
        y = (index // columns) * (cell_h + 18) + 16
        tile_mask = frame(index).convert("L").resize((cell_w, cell_h), Image.Resampling.NEAREST)
        tile = Image.new("RGB", tile_mask.size, paper)
        tile.paste(ink, mask=tile_mask)
        sheet.paste(tile, (x, y))
        draw.text((x + 2, y - 14), f"{index:02d} - {index * 20} ms", font=label_font, fill=(45, 46, 68))
        draw.rectangle((x, y, x + cell_w - 1, y + cell_h - 1), outline=(160, 160, 175))

    frames[0].save(OUT / "boot-animation.gif", save_all=True, append_images=frames[1:],
                   duration=[20] * (nframes - 1) + [hold * 20], loop=0, disposal=2)
    sheet.save(OUT / "boot-animation-frames.png")
    frames[-1].save(OUT / "boot-screen-current.png")
    MANUAL_IMAGE.parent.mkdir(parents=True, exist_ok=True)
    frames[-1].save(MANUAL_IMAGE)
    print(f"{project_name}: boot animation previews written to {OUT.relative_to(ROOT)}")
    print(f"Updated manual image: {MANUAL_IMAGE.relative_to(ROOT)}")


if __name__ == "__main__":
    render()
