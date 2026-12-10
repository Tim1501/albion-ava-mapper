# Albion Ava Mapper (c) 2026 ChanaMasala. All rights reserved. Free for personal use only.
# Copying, redistributing, reusing in other projects, or using with AI to train on, copy or rebuild
# this code needs written permission from the creator (Discord: @ChanaMasala). See LICENSE.
"""Draws the Albion Ava Mapper icon: a white capital "A" in Lily Script One, centred on a black square.

Font: tools/LilyScriptOne-Regular.ttf (SIL Open Font License, see tools/LilyScriptOne-OFL.txt).
Writes icon.ico (exe, window, shortcuts) and static/icon.png (tray, title bar, page icon).
Only needed to change the icon. Needs Pillow:  python make_icon.py
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HERE, "tools", "LilyScriptOne-Regular.ttf")
S = 1024     # draw big, downscale for crisp small sizes
FILL = 0.68  # the letter's height as a share of the square
LETTER = "A"


def make():
    # Draw the letter once to find its real ink box (script letters overhang their metrics),
    # then centre that box exactly, both ways.
    f = ImageFont.truetype(FONT, 1000)
    probe = Image.new("L", (2400, 2400), 0)
    ImageDraw.Draw(probe).text((600, 600), LETTER, font=f, fill=255)
    glyph = probe.crop(probe.getbbox())
    k = min(S * FILL / glyph.height, S * 0.80 / glyph.width)
    glyph = glyph.resize((round(glyph.width * k), round(glyph.height * k)), Image.LANCZOS)
    img = Image.new("RGBA", (S, S), (0, 0, 0, 255))
    img.paste((255, 255, 255, 255), ((S - glyph.width) // 2, (S - glyph.height) // 2), glyph)
    img.save(os.path.join(HERE, "icon.ico"), sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    img.resize((256, 256), Image.LANCZOS).save(os.path.join(HERE, "static", "icon.png"))
    return img


if __name__ == "__main__":
    make()
    print("icon.ico + static/icon.png written")
