#!/usr/bin/env python3
"""Draw the 3 December 2026 front page of THE WORLD TODAY.

The output is a square 1024x1024 PNG that reads like a compact broadsheet:
a serif masthead with the date, a strap line naming the five regions, then
five numbered story blocks, each with a coloured region bar, a small-caps
kicker, a single-line headline and a summary of at most two lines. A footer
repeats the date so the page still identifies itself when cropped.

Geometry is deliberate: story rows begin at y=204, every row is 140 px tall
and rows are separated by an 8 px gap, which leaves the fifth summary well
clear of the footer rule at y=952.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PAGE_W = 1024
PAGE_H = 1024
MARGIN = 48
TEXT_LEFT = MARGIN + 76          # headline column starts after the badge
TEXT_W = PAGE_W - MARGIN - TEXT_LEFT

PAPER = (249, 245, 237)
INK = (24, 24, 24)
ACCENT_RED = (164, 28, 28)
BADGE_NAVY = (28, 54, 92)
FOOTER_GREY = (112, 105, 94)
HAIRLINE = (181, 172, 155)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

ROW_TOP = 204
ROW_H = 140
ROW_GAP = 8
FOOTER_RULE_Y = 952

DATE_LINE = "THURSDAY  \u00b7  3 DECEMBER 2026"
FOOTER_LINE = (
    "THE WORLD TODAY  \u00b7  THURSDAY, 3 DECEMBER 2026  \u00b7  "
    "FIVE STORIES FROM AROUND THE GLOBE"
)

# Each story carries its own bar colour so the five regions can be told
# apart at a glance in a thumbnail: diplomacy gold, war red, sea teal,
# congress navy, desert sand.
STORIES = [
    {
        "bar": (176, 124, 22),
        "kicker": "BEIJING  \u00b7  DIPLOMACY",
        "headline": "Kim and Xi seal closer China\u2013North Korea ties",
        "summary": (
            "On day two of Kim Jong Un's first state visit, the leaders "
            "agree to deepen cooperation over tea at Zhongnanhai; "
            "Kim then heads to Tianjin."
        ),
    },
    {
        "bar": (164, 28, 28),
        "kicker": "UKRAINE  \u00b7  WAR",
        "headline": "Russian strikes kill at least 24 across Ukraine",
        "summary": (
            "Drones hit Kyiv's historic centre near the National Opera, "
            "damaging Germany's embassy; more than 90 people are "
            "wounded nationwide."
        ),
    },
    {
        "bar": (18, 110, 116),
        "kicker": "WEST AFRICA  \u00b7  MIGRATION",
        "headline": "Over 100 feared dead off Mauritania's coast",
        "summary": (
            "A Senegalese boat bound for the Canary Islands reaches "
            "Nouadhibou with 176 survivors; officials fear more than "
            "200 may be missing."
        ),
    },
    {
        "bar": (28, 54, 92),
        "kicker": "WASHINGTON  \u00b7  CONGRESS",
        "headline": "Epstein files bill lands on Trump's desk",
        "summary": (
            "The Senate unanimously passes a second transparency act "
            "letting victims and states sue for withheld records; "
            "Trump has yet to say if he will sign."
        ),
    },
    {
        "bar": (150, 104, 44),
        "kicker": "SYRIA  \u00b7  UNITED STATES",
        "headline": "US clears Syria to receive military aid",
        "summary": (
            "Trump deems Damascus eligible for defence assistance in "
            "a further step to normalise ties after Assad's fall; "
            "no arms transfers are announced yet."
        ),
    },
]


def load_font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def headline_font(draw: ImageDraw.ImageDraw, text: str) -> ImageFont.FreeTypeFont:
    """Pick the largest bold size, 30 down to 22, that fits on one line."""
    for size in range(30, 21, -1):
        candidate = load_font(SANS_BOLD, size)
        if draw.textlength(text, font=candidate) <= TEXT_W:
            return candidate
    return load_font(SANS_BOLD, 22)


def wrap_two_lines(draw: ImageDraw.ImageDraw, text: str,
                   font: ImageFont.FreeTypeFont) -> list[str]:
    """Wrap a summary into at most two lines, ellipsising any overflow."""
    words = text.split()
    lines: list[str] = []
    current = ""
    consumed = 0
    for word in words:
        trial = word if not current else f"{current} {word}"
        if draw.textlength(trial, font=font) <= TEXT_W:
            current = trial
            consumed += 1
            continue
        lines.append(current)
        current = word
        consumed += 1
        if len(lines) == 2:
            break
    if current and len(lines) < 2:
        lines.append(current)
    if consumed < len(words) and lines:
        last = lines[-1]
        while last and draw.textlength(last + "\u2026", font=font) > TEXT_W:
            last = last.rsplit(" ", 1)[0]
        lines[-1] = last + "\u2026"
    return lines[:2]


def draw_masthead(draw: ImageDraw.ImageDraw) -> None:
    # Thin red rule across the very top of the page.
    draw.rectangle([0, 0, PAGE_W, 10], fill=ACCENT_RED)
    draw.text((PAGE_W // 2, 40), "THE WORLD TODAY",
              font=load_font(SERIF_BOLD, 64), fill=INK, anchor="ma")
    draw.text((PAGE_W // 2, 122), DATE_LINE,
              font=load_font(SANS_BOLD, 26), fill=ACCENT_RED, anchor="ma")
    strap = "BEIJING  \u00b7  KYIV  \u00b7  NOUADHIBOU  \u00b7  WASHINGTON  \u00b7  DAMASCUS"
    draw.text((PAGE_W // 2, 156), strap,
              font=load_font(SANS, 17), fill=FOOTER_GREY, anchor="ma")
    draw.line([(MARGIN, 186), (PAGE_W - MARGIN, 186)], fill=INK, width=3)
    draw.line([(MARGIN, 192), (PAGE_W - MARGIN, 192)], fill=INK, width=1)


def draw_story(draw: ImageDraw.ImageDraw, story: dict, index: int) -> None:
    top = ROW_TOP + index * (ROW_H + ROW_GAP)
    # Coloured region bar down the left edge of the row.
    draw.rectangle([MARGIN, top + 4, MARGIN + 8, top + ROW_H - 4],
                   fill=story["bar"])
    # Number badge.
    cx, cy, r = MARGIN + 40, top + 36, 27
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=BADGE_NAVY)
    draw.text((cx, cy - 1), str(index + 1),
              font=load_font(SERIF_BOLD, 29), fill=(255, 255, 255),
              anchor="mm")
    draw.text((TEXT_LEFT, top + 2), story["kicker"],
              font=load_font(SANS_BOLD, 19), fill=ACCENT_RED)
    draw.text((TEXT_LEFT, top + 30), story["headline"],
              font=headline_font(draw, story["headline"]), fill=INK)
    summary_font = load_font(SANS, 21)
    y = top + 74
    for line in wrap_two_lines(draw, story["summary"], summary_font):
        draw.text((TEXT_LEFT, y), line, font=summary_font, fill=INK)
        y += 28
    if index < len(STORIES) - 1:
        mid = top + ROW_H + ROW_GAP // 2
        draw.line([(MARGIN, mid), (PAGE_W - MARGIN, mid)],
                  fill=HAIRLINE, width=1)


def draw_footer(draw: ImageDraw.ImageDraw) -> None:
    draw.line([(MARGIN, FOOTER_RULE_Y), (PAGE_W - MARGIN, FOOTER_RULE_Y)],
              fill=INK, width=2)
    draw.text((PAGE_W // 2, FOOTER_RULE_Y + 12), FOOTER_LINE,
              font=load_font(SANS, 19), fill=FOOTER_GREY, anchor="ma")


def main() -> None:
    page = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    draw = ImageDraw.Draw(page)
    draw_masthead(draw)
    for index, story in enumerate(STORIES):
        draw_story(draw, story, index)
    draw_footer(draw)
    out = Path(__file__).resolve().parent.parent / "assets" / "entry.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    page.save(out, format="PNG", optimize=True)
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
