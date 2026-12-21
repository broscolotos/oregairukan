#!/usr/bin/env python3
"""Draw the choice-card textures used by game/kan_cards.rpy.

    python3 extras/scripts/kan_cards.py

Writes game/gui/cards/{back,idle,hover}.png, each 310x454 (a 286x430 card plus a 12 px margin
for the outline's drop shadow). They are redrawn from scratch to match the original's cards,
not ripped: the original art is not in the fixtures. Needs Pillow and the Noto Sans CJK font
in game/gui/font/NotoSansCJKjp.
"""
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'game/gui/cards'
FONT = ROOT / 'game/gui/font/NotoSansCJKjp/Bold.otf'

W, H, PAD, RADIUS = 286, 430, 12, 34
S = 4  # supersampling
SIZE = (W + 2 * PAD, H + 2 * PAD)


def px(v):
    return int(v * S)


def body_mask(inset=0):
    m = Image.new('L', (SIZE[0] * S, SIZE[1] * S), 0)
    ImageDraw.Draw(m).rounded_rectangle(
        [px(PAD + inset), px(PAD + inset), px(PAD + W - inset) - 1, px(PAD + H - inset) - 1],
        radius=px(RADIUS - inset), fill=255)
    return m


def gradient(top, bottom):
    g = Image.new('RGB', (1, SIZE[1] * S))
    for y in range(SIZE[1] * S):
        t = min(max((y - px(PAD)) / px(H), 0), 1)
        g.putpixel((0, y), tuple(round(a + (b - a) * t) for a, b in zip(top, bottom)))
    return g.resize((SIZE[0] * S, SIZE[1] * S))


def frame(fill, edge_fill=None):
    """A card: shadow, black outline, optional lighter inner edge, then the body fill."""
    canvas = Image.new('RGBA', (SIZE[0] * S, SIZE[1] * S), (0, 0, 0, 0))
    shadow = Image.new('L', canvas.size, 0)
    shadow.paste(body_mask(), (px(4), px(5)), body_mask())
    shadow = shadow.filter(ImageFilter.GaussianBlur(px(2.5))).point(lambda v: int(v * 0.55))
    canvas.paste(Image.new('RGBA', canvas.size, (0, 0, 0, 255)), mask=shadow)
    canvas.paste(Image.new('RGBA', canvas.size, (0, 0, 0, 255)), mask=body_mask())
    if edge_fill is not None:
        canvas.paste(edge_fill.convert('RGBA'), mask=body_mask(4.5))
        canvas.paste(fill.convert('RGBA'), mask=body_mask(13))
    else:
        canvas.paste(fill.convert('RGBA'), mask=body_mask(4.5))
    return canvas


def halftone(box, light, dark):
    """Dot screen that gets coarser toward the top left, like the original's card back."""
    w, h = box
    img = Image.new('RGB', (w * S, h * S), dark)
    d = ImageDraw.Draw(img)
    step = 7
    for gy in range(-1, h // step + 2):
        for gx in range(-1, w // step + 2):
            cx = gx * step + (step / 2 if gy % 2 else 0)
            cy = gy * step * 0.87
            t = 1 - min(1, (cx / w * 0.55 + cy / h * 0.75))
            r = step * (0.12 + 0.34 * t)
            d.ellipse([px(cx - r), px(cy - r), px(cx + r), px(cy + r)], fill=light)
    return img


def card_back():
    sky_top, sky_bottom = (84, 170, 236), (36, 116, 204)
    base = gradient(sky_top, sky_bottom)
    dots = halftone(SIZE, (214, 238, 252), (62, 144, 224))
    inner = Image.blend(base, dots, 0.9)
    edge = gradient((210, 236, 252), (120, 190, 240))
    card = frame(inner, edge)
    d = ImageDraw.Draw(card)
    small = ImageFont.truetype(str(FONT), px(15))
    cx = SIZE[0] / 2
    # white disc behind the title, as on the original
    d.ellipse([px(cx - 126), px(PAD + 112), px(cx + 126), px(PAD + 262)], fill=(255, 255, 255, 235))
    d.ellipse([px(cx - 44), px(PAD + 96), px(cx + 44), px(PAD + 150)], fill=(150, 154, 168, 255))
    d.text((px(cx), px(PAD + 123)), 'ゲームでも', font=small, fill=(255, 255, 255), anchor='mm')
    lines = [('やはり俺の', (54, 132, 214)), ('青春ラブコメは', (54, 132, 214)), ('まちがっている。', (232, 78, 130))]
    for i, (text, color) in enumerate(lines):
        d.text((px(cx), px(PAD + 165 + i * 34)), text, font=ImageFont.truetype(str(FONT), px(23)),
               fill=color, anchor='mm')
    return card.resize(SIZE, Image.LANCZOS)


def card_face(top, bottom, alpha):
    card = frame(gradient(top, bottom))
    if alpha < 255:
        a = card.getchannel('A')
        body = body_mask(4.5)
        # only the fill is translucent: keep the outline and shadow opaque
        fill_alpha = ImageChops.multiply(body, Image.new('L', body.size, alpha))
        keep = ImageChops.subtract(a, body)
        card.putalpha(ImageChops.add(keep, fill_alpha))
    return card.resize(SIZE, Image.LANCZOS)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    card_back().save(OUT / 'back.png')
    card_face((142, 147, 156), (126, 133, 146), 232).save(OUT / 'idle.png')
    card_face((255, 255, 255), (200, 226, 248), 255).save(OUT / 'hover.png')
    for name in ('back', 'idle', 'hover'):
        print(OUT.relative_to(ROOT) / f'{name}.png')


if __name__ == '__main__':
    main()
