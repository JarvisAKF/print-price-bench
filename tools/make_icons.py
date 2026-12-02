"""Draws the app icons into docs/icons and build/. Run: python3 tools/make_icons.py"""
from PIL import Image, ImageDraw, ImageFont
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BG = (27, 34, 40)
HEAT = [(201, 162, 74), (168, 103, 58), (122, 62, 126), (60, 95, 176), (127, 160, 201)]
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'


def draw(size, maskable=False):
    s = size * 4  # supersample
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if maskable:
        d.rectangle([0, 0, s, s], fill=BG)
        inset = int(s * 0.12)
    else:
        d.rounded_rectangle([0, 0, s - 1, s - 1], radius=int(s * 0.22), fill=BG)
        inset = 0
    area = s - 2 * inset
    # a dollar sign over five print layers in the heat colors, centered as one group
    font = ImageFont.truetype(FONT, int(area * 0.34))
    bbox = d.textbbox((0, 0), '$', font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    bar_h = int(area * 0.06)
    gap = int(area * 0.022)
    space = int(area * 0.05)
    group = th + space + 5 * bar_h + 4 * gap
    top = inset + (area - group) // 2
    d.text((inset + (area - tw) // 2 - bbox[0], top - bbox[1]), '$', font=font, fill=(255, 255, 255))
    y = top + th + space
    for i, c in enumerate(reversed(HEAT)):
        half = int(area * (0.16 + 0.04 * i))
        cx = inset + area // 2
        d.rounded_rectangle([cx - half, y, cx + half, y + bar_h], radius=bar_h // 2, fill=c)
        y += bar_h + gap
    return im.resize((size, size), Image.LANCZOS)


def main():
    icons = os.path.join(ROOT, 'docs', 'icons')
    os.makedirs(icons, exist_ok=True)
    for n in (192, 512):
        draw(n).save(os.path.join(icons, 'icon-%d.png' % n))
    draw(512, maskable=True).save(os.path.join(icons, 'maskable-512.png'))
    apple = Image.new('RGB', (180, 180), BG)
    apple.paste(draw(180, maskable=True).convert('RGB'))
    apple.save(os.path.join(icons, 'apple-touch-icon.png'))
    draw(64).save(os.path.join(icons, 'favicon.png'))
    build = os.path.join(ROOT, 'build')
    os.makedirs(build, exist_ok=True)
    big = draw(512)
    big.save(os.path.join(build, 'icon.png'))
    big.save(os.path.join(build, 'icon.ico'), sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])


if __name__ == '__main__':
    main()
