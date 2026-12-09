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
# cyberpunk: neon pink + electric cyan over a deep violet black
BG0 = "#05030d"
BG1 = "#0d0a1a"
BG2 = "#1a1233"
LINE = "#3a2a5c"
PINK = "#ff2a6d"
CYAN = "#05d9e8"
PURPLE = "#b14aed"
AMBER = "#ffd319"
ICE = "#d1f7ff"
GRAY = "#7a6ca8"
SHADOW = "#05030d"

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


def rect(x, y, w, h, fill, anim="", op=None):
    tag = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"'
    if op is not None:
        tag += f' fill-opacity="{op}"'
    return f"{tag}>{anim}</rect>" if anim else f"{tag}/>"


def group(children, anim=""):
    return "<g>" + anim + "".join(children) + "</g>"


def slide_y(y0, y1, dur="5s"):
    return (
        f'<animate attributeName="y" values="{y0};{y1}" dur="{dur}" '
        f'repeatCount="indefinite"/>'
    )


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


def frame(out, w, h, s, border=PINK, inner=LINE, bg=BG1):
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
    frame(o, W, H, S, border=PINK, inner=BG2, bg=BG1)

    rnd = random.Random(7)
    # violet night sky, banded
    o.append(rect(3 * S, 3 * S, (W - 6) * S, 42 * S, "#120a26"))
    o.append(rect(3 * S, 30 * S, (W - 6) * S, 15 * S, "#1b0e3a"))
    o.append(rect(3 * S, 40 * S, (W - 6) * S, 5 * S, "#2a1150"))
    for _ in range(44):
        sx, sy = rnd.randint(4, W - 5), rnd.randint(4, 40)
        c = rnd.choice([ICE, CYAN, PURPLE, ICE])
        o.append(
            rect(sx * S, sy * S, S, S, c,
                 fade(f"{rnd.uniform(1.8, 4.6):.1f}s", f"{rnd.uniform(0, 3):.1f}s"))
        )
    # pale orb with a neon rim
    o.append(rect(173 * S, 5 * S, 10 * S, 9 * S, "#2a1150"))
    o.append(rect(174 * S, 5 * S, 8 * S, 9 * S, "#e8dcff"))
    o.append(rect(173 * S, 6 * S, S, 7 * S, "#e8dcff"))
    o.append(rect(182 * S, 6 * S, S, 7 * S, "#e8dcff"))
    for mx, my, mw in ((176, 7, 2), (179, 10, 2), (175, 11, 1)):
        o.append(rect(mx * S, my * S, mw * S, S, "#b9a6e0"))

    # title with chromatic aberration: pink ghost left, cyan ghost right
    t, ts = "DACHANH", 3
    tx = (W - text_w(t, ts)) // 2
    ghost = []
    draw_text(ghost, t, (tx - 1) * S, 10 * S, PINK, ts * S)
    o.append(group(ghost, fade("3.1s", "0s", "1;0.45;1")))
    ghost = []
    draw_text(ghost, t, (tx + 1) * S, 10 * S, CYAN, ts * S)
    o.append(group(ghost, fade("2.3s", "0.7s", "1;0.45;1")))
    draw_text(o, t, tx * S, 10 * S, ICE, ts * S)

    # subtitle + blinking cursor
    sub = "GO / PYTHON / K8S / GITOPS"
    sx = (W - (text_w(sub) + 6)) // 2
    draw_text(o, sub, sx * S, 36 * S, CYAN, S)
    o.append(rect((sx + text_w(sub) + 2) * S, 36 * S, 4 * S, 7 * S, PINK, blink("1.1s")))

    # horizon + skyline with neon signage
    o.append(rect(3 * S, 45 * S, (W - 6) * S, S, PINK, op=0.55))
    x = 3
    rnd2 = random.Random(21)
    while x < W - 4:
        bw = min(rnd2.randint(6, 14), W - 4 - x)
        bh = rnd2.randint(4, 16)
        top = 62 - bh
        o.append(rect(x * S, top * S, bw * S, (62 - top) * S, "#0a0618"))
        o.append(rect(x * S, top * S, bw * S, S, "#2a1150"))
        for wy in range(top + 2, 60, 3):
            for wx in range(x + 1, x + bw - 1, 3):
                if rnd2.random() < 0.40:
                    o.append(
                        rect(wx * S, wy * S, S, S, AMBER,
                             fade(f"{rnd2.uniform(2.5, 6.0):.1f}s",
                                  f"{rnd2.uniform(0, 4):.1f}s", "1;0.2;1"))
                    )
        if bh > 8 and rnd2.random() < 0.55:          # vertical neon sign
            sc = rnd2.choice([PINK, CYAN, PURPLE])
            sy = top + 2
            o.append(
                rect((x + bw - 2) * S, sy * S, S, (bh - 5) * S, sc,
                     fade(f"{rnd2.uniform(1.4, 3.2):.1f}s", f"{rnd2.uniform(0, 2):.1f}s", "1;0.3;1"))
            )
        x += bw + 1
    o.append(rect(3 * S, 62 * S, (W - 6) * S, S, PINK))

    # CRT scanlines + a scan bar sweeping down the panel
    for y in range(3, H - 3, 3):
        o.append(rect(3 * S, y * S, (W - 6) * S, S, "#000000", op=0.30))
    o.append(
        rect(3 * S, 3 * S, (W - 6) * S, 2 * S, CYAN,
             slide_y(3 * S, (H - 5) * S, "5.5s"), op=0.10)
    )
    return svg(W * S, H * S, o, "dachanh - cyberpunk pixel banner")


# --------------------------------------------------------------- headers ----
SPRITES = {
    "about": ("0111110/1000001/1011101/1000001/1010101/1000001/0111110", PINK),
    "stack": ("0011100/0111110/1111111/0000000/0111110/1111111/0000000", CYAN),
    "stats": ("0000000/0000100/0001100/0010100/0110100/1110100/1111111", AMBER),
    "work": ("1111111/1000001/1011101/1010101/1011101/1000001/1111111", PURPLE),
    "year": ("0111110/1000001/1010101/1000001/1011101/1000001/0111110", PINK),
    "connect": ("1111111/1100011/1010101/1001001/1000001/1000001/1111111", CYAN),
    "infra": ("1111111/1000101/1111111/0000000/1111111/1000101/1111111", PINK),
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
    draw_text(o, label, lx * S, 2 * S, ICE, 2 * S, 1, shadow=SHADOW, shadow_off=S)
    dx = lx + text_w(label, 2) + 6
    while dx < W - 6:
        o.append(rect(dx * S, 8 * S, 3 * S, S, LINE))
        dx += 6
    return svg(W * S, H * S, o, f"{label} section header")



# ----------------------------------------------------- k8s cluster diagram ----
def _box(o, S, x, y, w, h, col, fill=BG2):
    o.append(rect(x * S, y * S, w * S, h * S, fill))
    o.append(rect(x * S, y * S, w * S, S, col))
    o.append(rect(x * S, (y + h - 1) * S, w * S, S, col))
    o.append(rect(x * S, y * S, S, h * S, col))
    o.append(rect((x + w - 1) * S, y * S, S, h * S, col))


def _mid(o, S, txt, cx, y, col, scale=1):
    draw_text(o, txt, (cx - text_w(txt, scale) // 2) * S, y * S, col, scale * S)


def _wire_h(o, S, x0, x1, y, col):
    o.append(rect(x0 * S, y * S, (x1 - x0) * S, S, col))


def _wire_v(o, S, x, y0, y1, col):
    o.append(rect(x * S, y0 * S, S, (y1 - y0) * S, col))


def _arrow(o, S, x, y, col):
    """Right-pointing arrowhead, 3 wide and 5 tall, centred on y."""
    for i, half in enumerate((2, 1, 0)):
        o.append(rect((x + i) * S, (y - half) * S, S, (half * 2 + 1) * S, col))


def _packet(o, S, x0, x1, y, col, dur, begin="0s"):
    anim = (
        f'<animate attributeName="x" values="{x0 * S};{x1 * S}" dur="{dur}" '
        f'begin="{begin}" repeatCount="indefinite"/>'
    )
    o.append(rect(x0 * S, y * S, 2 * S, 2 * S, col, anim))


def cluster():
    S, W, H = 4, 200, 104
    o = []
    frame(o, W, H, S, border=PINK, inner=BG2, bg=BG1)
    rnd = random.Random(11)

    # --- control plane -------------------------------------------------------
    _box(o, S, 86, 5, 110, 27, CYAN)
    _mid(o, S, "CONTROL PLANE", 141, 8, CYAN)
    for bx, bw, name in ((90, 30, "API"), (124, 30, "ETCD"), (158, 34, "SCHED")):
        _box(o, S, bx, 17, bw, 12, PURPLE, fill=BG1)
        _mid(o, S, name, bx + bw // 2, 20, ICE)

    # --- gitops feed ---------------------------------------------------------
    _box(o, S, 4, 12, 26, 13, PINK)
    _mid(o, S, "GIT", 17, 16, ICE)
    _wire_h(o, S, 30, 37, 18, PINK)
    _arrow(o, S, 34, 18, PINK)
    _box(o, S, 38, 12, 42, 13, PINK)
    _mid(o, S, "ARGOCD", 59, 16, ICE)
    _wire_h(o, S, 80, 87, 18, PINK)
    _arrow(o, S, 83, 18, PINK)
    _packet(o, S, 30, 36, 17, AMBER, "1.4s")
    _packet(o, S, 80, 86, 17, AMBER, "1.4s", "0.7s")

    # --- bus from control plane down to the nodes ----------------------------
    _wire_v(o, S, 141, 32, 40, CYAN)
    _wire_h(o, S, 35, 166, 40, CYAN)
    for cx in (35, 100, 165):
        _wire_v(o, S, cx, 40, 46, CYAN)
    _packet(o, S, 35, 164, 38, CYAN, "4.5s")

    # --- worker nodes --------------------------------------------------------
    for i, nx in enumerate((6, 71, 136)):
        _box(o, S, nx, 46, 58, 34, CYAN)
        _mid(o, S, f"NODE-{i + 1}", nx + 29, 49, CYAN)
        for row in range(2):
            for col in range(4):
                px, py = nx + 4 + col * 13, 58 + row * 11
                c = rnd.choice([PINK, PURPLE, AMBER, ICE])
                o.append(
                    rect(px * S, py * S, 10 * S, 8 * S, c,
                         fade(f"{rnd.uniform(2.0, 5.0):.1f}s", f"{rnd.uniform(0, 3):.1f}s",
                              "1;0.35;1"))
                )
                o.append(rect((px + 2) * S, (py + 2) * S, 6 * S, 4 * S, BG1))

    # --- ingress out to the world -------------------------------------------
    _wire_v(o, S, 100, 80, 86, PINK)
    _box(o, S, 62, 86, 48, 13, PINK)
    _mid(o, S, "INGRESS", 86, 90, ICE)
    _wire_h(o, S, 110, 117, 92, PINK)
    _arrow(o, S, 114, 92, PINK)
    _box(o, S, 118, 86, 40, 13, PURPLE)
    _mid(o, S, "USERS", 138, 90, ICE)
    _packet(o, S, 110, 116, 91, AMBER, "1.6s")

    for y in range(3, H - 3, 3):
        o.append(rect(3 * S, y * S, (W - 6) * S, S, "#000000", op=0.22))
    return svg(W * S, H * S, o, "kubernetes cluster, pixel diagram")


# --------------------------------------------------------------- divider ----
def divider():
    S, W, H = 4, 200, 5
    o = []
    for x in range(0, W, 4):
        o.append(rect(x * S, 2 * S, 2 * S, S, LINE))
    for i, c in ((0, PINK), (1, CYAN), (2, PINK)):
        o.append(rect((W // 2 - 4 + i * 3) * S, 2 * S, 2 * S, S, c))
    o.append(rect((W // 2) * S, S, S, 3 * S, PURPLE))
    o.append(rect((W // 2 - 1) * S, 2 * S, 3 * S, S, PURPLE))
    return svg(W * S, H * S, o, "pixel divider")


# ------------------------------------------------------------ skill bars ----
def skills(langs):
    S, W = 4, 200
    rows = langs[:6]
    H = 8 + len(rows) * 11
    o = []
    frame(o, W, H, S, border=LINE, inner=BG2, bg=BG1)
    cols = [PINK, CYAN, PURPLE, AMBER, "#9d8cff", GRAY]
    y = 6
    for i, (name, pct) in enumerate(rows):
        c = cols[i % len(cols)]
        draw_text(o, name[:10], 5 * S, y * S, ICE, S)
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
    frame(o, W, H, S, border=PINK, inner=BG2, bg=BG1)
    title = "2026 WRAPPED"
    draw_text(o, title, (W - text_w(title, 2)) // 2 * S, 6 * S, PINK, 2 * S, 1, shadow=SHADOW)

    lines = [
        ("CONTRIBUTIONS", f"{total}", ICE),
        ("LONGEST STREAK", f"{streak} DAYS", PINK),
        ("ACTIVE DAYS", f"{len(active)}/{len(cal)}", CYAN),
        ("BUSIEST DAY", f"{bm} ({best['count']})", PURPLE),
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
    ramp = [BG2, "#0b3a5c", "#0a8fa8", CYAN, "#9ff6ff"]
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
    write("cluster.svg", cluster())
    write("skills.svg", skills(langs))
    write("year-2026.svg", year_card(d))
    for label, key in (
        ("ABOUT", "about"),
        ("CLUSTER", "infra"),
        ("STACK", "stack"),
        ("LAB", "work"),
        ("STATS", "stats"),
        ("2026", "year"),
        ("CONNECT", "connect"),
    ):
        write(f"h-{key}.svg", header(label, key))


if __name__ == "__main__":
    main()
