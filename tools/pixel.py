#!/usr/bin/env python3
"""Generate pixel-art SVG assets for the dachanh GitHub profile README.

Every glyph is drawn from a hand-plotted 5x7 bitmap font, so nothing depends on
web fonts (which GitHub's image proxy will not load). Re-run after editing:

    python3 tools/pixel.py
"""
import json
import pathlib
import random

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
DATA = pathlib.Path(__file__).resolve().parent / "wrapped-2026.json"

# ---------------------------------------------------------------- palette ----
BG0 = "#0b0e17"
BG1 = "#141a2e"
BG2 = "#1d2540"
LINE = "#2f3a5c"
GREEN = "#3ddc97"
CYAN = "#5bc8f5"
MAG = "#ff6ac1"
YEL = "#ffd166"
WHITE = "#e9f1ff"
GRAY = "#7d89a8"
SHADOW = "#05070d"

# ------------------------------------------------------------------ font ----
_F = {
    "A": "01110/10001/10001/11111/10001/10001/10001",
    "B": "11110/10001/10001/11110/10001/10001/11110",
    "C": "01110/10001/10000/10000/10000/10001/01110",
    "D": "11110/10001/10001/10001/10001/10001/11110",
    "E": "11111/10000/10000/11110/10000/10000/11111",
    "F": "11111/10000/10000/11110/10000/10000/10000",
    "G": "01110/10001/10000/10111/10001/10001/01110",
    "H": "10001/10001/10001/11111/10001/10001/10001",
    "I": "11111/00100/00100/00100/00100/00100/11111",
    "J": "00111/00010/00010/00010/00010/10010/01100",
    "K": "10001/10010/10100/11000/10100/10010/10001",
    "L": "10000/10000/10000/10000/10000/10000/11111",
    "M": "10001/11011/10101/10101/10001/10001/10001",
    "N": "10001/11001/10101/10011/10001/10001/10001",
    "O": "01110/10001/10001/10001/10001/10001/01110",
    "P": "11110/10001/10001/11110/10000/10000/10000",
    "Q": "01110/10001/10001/10001/10101/10011/01101",
    "R": "11110/10001/10001/11110/10100/10010/10001",
    "S": "01111/10000/10000/01110/00001/00001/11110",
    "T": "11111/00100/00100/00100/00100/00100/00100",
    "U": "10001/10001/10001/10001/10001/10001/01110",
    "V": "10001/10001/10001/10001/10001/01010/00100",
    "W": "10001/10001/10001/10101/10101/11011/10001",
    "X": "10001/10001/01010/00100/01010/10001/10001",
    "Y": "10001/10001/01010/00100/00100/00100/00100",
    "Z": "11111/00001/00010/00100/01000/10000/11111",
    "0": "01110/10001/10011/10101/11001/10001/01110",
    "1": "00100/01100/00100/00100/00100/00100/01110",
    "2": "01110/10001/00001/00010/00100/01000/11111",
    "3": "11111/00010/00100/00010/00001/10001/01110",
    "4": "00010/00110/01010/10010/11111/00010/00010",
    "5": "11111/10000/11110/00001/00001/10001/01110",
    "6": "00110/01000/10000/11110/10001/10001/01110",
    "7": "11111/00001/00010/00100/01000/01000/01000",
    "8": "01110/10001/10001/01110/10001/10001/01110",
    "9": "01110/10001/10001/01111/00001/00010/01100",
    " ": "00000/00000/00000/00000/00000/00000/00000",
    ".": "00000/00000/00000/00000/00000/01100/01100",
    ",": "00000/00000/00000/00000/00100/00100/01000",
    "-": "00000/00000/00000/01110/00000/00000/00000",
    "_": "00000/00000/00000/00000/00000/00000/11111",
    "+": "00000/00100/00100/11111/00100/00100/00000",
    "/": "00001/00010/00010/00100/01000/01000/10000",
    ":": "00000/00100/00000/00000/00000/00100/00000",
    "!": "00100/00100/00100/00100/00100/00000/00100",
    "?": "01110/10001/00001/00110/00100/00000/00100",
    "<": "00010/00100/01000/10000/01000/00100/00010",
    ">": "01000/00100/00010/00001/00010/00100/01000",
    "[": "00110/00100/00100/00100/00100/00100/00110",
    "]": "01100/00100/00100/00100/00100/00100/01100",
    "(": "00010/00100/01000/01000/01000/00100/00010",
    ")": "01000/00100/00010/00010/00010/00100/01000",
    "#": "01010/01010/11111/01010/11111/01010/01010",
    "*": "00000/01010/00100/11111/00100/01010/00000",
    "@": "01110/10001/10111/10101/10111/10000/01110",
    "%": "10001/10010/00010/00100/01000/01001/10001",
    "'": "00100/00100/00000/00000/00000/00000/00000",
    "=": "00000/00000/11111/00000/11111/00000/00000",
}
FONT = {k: v.split("/") for k, v in _F.items()}


def rect(x, y, w, h, fill, anim=""):
    tag = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"'
    return f"{tag}>{anim}</rect>" if anim else f"{tag}/>"


def blink(dur="1s", begin="0s", values="1;0"):
    return (
        f'<animate attributeName="opacity" values="{values}" dur="{dur}" '
        f'begin="{begin}" calcMode="discrete" repeatCount="indefinite"/>'
    )


def fade(dur="2.4s", begin="0s", values="1;0.2;1"):
    return (
        f'<animate attributeName="opacity" values="{values}" dur="{dur}" '
        f'begin="{begin}" repeatCount="indefinite"/>'
    )


def text_w(s, scale=1, sp=1):
    return 0 if not s else (len(s) * 5 + (len(s) - 1) * sp) * scale


def draw_text(out, s, x, y, color, scale=1, sp=1, shadow=None, shadow_off=None):
    """Blit `s` at (x, y) in output units; `scale` is the size of one font pixel."""
    if shadow:
        d = scale if shadow_off is None else shadow_off
        draw_text(out, s, x + d, y + d, shadow, scale, sp)
    cx = x
    for ch in s:
        rows = FONT.get(ch.upper(), FONT["?"])
        for ry, row in enumerate(rows):
            run = 0
            for rx in range(6):
                on = rx < 5 and row[rx] == "1"
                if on:
                    run += 1
                elif run:
                    out.append(
                        rect(cx + (rx - run) * scale, y + ry * scale, run * scale, scale, color)
                    )
                    run = 0
        cx += (5 + sp) * scale
    return cx


def frame(out, w, h, s, border=GREEN, inner=LINE, bg=BG1):
    """Chunky double pixel border, drawn in logical pixels scaled by `s`."""
    out.append(rect(0, 0, w * s, h * s, border))
    out.append(rect(s, s, (w - 2) * s, (h - 2) * s, bg))
    # corner notches, the classic 8-bit window look
    for cx, cy in ((1, 1), (w - 2, 1), (1, h - 2), (w - 2, h - 2)):
        out.append(rect(cx * s, cy * s, s, s, border))
    out.append(rect(2 * s, 2 * s, (w - 4) * s, s, inner))
    out.append(rect(2 * s, (h - 3) * s, (w - 4) * s, s, inner))


def svg(w, h, body, title):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{title}">'
        f'<title>{title}</title>'
        '<g shape-rendering="crispEdges">' + "".join(body) + "</g></svg>"
    )


def write(name, data):
    ASSETS.mkdir(parents=True, exist_ok=True)
    (ASSETS / name).write_text(data + "\n", encoding="utf-8")
    print(f"  assets/{name:22} {len(data):>7,} bytes")


# ---------------------------------------------------------------- banner ----
def banner():
    S, W, H = 4, 200, 66
    o = []
    frame(o, W, H, S, border=GREEN, inner=BG2, bg=BG1)

    rnd = random.Random(7)
    o.append(rect(3 * S, 3 * S, (W - 6) * S, 42 * S, "#101631"))
    for _ in range(52):
        sx, sy = rnd.randint(4, W - 5), rnd.randint(4, 42)
        c = rnd.choice([WHITE, CYAN, GRAY, WHITE])
        o.append(
            rect(sx * S, sy * S, S, S, c,
                 fade(f"{rnd.uniform(1.8, 4.6):.1f}s", f"{rnd.uniform(0, 3):.1f}s"))
        )
    # moon
    o.append(rect(174 * S, 5 * S, 8 * S, 8 * S, "#f4f0dc"))
    o.append(rect(173 * S, 6 * S, S, 6 * S, "#f4f0dc"))
    o.append(rect(182 * S, 6 * S, S, 6 * S, "#f4f0dc"))
    for mx, my, mw in ((176, 7, 2), (179, 10, 2), (175, 10, 1)):
        o.append(rect(mx * S, my * S, mw * S, S, "#d8d2b4"))

    # title
    t, ts = "DACHANH", 3
    tx = (W - text_w(t, ts)) // 2
    draw_text(o, t, tx * S, 10 * S, GREEN, ts * S, 1, shadow=SHADOW, shadow_off=S)

    # subtitle + blinking cursor
    sub = "GO / PYTHON / K8S / LLMOPS"
    total = text_w(sub) + 6
    sx = (W - total) // 2
    draw_text(o, sub, sx * S, 36 * S, CYAN, S)
    o.append(rect((sx + text_w(sub) + 2) * S, 36 * S, 4 * S, 7 * S, GREEN, blink("1.1s")))

    # horizon + skyline
    o.append(rect(3 * S, 45 * S, (W - 6) * S, S, LINE))
    x = 3
    rnd2 = random.Random(21)
    while x < W - 4:
        bw = min(rnd2.randint(6, 14), W - 4 - x)
        bh = rnd2.randint(4, 16)
        top = 62 - bh
        o.append(rect(x * S, top * S, bw * S, (62 - top) * S, "#0d1226"))
        o.append(rect(x * S, top * S, bw * S, S, "#161d3a"))
        for wy in range(top + 2, 60, 3):
            for wx in range(x + 1, x + bw - 1, 3):
                if rnd2.random() < 0.40:
                    o.append(
                        rect(wx * S, wy * S, S, S, YEL,
                             fade(f"{rnd2.uniform(2.5, 6.0):.1f}s",
                                  f"{rnd2.uniform(0, 4):.1f}s", "1;0.2;1"))
                    )
        x += bw + 1
    o.append(rect(3 * S, 62 * S, (W - 6) * S, S, GREEN))
    return svg(W * S, H * S, o, "dachanh - pixel banner")


# --------------------------------------------------------------- headers ----
SPRITES = {
    "about": ("0111110/1000001/1011101/1000001/1010101/1000001/0111110", GREEN),
    "stack": ("0011100/0111110/1111111/0000000/0111110/1111111/0000000", CYAN),
    "stats": ("0000000/0000100/0001100/0010100/0110100/1110100/1111111", YEL),
    "work": ("1111111/1000001/1011101/1010101/1011101/1000001/1111111", MAG),
    "year": ("0111110/1000001/1010101/1000001/1011101/1000001/0111110", GREEN),
    "connect": ("1111111/1100011/1010101/1001001/1000001/1000001/1111111", CYAN),
}


def header(label, key):
    S, W, H = 4, 200, 18
    spr, col = SPRITES[key]
    o = [rect(0, 0, W * S, H * S, BG1)]
    o.append(rect(0, 0, 2 * S, H * S, col))          # tab accent
    o.append(rect(0, (H - 1) * S, W * S, S, BG2))
    for ry, row in enumerate(spr.split("/")):        # sprite at 2x
        for rx, ch in enumerate(row):
            if ch == "1":
                o.append(rect((7 + rx * 2) * S, (2 + ry * 2) * S, 2 * S, 2 * S, col))
    lx = 26
    draw_text(o, label, lx * S, 2 * S, WHITE, 2 * S, 1, shadow=SHADOW, shadow_off=S)
    dx = lx + text_w(label, 2) + 6
    while dx < W - 6:
        o.append(rect(dx * S, 8 * S, 3 * S, S, LINE))
        dx += 6
    return svg(W * S, H * S, o, f"{label} section header")


# --------------------------------------------------------------- divider ----
def divider():
    S, W, H = 4, 200, 5
    o = []
    for x in range(0, W, 4):
        o.append(rect(x * S, 2 * S, 2 * S, S, LINE))
    for i, c in ((0, GREEN), (1, GREEN), (2, CYAN)):
        o.append(rect((W // 2 - 4 + i * 3) * S, 2 * S, 2 * S, S, c))
    o.append(rect((W // 2) * S, S, S, 3 * S, MAG))
    o.append(rect((W // 2 - 1) * S, 2 * S, 3 * S, S, MAG))
    return svg(W * S, H * S, o, "pixel divider")


# ------------------------------------------------------------ skill bars ----
def skills(langs):
    S, W = 4, 200
    rows = langs[:6]
    H = 8 + len(rows) * 11
    o = []
    frame(o, W, H, S, border=LINE, inner=BG2, bg=BG1)
    cols = [GREEN, CYAN, MAG, YEL, "#9d8cff", GRAY]
    y = 6
    for i, (name, pct) in enumerate(rows):
        c = cols[i % len(cols)]
        draw_text(o, name[:10], 5 * S, y * S, WHITE, S)
        bx, bw = 69, 100
        o.append(rect(bx * S, y * S, bw * S, 7 * S, BG2))
        o.append(rect(bx * S, y * S, bw * S, S, LINE))
        o.append(rect(bx * S, (y + 6) * S, bw * S, S, LINE))
        o.append(rect(bx * S, y * S, S, 7 * S, LINE))
        o.append(rect((bx + bw - 1) * S, y * S, S, 7 * S, LINE))
        fill = max(2, int(round(pct / 100 * (bw - 4) / 2)) * 2)
        for seg in range(0, fill, 4):
            o.append(rect((bx + 2 + seg) * S, (y + 2) * S, 3 * S, 3 * S, c))
        draw_text(o, f"{pct:.0f}%".rjust(3), 174 * S, y * S, c, S)
        y += 11
    return svg(W * S, H * S, o, "language mix")


# ------------------------------------------------------- year 2026 card ----
def year_card(d):
    S, W, H = 4, 200, 112
    cal = d["calendar"]
    total = sum(c["count"] for c in cal)
    active = [c for c in cal if c["count"] > 0]
    best = max(cal, key=lambda c: c["count"])
    streak = cur = 0
    for c in cal:
        cur = cur + 1 if c["count"] > 0 else 0
        streak = max(streak, cur)
    months = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
    bm = f"{months[int(best['date'][5:7]) - 1]} {int(best['date'][8:10])}"

    o = []
    frame(o, W, H, S, border=GREEN, inner=BG2, bg=BG1)
    title = "2026 WRAPPED"
    draw_text(o, title, (W - text_w(title, 2)) // 2 * S, 6 * S, GREEN, 2 * S, 1, shadow=SHADOW)

    lines = [
        ("CONTRIBUTIONS", f"{total}", WHITE),
        ("LONGEST STREAK", f"{streak} DAYS", GREEN),
        ("ACTIVE DAYS", f"{len(active)}/{len(cal)}", CYAN),
        ("BUSIEST DAY", f"{bm} ({best['count']})", MAG),
    ]
    y = 26
    for label, val, c in lines:
        draw_text(o, label, 7 * S, y * S, GRAY, S)
        dx = 7 + text_w(label) + 3
        vx = W - 7 - text_w(val)
        while dx < vx - 2:
            o.append(rect(dx * S, (y + 5) * S, S, S, LINE))
            dx += 2
        draw_text(o, val, vx * S, y * S, c, S)
        y += 10

    # contribution heatmap, 1 logical pixel block per day
    cell, pitch = 2, 3
    weeks = 1 + sum(1 for i, c in enumerate(cal) if i and c["weekday"] == 0)
    gx = (W - weeks * pitch) // 2
    gy = 70
    ramp = [BG2, "#15543c", "#1f8a5e", GREEN, "#9bffcf"]
    col = 0
    for c in cal:
        wd = c["weekday"]
        if wd == 0 and c is not cal[0]:
            col += 1
        n = c["count"]
        k = 0 if n == 0 else 1 if n < 4 else 2 if n < 10 else 3 if n < 20 else 4
        o.append(rect((gx + col * pitch) * S, (gy + wd * pitch) * S, cell * S, cell * S, ramp[k]))

    draw_text(o, "LESS", 7 * S, 95 * S, GRAY, S)
    lx = 7 + text_w("LESS") + 3
    for k in range(5):
        o.append(rect((lx + k * pitch) * S, 96 * S, cell * S, cell * S, ramp[k]))
    draw_text(o, "MORE", (lx + 5 * pitch + 2) * S, 95 * S, GRAY, S)
    tag = "JAN " + chr(62) + " DEC"
    draw_text(o, tag, (W - 7 - text_w(tag)) * S, 95 * S, LINE, S)
    return svg(W * S, H * S, o, "dachanh 2026 contributions")


# ------------------------------------------------------------------ main ----
def main():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    tot = sum(l["size"] for l in d["languages"])
    langs = [(l["name"].upper(), l["size"] / tot * 100) for l in d["languages"]]

    print("generating pixel assets:")
    write("banner.svg", banner())
    write("divider.svg", divider())
    write("skills.svg", skills(langs))
    write("year-2026.svg", year_card(d))
    for label, key in (
        ("ABOUT", "about"),
        ("STACK", "stack"),
        ("LAB", "work"),
        ("STATS", "stats"),
        ("2026", "year"),
        ("CONNECT", "connect"),
    ):
        write(f"h-{key}.svg", header(label, key))


if __name__ == "__main__":
    main()
