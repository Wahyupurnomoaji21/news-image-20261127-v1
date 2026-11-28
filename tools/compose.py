#!/usr/bin/env python3
"""Compose the news-image-20261127 front page from four photorealistic scenes.

Build-time tool only (not run by the entry). Reads the four generated scene
PNGs, lays out a broadsheet front page with programmatically rendered sharp
text, and writes assets/entry.png (JPEG bytes, name kept as entry.png per
the competition rules: the format is told apart by its first bytes).

All facts come from the coordinator's verified list for Friday 27 Nov 2026.
No text is taken from the AI image generator: every label is drawn here.
"""

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
ASSETS = os.path.join(REPO, "assets")

W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (17, 17, 17)
RED = (185, 28, 28)
GREY = (90, 86, 78)
WHITE = (255, 255, 255)
BLACK = (10, 10, 10)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def cover(im, w, h, y_bias=0):
    """Centre-crop + resize an image to fill w x h exactly."""
    iw, ih = im.size
    scale = max(w / iw, h / ih)
    nw, nh = int(iw * scale + 0.5), int(ih * scale + 0.5)
    im = im.resize((nw, nh), Image.LANCZOS)
    x = (nw - w) // 2
    y = min(max((nh - h) // 2 + y_bias, 0), nh - h)
    return im.crop((x, y, x + w, y + h))


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def centered(draw, y, s, f, fill, x0=0, x1=W):
    w = text_w(draw, s, f)
    draw.text(((x0 + x1 - w) / 2, y), s, font=f, fill=fill)


def main():
    page = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(page)

    # ---- Masthead -------------------------------------------------------
    d.rectangle([0, 0, W, 7], fill=RED)
    centered(d, 16, "THE WORLD TODAY", SERIF_B(62), INK)
    d.line([16, 100, W - 16, 100], fill=INK, width=2)
    centered(d, 108, "Friday 27 November 2026", SANS_B(27), RED)
    d.text((16, 112), "FRIDAY EDITION", font=SANS_B(15), fill=GREY)
    right = "30 STORIES  •  7 REGIONS"
    d.text((W - 16 - text_w(d, right, SANS_B(15)), 112), right,
           font=SANS_B(15), fill=GREY)
    d.line([16, 146, W - 16, 146], fill=INK, width=3)

    # ---- Hero: Strait of Hormuz ----------------------------------------
    hero = Image.open(os.path.join(
        ASSETS, "media-generation-hero-hormuz-0-49508276-773e-457c-a073-2768df3f6d99.png"))
    page.paste(cover(hero, W - 32, 244, y_bias=60), (16, 156))
    d.rectangle([16, 400, W - 16, 452], fill=BLACK)
    d.text((28, 406),
           "STRAIT OF HORMUZ — Iran keeps the strait shut; 17 tankers hit this month",
           font=SANS_B(19), fill=WHITE)
    d.text((28, 428),
           "US disables a second ship trying to break the Iran port blockade",
           font=SANS_B(19), fill=WHITE)

    # ---- Three photo stories -------------------------------------------
    cells = [
        ("media-generation-ukraine-drones-0-286d332f-b387-4b4d-8757-866a2b1d2000.png",
         "UKRAINE",
         "Russia fires 155 drones overnight;",
         "110 shot down; 1 killed in Zaporizhzhia"),
        ("media-generation-gaza-rubble-0-3d26bdb4-5dbd-4bad-baaa-00efcca10f27.png",
         "GAZA",
         "Israeli strikes kill 10 on Thursday,",
         "4 more killed on Friday"),
        ("media-generation-cairo-tanker-0-b0fee2d5-c62a-4462-8dd4-30b24298014d.png",
         "CAIRO",
         "Fuel tanker fire on Giza Ring Road:",
         "31 killed, 21 injured"),
    ]
    cell_w, gap, x0, y0 = 328, 8, 16, 466
    for i, (fname, kicker, line1, line2) in enumerate(cells):
        x = x0 + i * (cell_w + gap)
        im = Image.open(os.path.join(ASSETS, fname))
        page.paste(cover(im, cell_w, 176), (x, y0))
        d.rectangle([x, y0 + 176, x + cell_w, y0 + 178], fill=RED)
        d.text((x, y0 + 184), kicker, font=SANS_B(17), fill=RED)
        d.text((x, y0 + 206), line1, font=SANS_B(14), fill=INK)
        d.text((x, y0 + 226), line2, font=SANS_B(14), fill=INK)

    # ---- The day in brief ----------------------------------------------
    by = 716
    d.line([16, by, W - 16, by], fill=INK, width=2)
    d.text((16, by + 8), "THE DAY IN BRIEF", font=SANS_B(19), fill=INK)
    d.line([16, by + 38, W - 16, by + 38], fill=INK, width=1)

    left_items = [
        ("EUROPE", "EU budget talks fail after 12+ hours in Brussels"),
        ("UKRAINE", "Kyiv offers a Black Sea ceasefire"),
        ("EBOLA", "Congo passes 12,000 cases; 5,904 dead"),
        ("ARAMCO", "Houthi strike on Jazan refinery kills 1"),
        ("KARACHI", "Building collapse kills 7; 14 missing"),
        ("NEW ZEALAND", "Parliament tied 65–65; Opportunity holds balance"),
        ("NATO", "Trump softens joint statement, shares it with Rutte"),
        ("MECCA PACT", "Erdogan approves Turkey–Pakistan–Saudi pact"),
        ("KENYA", "Cult leader Mackenzie convicted over 123 deaths"),
        ("SOUTH SUDAN", "Kiir lifts emergency in 4 states before Feb vote"),
    ]
    right_items = [
        ("TAIWAN", "Local elections test parties before 2028 race"),
        ("CYBER", "US Air Force probes breach of Cloud One platform"),
        ("HUNGER", "UN warns 16 hunger hotspots are worsening"),
        ("SPAIN", "Conservatives lead polls before Sunday general election"),
        ("USA", "Thanksgiving storm cuts power to hundreds of thousands"),
        ("INDIA", "India nears a trade deal with the United States"),
        ("VENEZUELA", "Plans to repeal law banning the opposition"),
        ("UKRAINE", "9 children return from occupied areas"),
        ("MEXICO", "Mexico protests US hotline on cartels"),
        ("ESTONIA", "Air-threat warning; NATO jets scrambled"),
    ]

    def column(items, x, top, width):
        y = top
        for kicker, body in items:
            kx = text_w(d, kicker + " — ", SANS_B(14))
            d.text((x, y), kicker + " — ", font=SANS_B(14), fill=RED)
            d.text((x + kx, y), body, font=SANS(14), fill=INK)
            y += 21
        return y

    column(left_items, 16, by + 46, 490)
    column(right_items, 524, by + 46, 484)

    # ---- Markets strip ---------------------------------------------------
    my = 978
    d.rectangle([0, my, W, H], fill=BLACK)
    d.text((16, my + 12),
           "MARKETS — Brent $97.71 • Gold $3,565 • Shanghai +3.74% • "
           "Wall Street's best week in a year • Black Friday",
           font=SANS_B(15), fill=(255, 214, 90))

    out = os.path.join(ASSETS, "entry.png")
    page.save(out, "JPEG", quality=88, optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
