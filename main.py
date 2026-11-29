#!/usr/bin/env python3
"""THE WORLD TODAY - Sunday 29 November 2026.

A newspaper front page summing up six verified world-news stories of
29 November 2026, drawn entirely in pure Python 3.13 stdlib (no PIL,
no network, no files read). Writes entry.png (1024x1024) to
$MAKEFUN_OUTPUT_DIR (default "out/").

Stories (all verified against wire reports before use):
  1. Spain votes in a snap general election (polls 09:00-20:00 CET).
  2. OPEC+ ministers meet, expected to hold Q1 2027 output steady.
  3. Davis Cup final: Spain vs holders Italy in Bologna.
  4. World Chess Championship, Game 5: Gukesh vs Sindarov, 2-2.
  5. Netanyahu offers Eisenkot first turn as PM; unity talks today.
  6. Qatar Grand Prix: Russell on pole ahead of Antonelli.
"""

import os
import struct
import zlib

W, H = 1024, 1024

# Palette.
PAPER = (246, 241, 229)   # warm newsprint
PANEL = (251, 248, 239)   # slightly lighter panel fill
INK = (25, 25, 25)        # near-black ink
RED = (168, 30, 30)       # masthead red
GREY = (120, 112, 96)     # muted rule grey

# ---------------------------------------------------------------------------
# 5x7 bitmap font. Each glyph is 7 rows of 5 cells; '#' is ink, '.' is blank.
# Only the characters the page uses are defined (A-Z, 0-9, space and a
# small set of punctuation). All page text is plain ASCII.
# ---------------------------------------------------------------------------
FONT = {
    "A": (".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "B": ("####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."),
    "C": (".####", "#....", "#....", "#....", "#....", "#....", ".####"),
    "D": ("####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."),
    "E": ("#####", "#....", "#....", "####.", "#....", "#....", "#####"),
    "F": ("#####", "#....", "#....", "####.", "#....", "#....", "#...."),
    "G": (".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."),
    "H": ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "I": ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"),
    "J": ("..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."),
    "K": ("#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"),
    "L": ("#....", "#....", "#....", "#....", "#....", "#....", "#####"),
    "M": ("#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"),
    "N": ("#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"),
    "O": (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "P": ("####.", "#...#", "#...#", "####.", "#....", "#....", "#...."),
    "Q": (".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"),
    "R": ("####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"),
    "S": (".####", "#....", "#....", ".###.", "....#", "....#", "####."),
    "T": ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."),
    "U": ("#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "V": ("#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    "W": ("#...#", "#...#", "#...#", "#.#.#", "#.#.#", "##.##", "#...#"),
    "X": ("#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"),
    "Y": ("#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."),
    "Z": ("#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"),
    "0": (".###.", "#..##", "#.#.#", "#.#.#", "##..#", "#...#", ".###."),
    "1": ("..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."),
    "2": (".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"),
    "3": ("####.", "....#", "....#", ".###.", "....#", "....#", "####."),
    "4": ("...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."),
    "5": ("#####", "#....", "####.", "....#", "....#", "#...#", ".###."),
    "6": (".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."),
    "7": ("#####", "....#", "...#.", "..#..", "..#..", "..#..", "..#.."),
    "8": (".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."),
    "9": (".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."),
    " ": (".....", ".....", ".....", ".....", ".....", ".....", "....."),
    ".": (".....", ".....", ".....", ".....", ".....", ".##..", ".##.."),
    ",": (".....", ".....", ".....", ".....", ".##..", ".##..", ".#..."),
    ":": (".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."),
    ";": (".....", ".##..", ".##..", ".....", ".##..", ".##..", ".#..."),
    "!": ("..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."),
    "?": (".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#.."),
    "'": ("..#..", "..#..", ".#...", ".....", ".....", ".....", "....."),
    "-": (".....", ".....", ".....", ".###.", ".....", ".....", "....."),
    "(": ("...#.", "..#..", ".#...", ".#...", ".#...", "..#..", "...#."),
    ")": (".#...", "..#..", "...#.", "...#.", "...#.", "..#..", ".#..."),
    "&": (".##..", "#..#.", "#.#..", ".#...", "#.#.#", "#..#.", ".##.#"),
    "/": ("....#", "....#", "...#.", "..#..", ".#...", "#....", "#...."),
    "%": ("##..#", "##.#.", "...#.", "..#..", ".#...", "#.##.", "#..##"),
    "+": (".....", "..#..", "..#..", ".###.", "..#..", "..#..", "....."),
    "$": ("..#..", ".####", "#.#.#", ".###.", "..#.#", "####.", "..#.."),
}

# One glyph cell is 6 units wide (5 ink columns + 1 gap) and 7 units tall.
def text_width(text, scale):
    return len(text) * 6 * scale - scale


def draw_text(px, x, y, text, scale, color):
    """Draw ASCII text with its top-left corner at (x, y).

    The bitmap font holds capitals only, so text is uppercased first:
    the whole page is set in capitals, newspaper style.
    """
    text = text.upper()
    for ci, ch in enumerate(text):
        glyph = FONT.get(ch)
        if glyph is None:
            continue
        cx = x + ci * 6 * scale
        for row in range(7):
            bits = glyph[row]
            for col in range(5):
                if bits[col] == "#":
                    fill_rect(px, cx + col * scale, y + row * scale,
                              scale, scale, color)


def draw_text_centred(px, cx, y, text, scale, color):
    draw_text(px, cx - text_width(text, scale) // 2, y, text, scale, color)


# ---------------------------------------------------------------------------
# Canvas primitives. The canvas is a flat RGB bytearray, row-major.
# ---------------------------------------------------------------------------
def new_canvas():
    px = bytearray(W * H * 3)
    for i in range(0, len(px), 3):
        px[i] = PAPER[0]
        px[i + 1] = PAPER[1]
        px[i + 2] = PAPER[2]
    return px


def set_pixel(px, x, y, color):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i] = color[0]
        px[i + 1] = color[1]
        px[i + 2] = color[2]


def fill_rect(px, x, y, w, h, color):
    x0 = max(0, x)
    y0 = max(0, y)
    x1 = min(W, x + w)
    y1 = min(H, y + h)
    for yy in range(y0, y1):
        base = (yy * W + x0) * 3
        for xx in range(x0, x1):
            i = base + (xx - x0) * 3
            px[i] = color[0]
            px[i + 1] = color[1]
            px[i + 2] = color[2]


def draw_rect(px, x, y, w, h, color, thick=1):
    fill_rect(px, x, y, w, thick, color)
    fill_rect(px, x, y + h - thick, w, thick, color)
    fill_rect(px, x, y, thick, h, color)
    fill_rect(px, x + w - thick, y, thick, h, color)


def draw_hline(px, x, y, w, color, thick=1):
    fill_rect(px, x, y, w, thick, color)


def draw_line(px, x0, y0, x1, y1, color, thick=1):
    """Bresenham line, with a square brush of side `thick`."""
    dx = abs(x1 - x0)
    dy = -abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx + dy
    x, y = x0, y0
    while True:
        fill_rect(px, x - thick // 2, y - thick // 2, thick, thick, color)
        if x == x1 and y == y1:
            break
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x += sx
        if e2 <= dx:
            err += dx
            y += sy


def draw_circle(px, cx, cy, r, color, filled=True):
    if filled:
        for yy in range(cy - r, cy + r + 1):
            dx = int((r * r - (yy - cy) * (yy - cy)) ** 0.5) if abs(yy - cy) <= r else 0
            fill_rect(px, cx - dx, yy, 2 * dx + 1, 1, color)
    else:
        for deg in range(0, 360):
            import math
            a = math.radians(deg)
            set_pixel(px, cx + int(r * math.cos(a)), cy + int(r * math.sin(a)), color)


def draw_circle_outline(px, cx, cy, r, color, thick=2):
    import math
    for deg in range(0, 360):
        a = math.radians(deg)
        fill_rect(px, cx + int(r * math.cos(a)) - thick // 2,
                  cy + int(r * math.sin(a)) - thick // 2, thick, thick, color)


# ---------------------------------------------------------------------------
# PNG encoder (pure stdlib): 8-bit RGB, filter 0, zlib-compressed IDAT.
# Deterministic: same input bytes give the same output bytes every run.
# ---------------------------------------------------------------------------
def _chunk(tag, data):
    out = struct.pack(">I", len(data)) + tag + data
    out += struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
    return out


def encode_png(px):
    raw = bytearray()
    for y in range(H):
        raw.append(0)  # filter type 0 (none)
        raw += px[y * W * 3:(y + 1) * W * 3]
    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    png = b"\x89PNG\r\n\x1a\n"
    png += _chunk(b"IHDR", ihdr)
    png += _chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += _chunk(b"IEND", b"")
    return png


# ---------------------------------------------------------------------------
# The six stories. Each body is pre-wrapped to at most 37 characters a
# line at scale 2 (panel inner width 444 px / 12 px per char).
# ---------------------------------------------------------------------------
STORIES = [
    {
        "kicker": "SPAIN - POLITICS",
        "headline": "SPAIN VOTES TODAY",
        "body": [
            "Snap election: 38.6m voters choose",
            "all 350 Congress seats. Polls run",
            "09:00-20:00 CET. PP leads; Vox may",
            "be kingmaker in a coalition.",
        ],
        "motif": "ballot",
    },
    {
        "kicker": "ENERGY - OPEC+",
        "headline": "OPEC+ MEETS TODAY",
        "body": [
            "Ministers meet at 13:00 GMT, set to",
            "hold Q1 2027 output targets steady.",
            "Brent crude $95.44, up 3.8% on the",
            "week. A capacity fight is deferred.",
        ],
        "motif": "barrel",
    },
    {
        "kicker": "TENNIS - DAVIS CUP",
        "headline": "DAVIS CUP FINAL TODAY",
        "body": [
            "Spain face holders Italy in Bologna",
            "at 15:00 CET. Alcaraz won 6-2, 6-1",
            "on Saturday; Italy chase a fourth",
            "straight title.",
        ],
        "motif": "tennis",
    },
    {
        "kicker": "CHESS - GENEVA",
        "headline": "CHESS: GAME 5 TODAY",
        "body": [
            "Title match level at 2-2 after four",
            "draws. Sindarov has White against",
            "champion Gukesh from 14:00 GMT in",
            "Geneva.",
        ],
        "motif": "chess",
    },
    {
        "kicker": "ISRAEL - POLITICS",
        "headline": "UNITY TALKS TODAY",
        "body": [
            "Netanyahu offers rival Eisenkot the",
            "first turn as PM in a rotation deal.",
            "The two leaders hold coalition talks",
            "on Sunday.",
        ],
        "motif": "flags",
    },
    {
        "kicker": "FORMULA 1 - QATAR",
        "headline": "QATAR GP TODAY",
        "body": [
            "Penultimate race at Lusail, 16:00",
            "GMT. Russell on pole, 0.128s ahead",
            "of champion Antonelli; Norris third.",
        ],
        "motif": "flag",
    },
]

# ---------------------------------------------------------------------------
# Page layout (1024 x 1024).
#   masthead  y 28..86   "THE WORLD TODAY" (scale 8)
#   date      y 96..124  "SUNDAY, 29 NOVEMBER 2026" (scale 4, red)
#   subline   y 132..146 "SIX STORIES FROM AROUND THE GLOBE" (scale 2)
#   panels    y 162..960, 2 columns x 3 rows, each 472 x 258
#   footer    y 972..986 "29 NOVEMBER 2026 - SIX VERIFIED STORIES" (scale 2)
# ---------------------------------------------------------------------------
MARGIN = 24
PANEL_W = 472
PANEL_H = 258
PANEL_GAP_X = 16
PANEL_GAP_Y = 12
PANELS_Y0 = 162


def draw_masthead(px):
    draw_text_centred(px, W // 2, 28, "THE WORLD TODAY", 8, INK)
    draw_hline(px, MARGIN, 92, W - 2 * MARGIN, INK, 3)
    draw_text_centred(px, W // 2, 100, "SUNDAY, 29 NOVEMBER 2026", 4, RED)
    draw_text_centred(px, W // 2, 134, "SIX STORIES FROM AROUND THE GLOBE", 2, INK)
    draw_hline(px, MARGIN, 152, W - 2 * MARGIN, INK, 2)


def draw_panel(px, x, y, story):
    fill_rect(px, x, y, PANEL_W, PANEL_H, PANEL)
    draw_rect(px, x, y, PANEL_W, PANEL_H, INK, 2)
    pad = 16
    # Kicker (red, scale 2) and headline (ink, scale 3).
    draw_text(px, x + pad, y + 14, story["kicker"], 2, RED)
    draw_text(px, x + pad, y + 36, story["headline"], 3, INK)
    draw_hline(px, x + pad, y + 66, PANEL_W - 2 * pad, GREY, 1)
    # Body lines (scale 2, 16 px line pitch).
    for i, line in enumerate(story["body"]):
        draw_text(px, x + pad, y + 78 + i * 17, line, 2, INK)
    # Motif band at the bottom of the panel.
    draw_motif(px, x + PANEL_W // 2, y + PANEL_H - 62, story["motif"])


def draw_footer(px):
    draw_hline(px, MARGIN, 966, W - 2 * MARGIN, INK, 2)
    draw_text_centred(px, W // 2, 976,
                      "29 NOVEMBER 2026 - SIX VERIFIED STORIES", 2, INK)


# ---------------------------------------------------------------------------
# Motifs. Each is drawn inside a 56 px tall band whose top is y, centred
# horizontally on cx. All shapes are plain rectangles, lines and circles.
# ---------------------------------------------------------------------------
def draw_motif(px, cx, y, kind):
    cy = y + 28
    if kind == "ballot":
        # Ballot slip with a red tick, dropping into a ballot box.
        fill_rect(px, cx - 16, y, 32, 20, PANEL)
        draw_rect(px, cx - 16, y, 32, 20, INK, 2)
        draw_line(px, cx - 10, y + 11, cx - 4, y + 17, RED, 3)
        draw_line(px, cx - 4, y + 17, cx + 12, y + 5, RED, 3)
        fill_rect(px, cx - 44, y + 22, 88, 34, PANEL)
        draw_rect(px, cx - 44, y + 22, 88, 34, INK, 3)
        fill_rect(px, cx - 18, y + 22, 36, 4, INK)
    elif kind == "barrel":
        # Oil barrel with two bands, labelled OIL.
        fill_rect(px, cx - 26, y, 52, 56, PANEL)
        draw_rect(px, cx - 26, y, 52, 56, INK, 3)
        fill_rect(px, cx - 26, y + 14, 52, 5, INK)
        fill_rect(px, cx - 26, y + 38, 52, 5, INK)
        draw_text(px, cx - 18, y + 22, "OIL", 2, INK)
    elif kind == "tennis":
        # Tennis ball with two curved seams.
        draw_circle_outline(px, cx, cy, 26, INK, 3)
        draw_line(px, cx - 16, cy - 24, cx - 6, cy, INK, 2)
        draw_line(px, cx - 6, cy, cx - 16, cy + 24, INK, 2)
        draw_line(px, cx + 16, cy - 24, cx + 6, cy, INK, 2)
        draw_line(px, cx + 6, cy, cx + 16, cy + 24, INK, 2)
    elif kind == "chess":
        # 4x4 chessboard.
        cell = 13
        x0 = cx - 2 * cell
        y0 = y + 2
        fill_rect(px, x0, y0, 4 * cell, 4 * cell, PANEL)
        for r in range(4):
            for c in range(4):
                if (r + c) % 2 == 0:
                    fill_rect(px, x0 + c * cell, y0 + r * cell,
                              cell, cell, INK)
        draw_rect(px, x0, y0, 4 * cell, 4 * cell, INK, 2)
    elif kind == "flags":
        # Two flags on poles (one red, one ink).
        fill_rect(px, cx - 36, y, 4, 56, INK)
        fill_rect(px, cx - 32, y, 36, 20, RED)
        fill_rect(px, cx + 14, y, 4, 56, INK)
        fill_rect(px, cx + 18, y, 36, 20, INK)
    elif kind == "flag":
        # Checkered racing flag on a pole.
        fill_rect(px, cx - 48, y, 4, 56, INK)
        cell = 11
        x0 = cx - 44
        y0 = y + 2
        fill_rect(px, x0, y0, 5 * cell, 4 * cell, PANEL)
        for r in range(4):
            for c in range(5):
                if (r + c) % 2 == 0:
                    fill_rect(px, x0 + c * cell, y0 + r * cell,
                              cell, cell, INK)
        draw_rect(px, x0, y0, 5 * cell, 4 * cell, INK, 2)


def build_image():
    px = new_canvas()
    draw_rect(px, 8, 8, W - 16, H - 16, INK, 2)
    draw_rect(px, 14, 14, W - 28, H - 28, GREY, 1)
    draw_masthead(px)
    for i, story in enumerate(STORIES):
        col = i % 2
        row = i // 2
        x = MARGIN + col * (PANEL_W + PANEL_GAP_X)
        y = PANELS_Y0 + row * (PANEL_H + PANEL_GAP_Y)
        draw_panel(px, x, y, story)
    draw_footer(px)
    return encode_png(px)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    data = build_image()
    path = os.path.join(out_dir, "entry.png")
    with open(path, "wb") as f:
        f.write(data)
    print("wrote %s (%d bytes)" % (path, len(data)))


if __name__ == "__main__":
    main()
