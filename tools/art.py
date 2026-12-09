#!/usr/bin/env python3
"""Generate the single hero plate for the dachanh GitHub profile README.

One composed SVG rather than a stack of cards: nameplate, cluster topology,
the year's figures, and the contribution calendar, inside one ruled frame.
Two variants are emitted so the README can hand GitHub a light plate and a
dark one; the dark background matches GitHub's own canvas so the plate sits
in the page instead of glaring out of it.

Type is set in generic families (Georgia, then serif) because GitHub serves
these files through an image proxy that will not load a web font.

    python3 tools/art.py
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
DATA = pathlib.Path(__file__).resolve().parent / "wrapped-2026.json"

SERIF = ("Georgia,&apos;Iowan Old Style&apos;,&apos;Palatino Linotype&apos;,"
         "&apos;Times New Roman&apos;,serif")
W, H = 1000, 772

THEMES = {
    "light": dict(
        paper="#F5F1E8", inset="#EDE7D9", ink="#1F2420", accent="#1F3147",
        brass="#A8884C", wine="#6B2F33", muted="#7D7566", rule="#CFC6B0",
        pods=["#1F3147", "#5A7088", "#A8884C"],
        ramp=["#E7E1D1", "#C3CCD6", "#93A4B6", "#5A7088", "#1F3147"],
    ),
    "dark": dict(
        paper="#0D1117", inset="#161B22", ink="#E8E3D7", accent="#7FA3CC",
        brass="#C9A75A", wine="#B5737A", muted="#8B949E", rule="#30363D",
        pods=["#7FA3CC", "#4A7F9E", "#C9A75A"],
        ramp=["#161B22", "#20323F", "#2F5165", "#4A7F9E", "#7FA3CC"],
    ),
}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(s, x, y, size, fill, anchor="middle", ls=0, weight=400):
    if ls and anchor == "middle":
        x += ls / 2
    a = (f'<text x="{x}" y="{y}" font-family="{SERIF}" font-size="{size}" '
         f'fill="{fill}" text-anchor="{anchor}" font-weight="{weight}"')
    if ls:
        a += f' letter-spacing="{ls}"'
    return a + f">{esc(s)}</text>"


def box(x, y, w, h, fill="none", stroke=None, sw=1, rx=0):
    a = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"'
    if rx:
        a += f' rx="{rx}"'
    if stroke:
        a += f' stroke="{stroke}" stroke-width="{sw}"'
    return a + "/>"


def line(x1, y1, x2, y2, stroke, sw=1, dash=None, flow=False):
    a = (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" '
         f'stroke-width="{sw}"')
    if dash:
        a += f' stroke-dasharray="{dash}"'
    if flow:
        return a + ('><animate attributeName="stroke-dashoffset" values="16;0" '
                    'dur="2.8s" repeatCount="indefinite"/></line>')
    return a + "/>"


def diamond(cx, cy, r, fill):
    return (f'<polygon points="{cx},{cy - r} {cx + r},{cy} {cx},{cy + r} '
            f'{cx - r},{cy}" fill="{fill}"/>')


def tri(cx, cy, r, fill, down=False):
    pts = (f"{cx - r},{cy - r} {cx + r},{cy - r} {cx},{cy + r}" if down
           else f"{cx - r},{cy - r} {cx + r},{cy} {cx - r},{cy + r}")
    return f'<polygon points="{pts}" fill="{fill}"/>'


def hero(t, d):
    cal = d["calendar"]
    total = sum(c["count"] for c in cal)
    active = sum(1 for c in cal if c["count"] > 0)
    streak = cur = 0
    for c in cal:
        cur = cur + 1 if c["count"] > 0 else 0
        streak = max(streak, cur)

    o = [box(0, 0, W, H, t["paper"])]
    o.append(box(14.5, 14.5, W - 29, H - 29, "none", t["ink"], 1.3))
    o.append(box(22.5, 22.5, W - 45, H - 45, "none", t["rule"], 0.8))
    for cx, cy in ((22.5, 22.5), (W - 22.5, 22.5), (22.5, H - 22.5), (W - 22.5, H - 22.5)):
        o.append(diamond(cx, cy, 3.4, t["brass"]))

    cx = W / 2
    # ---- nameplate ----------------------------------------------------------
    o.append(f'<circle cx="{cx}" cy="80" r="24" fill="none" stroke="{t["brass"]}" '
             f'stroke-width="1.1"/>')
    o.append(text("D", cx, 89, 26, t["accent"]))
    o.append(text("DACHANH", cx, 160, 58, t["accent"], ls=16))
    o.append(line(cx - 140, 184, cx - 14, 184, t["rule"], 1))
    o.append(line(cx + 14, 184, cx + 140, 184, t["rule"], 1))
    o.append(diamond(cx, 184, 4, t["brass"]))
    o.append(text("INFRASTRUCTURE ENGINEER · KUBERNETES · GITOPS · GO",
                  cx, 210, 13, t["muted"], ls=4))

    # ---- cluster topology ---------------------------------------------------
    def plate(x, y, w, h, label, stroke, fill, size=13):
        o.append(box(x, y, w, h, fill, stroke, 1.1, rx=2))
        o.append(text(label.upper(), x + w / 2, y + h / 2 + 4.5, size, t["ink"], ls=3))

    def wire(x1, y1, x2, y2, animated=False):
        o.append(line(x1, y1, x2, y2, t["muted"], 1,
                      dash="4 4" if animated else None, flow=animated))

    o.append(text("CLUSTER TOPOLOGY", cx, 256, 11, t["muted"], ls=5))

    plate(64, 280, 112, 42, "git", t["ink"], t["inset"])
    wire(176, 301, 222, 301, True)
    o.append(tri(230, 301, 5.5, t["muted"]))
    plate(238, 280, 140, 42, "argo cd", t["ink"], t["inset"])
    wire(378, 301, 424, 301, True)
    o.append(tri(432, 301, 5.5, t["muted"]))

    o.append(box(440, 270, 496, 62, t["inset"], t["accent"], 1.3, rx=2))
    o.append(text("CONTROL PLANE", 688, 290, 11, t["accent"], ls=4))
    for bx, label in ((456, "api"), (612, "etcd"), (768, "sched")):
        o.append(box(bx, 298, 152, 24, t["paper"], t["rule"], 1, rx=2))
        o.append(text(label.upper(), bx + 76, 314, 11, t["muted"], ls=3))

    wire(688, 332, 688, 364)
    wire(170, 364, 830, 364)
    for x in (170, 500, 830):
        wire(x, 364, x, 392)
        o.append(tri(x, 399, 5.5, t["muted"], down=True))

    for i, nx in enumerate((64, 390, 716)):
        o.append(box(nx, 406, 220, 104, t["inset"], t["ink"], 1.1, rx=2))
        o.append(text(f"NODE-{i + 1}", nx + 110, 430, 12, t["ink"], ls=4))
        for row in range(2):
            for col in range(3):
                px, py = nx + 22, 444 + row * 30
                px += col * 60
                o.append(box(px, py, 46, 22, t["paper"], t["rule"], 0.9, rx=2))
                o.append(box(px + 8, py + 7, 30, 8,
                             t["pods"][(i + row + col) % 3], rx=1))

    wire(500, 510, 500, 534)
    plate(390, 534, 220, 40, "ingress", t["accent"], t["inset"])
    wire(610, 554, 656, 554, True)
    o.append(tri(664, 554, 5.5, t["muted"]))
    plate(672, 534, 150, 40, "users", t["rule"], t["paper"])

    # ---- the year -----------------------------------------------------------
    o.append(line(64, 606, W - 64, 606, t["rule"], 0.8))
    figures = [(f"{total:,}", "CONTRIBUTIONS"), (f"{streak}", "DAY STREAK"),
               (f"{active}/{len(cal)}", "ACTIVE DAYS"), ("147", "REPOSITORIES")]
    for i, (val, label) in enumerate(figures):
        fx = 64 + (W - 128) * (i + 0.5) / 4
        o.append(text(val, fx, 644, 27, t["accent"]))
        o.append(text(label, fx, 663, 10, t["muted"], ls=3))
        if i:
            o.append(line(fx - (W - 128) / 8, 622, fx - (W - 128) / 8, 668, t["rule"], 0.8))

    # ---- contribution calendar ---------------------------------------------
    cell, pitch = 6, 7.6
    weeks = 1 + sum(1 for i, c in enumerate(cal) if i and c["weekday"] == 0)
    gx, gy = (W - weeks * pitch) / 2, 686
    col = 0
    for i, c in enumerate(cal):
        if i and c["weekday"] == 0:
            col += 1
        n = c["count"]
        k = 0 if n == 0 else 1 if n < 4 else 2 if n < 10 else 3 if n < 20 else 4
        o.append(box(gx + col * pitch, gy + c["weekday"] * pitch, cell, cell,
                     t["ramp"][k], rx=1))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}" role="img" '
            f'aria-label="dachanh, infrastructure engineer">'
            f"<title>dachanh — infrastructure engineer</title>"
            + "".join(o) + "</svg>")


def main():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    ASSETS.mkdir(parents=True, exist_ok=True)
    print("generating:")
    for name, t in THEMES.items():
        out = hero(t, d)
        (ASSETS / f"hero-{name}.svg").write_text(out + "\n", encoding="utf-8")
        print(f"  assets/hero-{name}.svg  {len(out):>7,} bytes")


if __name__ == "__main__":
    main()
