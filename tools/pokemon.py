#!/usr/bin/env python3
"""Render an evolving Pokémon plate from the real contribution calendar.

Two public sources, no API key and no third-party server:

  * github.com/users/<login>/contributions — the calendar GitHub already
    serves to anyone; counts are read from its tooltips.
  * raw.githubusercontent.com/PokeAPI/sprites — the sprite, base64-embedded
    into the SVG, because GitHub proxies README images and will not let an
    image fetch anything over the network.

The sprites are Nintendo / Game Freak artwork, reproduced here the way every
fan project does. If that ever becomes a problem, swap EVOLUTION_LINE for
drawings of your own; nothing else has to change.

    python3 tools/pokemon.py
"""
import base64
import hashlib
import json
import os
import pathlib
import sys
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ghdata

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
USER = "dachanh"

# species id, display name, typing, contributions needed to reach this stage
EVOLUTION_LINE = [
    (81, "Magnemite", "ELECTRIC / STEEL", 0),
    (82, "Magneton", "ELECTRIC / STEEL", 1500),
    (462, "Magnezone", "ELECTRIC / STEEL", 4000),
]
SHINY_ODDS = 8192          # one roll per 10 contributions, as the games do

SERIF = ("Georgia,&apos;Iowan Old Style&apos;,&apos;Palatino Linotype&apos;,"
         "&apos;Times New Roman&apos;,serif")
W, H = 1000, 324

THEMES = {
    "light": dict(paper="#F5F1E8", inset="#EDE7D9", ink="#1F2420", accent="#1F3147",
                  brass="#A8884C", muted="#7D7566", rule="#CFC6B0"),
    "dark": dict(paper="#0D1117", inset="#161B22", ink="#E8E3D7", accent="#7FA3CC",
                 brass="#C9A75A", muted="#8B949E", rule="#30363D"),
}


def get(url, binary=False, token=None):
    req = urllib.request.Request(url, headers={"User-Agent": "profile-readme-generator"})
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as r:
        raw = r.read()
    return raw if binary else raw.decode("utf-8")


def is_shiny(user_id, species_id, total):
    """Deterministic: one roll per 10 contributions, kept for good once hit."""
    for roll in range(total // 10 + 1):
        seed = f"{user_id}:{species_id}:{roll}".encode()
        if int.from_bytes(hashlib.sha256(seed).digest()[:4], "big") % SHINY_ODDS == 0:
            return True
    return False


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(s, x, y, size, fill, anchor="start", ls=0):
    if ls and anchor == "middle":
        x += ls / 2
    a = (f'<text x="{x}" y="{y}" font-family="{SERIF}" font-size="{size}" '
         f'fill="{fill}" text-anchor="{anchor}"')
    if ls:
        a += f' letter-spacing="{ls}"'
    return a + f">{esc(s)}</text>"


def box(x, y, w, h, fill="none", stroke=None, sw=1, rx=0, op=None):
    a = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"'
    if rx:
        a += f' rx="{rx}"'
    if op is not None:
        a += f' opacity="{op}"'
    if stroke:
        a += f' stroke="{stroke}" stroke-width="{sw}"'
    return a + "/>"


def sprite(png, x, y, size, op=None):
    b64 = base64.b64encode(png).decode()
    o = "" if op is None else f' opacity="{op}"'
    return (f'<image x="{x}" y="{y}" width="{size}" height="{size}"{o} '
            f'style="image-rendering:pixelated;image-rendering:crisp-edges" '
            f'href="data:image/png;base64,{b64}"/>')


def diamond(cx, cy, r, fill):
    return (f'<polygon points="{cx},{cy - r} {cx + r},{cy} {cx},{cy + r} '
            f'{cx - r},{cy}" fill="{fill}"/>')


def plate(t, stage, total, shiny, pngs):
    sid, name, typing, _ = EVOLUTION_LINE[stage]
    last = stage == len(EVOLUTION_LINE) - 1
    o = [box(0, 0, W, H, t["paper"])]
    o.append(box(14.5, 14.5, W - 29, H - 29, "none", t["ink"], 1.3))
    o.append(box(22.5, 22.5, W - 45, H - 45, "none", t["rule"], 0.8))
    for cx, cy in ((22.5, 22.5), (W - 22.5, 22.5), (22.5, H - 22.5), (W - 22.5, H - 22.5)):
        o.append(diamond(cx, cy, 3.4, t["brass"]))

    # specimen box
    o.append(box(56, 62, 200, 200, t["inset"], t["rule"], 1, rx=2))
    o.append(sprite(pngs[stage], 76, 82, 160))

    # identification
    o.append(text(name.upper(), 296, 124, 38, t["accent"], ls=7))
    o.append(text(f"No. {sid:03d}  ·  {typing}", 296, 150, 12, t["muted"], ls=3))
    if shiny:
        o.append(box(296, 166, 74, 20, "none", t["brass"], 1, rx=2))
        o.append(text("SHINY", 333, 180, 11, t["brass"], anchor="middle", ls=3))

    # progress toward the next form
    bx, bw, by = 296, 400, 212
    if last:
        pct, caption = 1.0, "FULLY EVOLVED"
    else:
        need = EVOLUTION_LINE[stage + 1][3]
        base = EVOLUTION_LINE[stage][3]
        pct = max(0.0, min(1.0, (total - base) / (need - base)))
        caption = f"{need - total:,} TO {EVOLUTION_LINE[stage + 1][1].upper()}"
    o.append(text(f"{total:,} CONTRIBUTIONS", bx, by - 10, 12, t["muted"], ls=3))
    o.append(text(caption, bx + bw, by - 10, 12, t["brass"], anchor="end", ls=3))
    o.append(box(bx, by, bw, 7, t["inset"], t["rule"], 0.8, rx=3.5))
    o.append(box(bx, by, max(7, bw * pct), 7, t["accent"], rx=3.5))
    o.append(text("Stage %d of %d · the rolling year, as GitHub counts it"
                  % (stage + 1, len(EVOLUTION_LINE)), bx, by + 30, 13, t["muted"]))

    # the line itself
    o.append(text("EVOLUTION LINE", 944, 78, 10, t["muted"], anchor="end", ls=3))
    for i, png in enumerate(pngs):
        x = 756 + i * 64
        reached = i <= stage
        o.append(box(x, 92, 60, 60, t["inset"] if reached else "none",
                     t["accent"] if i == stage else t["rule"], 1.1, rx=2))
        o.append(sprite(png, x + 6, 98, 48, op=None if reached else 0.22))
        if i < len(pngs) - 1:
            o.append(text("›", x + 62, 128, 15, t["rule"], anchor="middle"))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
            f'viewBox="0 0 {W} {H}" role="img" aria-label="{name}, stage '
            f'{stage + 1} of {len(EVOLUTION_LINE)}"><title>{name}</title>'
            + "".join(o) + "</svg>")


def main():
    token = os.environ.get("GITHUB_TOKEN")
    summary = ghdata.summarise(ghdata.fetch(USER))
    total, days = summary["total"], summary["span"]
    user_id = json.loads(get(f"https://api.github.com/users/{USER}", token=token))["id"]

    stage = 0
    for i, (_, _, _, need) in enumerate(EVOLUTION_LINE):
        if total >= need:
            stage = i
    sid = EVOLUTION_LINE[stage][0]
    shiny = is_shiny(user_id, sid, total)

    folder = "shiny/" if shiny else ""
    pngs = [get(f"https://raw.githubusercontent.com/PokeAPI/sprites/master/"
                f"sprites/pokemon/{folder}{s[0]}.png", binary=True)
            for s in EVOLUTION_LINE]

    ASSETS.mkdir(parents=True, exist_ok=True)
    print(f"{total:,} contributions over {days} days -> "
          f"{EVOLUTION_LINE[stage][1]}{' (shiny)' if shiny else ''}")
    for variant, t in THEMES.items():
        out = plate(t, stage, total, shiny, pngs)
        (ASSETS / f"pokemon-{variant}.svg").write_text(out + "\n", encoding="utf-8")
        print(f"  assets/pokemon-{variant}.svg  {len(out):>7,} bytes")


if __name__ == "__main__":
    main()
