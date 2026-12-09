#!/usr/bin/env python3
"""Generate the SVG artwork for the dachanh GitHub profile README.

Quiet and typographic: ivory card stock, deep forest ink, brass accents,
hairline rules. Type is set in generic families (Georgia, then serif), because
GitHub serves these files through an image proxy that refuses to load a web
font — a generic family resolves against whatever the reader already has.

    python3 tools/art.py
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
DATA = pathlib.Path(__file__).resolve().parent / "wrapped-2026.json"

# ---------------------------------------------------------------- palette ----
PAPER = "#F5F1E8"
PAPER2 = "#EDE7D9"
INK = "#1F2420"
GREEN = "#2E4635"
BRASS = "#A8884C"
BURGUNDY = "#6B2F33"
MUTED = "#7D7566"
RULE = "#CFC6B0"

SERIF = "Georgia,&apos;Iowan Old Style&apos;,&apos;Palatino Linotype&apos;,&apos;Times New Roman&apos;,serif"
W = 1000


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(s, x, y, size, fill, anchor="middle", ls=0, weight=400, op=None, style=""):
    if ls and anchor == "middle":
        x += ls / 2          # letter-spacing adds a trailing gap; re-centre
    a = (f'<text x="{x}" y="{y}" font-family="{SERIF}" font-size="{size}" '
         f'fill="{fill}" text-anchor="{anchor}" font-weight="{weight}"')
    if ls:
        a += f' letter-spacing="{ls}"'
    if op is not None:
        a += f' fill-opacity="{op}"'
    if style:
        a += f' font-style="{style}"'
    return a + f">{esc(s)}</text>"


def box(x, y, w, h, fill="none", stroke=None, sw=1, rx=0):
    a = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"'
    if rx:
        a += f' rx="{rx}"'
    if stroke:
        a += f' stroke="{stroke}" stroke-width="{sw}"'
    return a + "/>"


def line(x1, y1, x2, y2, stroke, sw=1, dash=None, flow=None):
    a = (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" '
         f'stroke-width="{sw}"')
    if dash:
        a += f' stroke-dasharray="{dash}"'
    if flow:
        return a + (f'><animate attributeName="stroke-dashoffset" values="{flow[0]};{flow[1]}" '
                    f'dur="{flow[2]}" repeatCount="indefinite"/></line>')
    return a + "/>"


def diamond(cx, cy, r, fill):
    return (f'<polygon points="{cx},{cy - r} {cx + r},{cy} {cx},{cy + r} {cx - r},{cy}" '
            f'fill="{fill}"/>')


def tri(cx, cy, r, fill, direction="r"):
    if direction == "r":
        pts = f"{cx - r},{cy - r} {cx + r},{cy} {cx - r},{cy + r}"
    else:
        pts = f"{cx - r},{cy - r} {cx + r},{cy - r} {cx},{cy + r}"
    return f'<polygon points="{pts}" fill="{fill}"/>'


def card(h, border=True):
    """Ivory card with a double hairline rule and brass corner lozenges."""
    o = [box(0, 0, W, h, PAPER)]
    if border:
        o.append(box(12.5, 12.5, W - 25, h - 25, "none", INK, 1.4))
        o.append(box(20.5, 20.5, W - 41, h - 41, "none", RULE, 0.8))
        for cx, cy in ((20.5, 20.5), (W - 20.5, 20.5), (20.5, h - 20.5), (W - 20.5, h - 20.5)):
            o.append(diamond(cx, cy, 3.4, BRASS))
    return o


def svg(h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" '
            f'viewBox="0 0 {W} {h}" role="img" aria-label="{title}">'
            f"<title>{title}</title>" + "".join(body) + "</svg>")


def write(name, data):
    ASSETS.mkdir(parents=True, exist_ok=True)
    (ASSETS / name).write_text(data + "\n", encoding="utf-8")
    print(f"  assets/{name:20} {len(data):>7,} bytes")


# ----------------------------------------------------------------- banner ----
def banner():
    H = 320
    o = card(H)
    cx = W / 2
    # monogram
    o.append(f'<circle cx="{cx}" cy="86" r="27" fill="none" stroke="{BRASS}" stroke-width="1.1"/>')
    o.append(text("D", cx, 96, 30, GREEN, ls=0))
    # name
    o.append(text("DACHANH", cx, 186, 76, GREEN, ls=20))
    # rule with a lozenge
    o.append(line(cx - 150, 214, cx - 16, 214, RULE, 1))
    o.append(line(cx + 16, 214, cx + 150, 214, RULE, 1))
    o.append(diamond(cx, 214, 4.5, BRASS))
    # subtitle
    o.append(text("INFRASTRUCTURE · KUBERNETES · GITOPS", cx, 246, 15, MUTED, ls=5))
    o.append(text("EST. MMXVII", cx, 280, 12, BRASS, ls=4))
    return svg(H, o, "dachanh")


# ---------------------------------------------------------------- divider ----
def divider():
    H = 44
    o = [box(0, 0, W, H, PAPER)]
    o.append(line(300, 22, 480, 22, RULE, 1))
    o.append(line(520, 22, 700, 22, RULE, 1))
    o.append(diamond(500, 22, 4, BRASS))
    return svg(H, o, "")


# ---------------------------------------------------------------- headers ----
def header(label):
    H = 72
    o = [box(0, 0, W, H, PAPER)]
    o.append(diamond(34, 36, 4.5, BRASS))
    o.append(text(label.upper(), 54, 43, 19, INK, anchor="start", ls=6))
    o.append(line(34, 59, W - 34, 59, RULE, 1))
    return svg(H, o, f"{label} section")


# ------------------------------------------------------------ the cluster ----
def cluster():
    H = 470
    o = card(H)
    o.append(text("CLUSTER TOPOLOGY", W / 2, 68, 13, MUTED, ls=5))

    def node_box(x, y, w, h, label, stroke=INK, fill=PAPER2, size=14):
        o.append(box(x, y, w, h, fill, stroke, 1.1, rx=2))
        o.append(text(label.upper(), x + w / 2, y + h / 2 + 5, size, INK, ls=3))

    def wire(x1, y1, x2, y2, animated=False):
        o.append(line(x1, y1, x2, y2, MUTED, 1,
                      dash="4 4" if animated else None,
                      flow=("16", "0", "2.8s") if animated else None))

    # delivery path
    node_box(60, 100, 120, 48, "git")
    wire(180, 124, 232, 124, True)
    o.append(tri(240, 124, 6, MUTED))
    node_box(248, 100, 150, 48, "argo cd")
    wire(398, 124, 450, 124, True)
    o.append(tri(458, 124, 6, MUTED))

    # control plane
    o.append(box(466, 88, 474, 72, PAPER2, GREEN, 1.3, rx=2))
    o.append(text("CONTROL PLANE", 703, 112, 13, GREEN, ls=4))
    for bx, label in ((486, "api"), (636, "etcd"), (786, "sched")):
        o.append(box(bx, 122, 134, 26, PAPER, RULE, 1, rx=2))
        o.append(text(label.upper(), bx + 67, 140, 12, MUTED, ls=3))

    # bus down to the workers
    wire(703, 160, 703, 196)
    wire(170, 196, 830, 196)
    for x in (170, 500, 830):
        wire(x, 196, x, 232)
        o.append(tri(x, 240, 6, MUTED, "d"))

    # workers
    ramp = [GREEN, "#44604C", BRASS, "#8C7A57", BURGUNDY, "#55413F"]
    for i, nx in enumerate((60, 390, 720)):
        o.append(box(nx, 246, 220, 118, PAPER2, INK, 1.1, rx=2))
        o.append(text(f"NODE-{i + 1}", nx + 110, 272, 13, INK, ls=4))
        for row in range(2):
            for col3 in range(3):
                px, py = nx + 22 + col3 * 60, 288 + row * 34
                o.append(box(px, py, 46, 24, PAPER, RULE, 0.9, rx=2))
                o.append(box(px + 8, py + 8, 30, 8, ramp[(i * 6 + row * 3 + col3) % len(ramp)], rx=1))

    # out to the world
    wire(500, 364, 500, 392)
    node_box(390, 392, 220, 44, "ingress", GREEN, PAPER2, 13)
    wire(610, 414, 662, 414, True)
    o.append(tri(670, 414, 6, MUTED))
    node_box(678, 392, 160, 44, "users", RULE, PAPER, 13)
    return svg(H, o, "kubernetes cluster topology")


# -------------------------------------------------------------- the stack ----
def skills(langs):
    rows = langs[:6]
    H = 126 + len(rows) * 46
    o = card(H)
    o.append(text("LANGUAGE MIX", W / 2, 68, 13, MUTED, ls=5))
    shades = [GREEN, "#3E5A46", "#57755C", BRASS, "#A99A78", MUTED]
    y = 112
    for i, (name, pct) in enumerate(rows):
        o.append(text(name, 70, y + 5, 19, INK, anchor="start", ls=1))
        o.append(line(300, y, 880, y, RULE, 1))
        o.append(box(300, y - 4, 580 * pct / 100, 8, shades[i % len(shades)], rx=1))
        o.append(text(f"{pct:.1f}%", 930, y + 5, 15, MUTED, anchor="end", ls=1))
        y += 46
    return svg(H, o, "language mix")


# --------------------------------------------------------------- the year ----
def year_card(d):
    cal = d["calendar"]
    total = sum(c["count"] for c in cal)
    active = [c for c in cal if c["count"] > 0]
    best = max(cal, key=lambda c: c["count"])
    streak = cur = 0
    for c in cal:
        cur = cur + 1 if c["count"] > 0 else 0
        streak = max(streak, cur)
    months = ["January", "February", "March", "April", "May", "June", "July",
              "August", "September", "October", "November", "December"]
    bm = f"{months[int(best['date'][5:7]) - 1]} {int(best['date'][8:10])}"

    H = 502
    o = card(H)
    o.append(text("THE YEAR", W / 2, 72, 13, MUTED, ls=5))
    o.append(text("2026", W / 2, 136, 54, GREEN, ls=12))
    o.append(line(430, 160, 570, 160, RULE, 1))

    rows = [("Contributions", f"{total:,}", INK),
            ("Longest streak", f"{streak} days", GREEN),
            ("Days with a commit", f"{len(active)} of {len(cal)}", INK),
            ("Busiest day", f"{bm} — {best['count']}", BURGUNDY)]
    y = 206
    for label, val, col in rows:
        o.append(text(label, 90, y, 17, MUTED, anchor="start", ls=1))
        o.append(text(val, 910, y, 17, col, anchor="end", ls=1))
        o.append(line(90, y + 13, 910, y + 13, RULE, 0.8))
        y += 44

    ramp = ["#E7E1D1", "#C8D2BC", "#9DB096", "#6B8A6E", GREEN]
    cell, pitch = 9, 11
    weeks = 1 + sum(1 for i, c in enumerate(cal) if i and c["weekday"] == 0)
    gx, gy = (W - weeks * pitch) / 2, 382
    col = 0
    for i, c in enumerate(cal):
        if i and c["weekday"] == 0:
            col += 1
        n = c["count"]
        k = 0 if n == 0 else 1 if n < 4 else 2 if n < 10 else 3 if n < 20 else 4
        o.append(box(gx + col * pitch, gy + c["weekday"] * pitch, cell, cell, ramp[k], rx=1.5))
    o.append(text("JANUARY", gx, gy - 12, 10, MUTED, anchor="start", ls=3))
    o.append(text("DECEMBER", gx + weeks * pitch - cell, gy - 12, 10, MUTED, anchor="end", ls=3))
    return svg(H, o, "2026 in contributions")


# ------------------------------------------------------------------- main ----
def main():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    tot = sum(l["size"] for l in d["languages"])
    langs = [(l["name"], l["size"] / tot * 100) for l in d["languages"]]

    print("generating artwork:")
    write("banner.svg", banner())
    write("divider.svg", divider())
    write("cluster.svg", cluster())
    write("skills.svg", skills(langs))
    write("year-2026.svg", year_card(d))
    for label, slug in (("About", "about"), ("The cluster", "infra"), ("The stack", "stack"),
                        ("The lab", "work"), ("The year", "year"), ("Elsewhere", "connect")):
        write(f"h-{slug}.svg", header(label))


if __name__ == "__main__":
    main()
