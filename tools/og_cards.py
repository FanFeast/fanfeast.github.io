#!/usr/bin/env python3
"""Build the 1200x630 link-preview cards in images/og/.

Run from the repo root after adding a post or project:  python3 tools/og_cards.py
Cards are read from front matter, so titles and excerpts stay in sync. Each page
points at its card with `header: og_image: og/<name>.png` (see _config.yml defaults).
"""
import re
import sys
from pathlib import Path

import yaml
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "images" / "og"
W, H = 1200, 630
PAD = 72
BG = (250, 250, 248)
INK = (31, 41, 55)
MUTED = (100, 110, 125)
ACCENT = (47, 127, 147)  # $primary-color in _sass/theme/_default_light.scss
FONT_DIR = Path("/usr/share/fonts/truetype/lato")


def font(weight, size):
    return ImageFont.truetype(str(FONT_DIR / f"Lato-{weight}.ttf"), size)


def front_matter(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    return yaml.safe_load(m.group(1)) if m else {}


def wrap(draw, text, fnt, width, max_lines):
    words, lines, line = text.split(), [], ""
    for w in words:
        trial = f"{line} {w}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            line = trial
        else:
            lines.append(line)
            line = w
    lines.append(line)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        while draw.textlength(lines[-1] + "…", font=fnt) > width:
            lines[-1] = lines[-1].rsplit(" ", 1)[0]
        lines[-1] += "…"
    return lines


def fit_title(draw, text, width, max_lines, sizes=(64, 58, 52, 46)):
    for s in sizes:
        f = font("Bold", s)
        lines = wrap(draw, text, f, width, 99)
        if len(lines) <= max_lines:
            return f, lines
    return f, wrap(draw, text, f, width, max_lines)


def avatar(size):
    img = ImageOps.fit(Image.open(ROOT / "images" / "avatar.jpg").convert("RGB"), (size, size))
    mask = Image.new("L", (size * 4, size * 4), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size * 4, size * 4), fill=255)
    img.putalpha(mask.resize((size, size), Image.LANCZOS))
    return img


def footer(card, draw):
    av = avatar(64)
    y = H - PAD - 64
    card.paste(av, (PAD, y), av)
    draw.text((PAD + 84, y + 4), "Mukul Ganwal", font=font("Bold", 28), fill=INK)
    draw.text((PAD + 84, y + 38), "fanfeast.github.io", font=font("Regular", 22), fill=MUTED)


def base():
    card = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(card)
    draw.rectangle((0, 0, 14, H), fill=ACCENT)
    return card, draw


def text_card(label, title, subtitle, image=None):
    card, draw = base()
    text_w = W - 2 * PAD
    if image is not None:
        pic = ImageOps.fit(Image.open(image).convert("RGB"), (480, 270))
        mask = Image.new("L", (480 * 4, 270 * 4), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, 480 * 4, 270 * 4), 48, fill=255)
        card.paste(pic, (W - PAD - 480, 120), mask.resize((480, 270), Image.LANCZOS))
        draw.rounded_rectangle((W - PAD - 481, 119, W - PAD, 390), 12, outline=(220, 222, 226), width=2)
        text_w = W - 3 * PAD - 480 + 24
        tf, lines = fit_title(draw, title, text_w, 4)
        y = PAD
    else:
        tf, lines = fit_title(draw, title, text_w, 3, sizes=(84, 76, 68, 60, 54))
        sub = len(wrap(draw, subtitle, font("Regular", 30), text_w, 2)) if subtitle else 0
        block = 56 + len(lines) * int(tf.size * 1.18) + (14 + 40 * sub if sub else 0)
        y = PAD + max(0, (H - 2 * PAD - 64 - 24 - block) // 2)
    draw.text((PAD, y), label.upper(), font=font("Bold", 24), fill=ACCENT)
    y += 56
    for ln in lines:
        draw.text((PAD, y), ln, font=tf, fill=INK)
        y += int(tf.size * 1.18)
    if subtitle:
        y += 14
        sf = font("Regular", 30)
        for ln in wrap(draw, subtitle, sf, text_w, 2):
            draw.text((PAD, y), ln, font=sf, fill=MUTED)
            y += 40
    footer(card, draw)
    return card


def site_card(cfg):
    card, draw = base()
    av = avatar(300)
    card.paste(av, (W - PAD - 300, (H - 300) // 2), av)
    y = 150
    draw.text((PAD, y), cfg["author"]["name"], font=font("Bold", 76), fill=INK)
    y += 108
    sf = font("Regular", 34)
    for ln in wrap(draw, "Applied Scientist working on robot learning, VLAs and 3D perception", sf, 640, 3):
        draw.text((PAD, y), ln, font=sf, fill=MUTED)
        y += 46
    draw.text((PAD, H - PAD - 30), "fanfeast.github.io", font=font("Bold", 28), fill=ACCENT)
    return card


def save(card, name):
    OUT.mkdir(parents=True, exist_ok=True)
    card = card.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE) \
        if name.startswith(("site", "vla", "blog", "research")) else card
    card.save(OUT / f"{name}.png", optimize=True)
    print(f"images/og/{name}.png")


def main():
    cfg = yaml.safe_load((ROOT / "_config.yml").read_text())
    save(site_card(cfg), "site")
    save(text_card("Blog", "VLA From Scratch",
                   "A ten-part series building a Vision-Language-Action model from a toy CNN to a SmolVLA-style policy"),
         "blog")
    save(text_card("Research", "Robot learning that holds up on real robots",
                   "VLA policies, learning from video, world models and policy evaluation"), "research")
    for p in sorted((ROOT / "_posts").glob("*.md")):
        fm = front_matter(p)
        if fm.get("series") != "vla-from-scratch":
            continue
        title = re.sub(r"^VLA From Scratch, Part \d+:\s*", "", fm["title"])
        save(text_card(f"VLA From Scratch · Part {fm['part']}", title, fm.get("excerpt")),
             f"vla-{int(fm['part']):02d}")
    for p in sorted((ROOT / "_projects").glob("*.md")):
        fm = front_matter(p)
        slug = fm["permalink"].rstrip("/").rsplit("/", 1)[-1]
        save(text_card(f"{fm['kind']} · {fm['dates']}", fm["title"], None,
                       image=ROOT / fm["poster"].lstrip("/")), slug)


if __name__ == "__main__":
    sys.exit(main())
