"""The illustrated scenes of the README. Standard library only.

    python engine/scenes.py            -> every scene, dark and light
"""
import math, sys
from build import THEMES, animate, points, svg, write

SANS = "font-family=\"'Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif\""
MONO = "font-family=\"ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',monospace\""
SHADE = {
    "dark": dict(front=("#ff6a45", "#c4482a", "#96341d"), back=("#5c93ff", "#3767cc", "#264a99"),
                 ink=("#f0f3f6", "#b4bcc6", "#878f9a"), mute=("#4a535f", "#363e48", "#282f37"), good="#3fc98a", text2="#9aa4b0"),
    "light": dict(front=("#f0603a", "#c23f1d", "#962e13"), back=("#4a82f5", "#1f5fe0", "#1746a8"),
                  ink=("#39414b", "#232a32", "#14181d"), mute=("#ccd3db", "#adb6c1", "#939daa"), good="#12875a", text2="#59636e"),
}


def text(x, y, s, size, fill, weight=600, font=SANS, extra="", inner=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" stroke="none" {font} {extra}>{s}{inner}</text>'


def move(frames, seconds, kind="translate"):
    times = ";".join(f"{t / seconds:.4f}" for t, _ in frames)
    values = ";".join(v for _, v in frames)
    return (f'<animateTransform attributeName="transform" type="{kind}" dur="{seconds:g}s" repeatCount="indefinite" '
            f'keyTimes="{times}" values="{values}"/>')


def smooth(t):
    t = max(0, min(1, t))
    return t * t * (3 - 2 * t)


# ---------------------------------------------------------------- the platform, taken apart

def platform(theme):
    """Clube da Rifa as physical layers. It opens, a purchase travels through it, it closes."""
    c, s = THEMES[theme], SHADE[theme]
    W, H, T = 200, 100, 18
    loop = 14
    cx = -205

    def slab(u0, u1, v0, v1, shades, h=T):
        p = lambda u, v, z=0: f"{cx + (u - v) * W:.1f},{(u + v - 1) * H - z:.1f}"
        top = f'<polygon fill="{shades[0]}" points="{p(u0, v0, h)} {p(u1, v0, h)} {p(u1, v1, h)} {p(u0, v1, h)}"/>'
        left = f'<polygon fill="{shades[1]}" points="{p(u0, v1, h)} {p(u1, v1, h)} {p(u1, v1)} {p(u0, v1)}"/>'
        right = f'<polygon fill="{shades[2]}" points="{p(u1, v0, h)} {p(u1, v1, h)} {p(u1, v1)} {p(u1, v0)}"/>'
        return left + right + top

    third = [(i / 3 + .012, (i + 1) / 3 - .012) for i in range(3)]
    layers = [  # bottom to top: closed y, open y, drawing, title, detail
        (54, 172, slab(0, 1, 0, 1, s["ink"], 26), "PostgreSQL", "one source of truth"),
        (28, 62, slab(0, .56, 0, 1, s["back"]) + slab(.6, 1, 0, 1, s["back"]), "API + worker", "separate processes, separate failures"),
        (10, -48, slab(0, 1, 0, 1, s["mute"], 8), "Contracts", "checked by SHA-256 on every build"),
        (2, -158, "".join(slab(a, b, 0, 1, s["front"]) for a, b in third), "Three React apps", "storefront, organizer, admin"),
    ]
    steps = [(0, 0), (1.2, 0)] + [(1.2 + 1.6 * i / 10, smooth(i / 10)) for i in range(1, 11)]
    steps += [(11.4, 1)] + [(11.4 + 1.6 * i / 10, 1 - smooth(i / 10)) for i in range(1, 11)] + [(loop, 0)]
    moving, still = "", ""
    for shut, wide, art, title, detail in layers:
        label = text(60, 2, title, 30, c["ink"], 700) + text(60, 30, detail, 20, s["text2"], 400)
        lead = f'<path d="M{cx + W + 8} -6H44" stroke="{c["mute"]}" stroke-width="2"/>'
        fade = animate("opacity", [(0, 0), (2.4, 0), (3, 1), (11.2, 1), (11.6, 0), (loop, 0)], loop)
        shift = move([(t, f"0 {shut + (wide - shut) * k:.1f}") for t, k in steps], loop)
        moving += f'<g>{art}<g opacity="0">{lead}{label}{fade}</g>{shift}</g>'
        still += f'<g transform="translate(0 {wide})">{art}{lead}{label}</g>'
    # the purchase: down from a screen to the database, then across to the worker and back up
    stops = [(3.4, -120, -176), (4.3, -120, -56), (5.2, -120, 48), (6.4, -120, 160), (7.2, -205, 176), (8.4, -205 - 0, 176),
             (9.4, -290, 48), (10.6, -290, -176)]
    for lag in (0, .16, .32):
        path = [(0, "-120 -176")] + [(t + lag, f"{x} {y}") for t, x, y in stops] + [(loop, "-290 -176")]
        show = animate("opacity", [(0, 0), (3.3 + lag, 0), (3.4 + lag, 1), (10.5 + lag, 1), (10.7 + lag, 0), (loop, 0)], loop)
        r = 11 - lag * 18
        moving += f'<g><circle r="{r:.1f}" fill="#fff" stroke="{c["ink"] if theme == "light" else "#0d1117"}" stroke-width="3" opacity="0">{show}</circle>{move(path, loop)}</g>'
    return svg((846, 580), "Clube da Rifa, taken apart",
               "Three React apps sit on a checked contract layer, above the API and worker, above PostgreSQL. The layers separate and a purchase travels through them.",
               still, moving)


# ---------------------------------------------------------------- reading a wallet request

def decode(theme):
    c, s = THEMES[theme], SHADE[theme]
    loop = 11
    rows = [
        ("0x095ea7b3", "Action", "approve spending", c["ink"]),
        ("000000000000007d3e5c0b…91af", "Spender", "0x7d3e…91af", c["ink"]),
        ("ffffffffffffffffffffffffffff", "Amount", "unlimited", c["front"]),
    ]
    moving = still = ""
    for i, (raw, key, val, colour) in enumerate(rows):
        y = -92 + i * 62
        at = 1.6 + i * 1.3
        plain = text(-390, y, key, 26, s["text2"], 400) + text(-240, y, val, 34, colour, 700)
        out = animate("opacity", [(0, 1), (at, 1), (at + .25, 0), (10.6, 0), (loop, 1)], loop)
        into = animate("opacity", [(0, 0), (at + .15, 0), (at + .5, 1), (10.4, 1), (10.7, 0), (loop, 0)], loop)
        moving += text(-390, y, raw, 34, s["text2"], 400, MONO, "", out) + f'<g opacity="0">{plain}{into}</g>'
        still += plain
    def verdict(extra=""):
        return (f'<g {"opacity=" + chr(34) + "0" + chr(34) if extra else ""}><rect x="-390" y="78" width="780" height="72" rx="6" fill="{c["front"]}"/>'
                + text(-366, 124, "High risk: they could move all of this token.", 30, "#fff" if theme == "light" else "#1a0a05", 700) + extra + "</g>")
    moving += verdict(animate("opacity", [(0, 0), (5.7, 0), (5.9, 1), (10.4, 1), (10.7, 0), (loop, 0)], loop))
    beam = [(0, "0 -150"), (1.1, "0 -150"), (5.4, "0 62"), (loop, "0 62")]
    moving += (f'<g><path d="M-400 0H400" stroke="{c["back"]}" stroke-width="4" opacity="0">'
               + animate("opacity", [(0, 0), (1.1, 0), (1.3, 1), (5.2, 1), (5.5, 0), (loop, 0)], loop) + f"</path>{move(beam, loop)}</g>")
    return svg((846, 330), "What a wallet request really says",
               "Raw hexadecimal is scanned line by line and becomes plain language: approve spending, spender, unlimited amount, high risk.",
               still + verdict(), moving)


# ---------------------------------------------------------------- change one, prove the rest

def debug(theme):
    c, s = THEMES[theme], SHADE[theme]
    loop, gap, cols, rows = 12, 20, 40, 9
    bug = (26, 5)
    at = lambda i, j: ((i - (cols - 1) / 2) * gap, (j - (rows - 1) / 2) * gap - 26)
    grid = [at(i, j) for i in range(cols) for j in range(rows) if (i, j) != bug]
    bx, by = at(*bug)
    left, right = at(0, 0)[0] - 14, at(cols - 1, 0)[0] + 14
    find = 1 + 3 * (bug[0] / cols)
    base = f'<path stroke="{c["mute"]}" stroke-width="10" d="{points(grid)}"/>'
    done = f'<path stroke="{s["good"]}" stroke-width="10" d="{points(grid)}"'
    clip = (f'<clipPath id="w"><rect x="{bx}" y="-150" width="0" height="250">'
            + animate("x", [(0, bx), (6.4, bx), (8.6, left), (loop, left)], loop)
            + animate("width", [(0, 0), (6.4, 0), (8.6, right - left), (loop, right - left)], loop) + "</rect></clipPath>")
    wave = f'<g clip-path="url(#w)">{done}>' + animate("opacity", [(0, 1), (11.2, 1), (11.7, 0), (loop, 0)], loop) + "</path></g>"
    size = [(0, 5), (find, 5), (find + .3, 17), (find + .6, 12), (find + .9, 16), (5.4, 13), (5.8, 5), (loop, 5)]
    tint = [(0, c["mute"]), (find, c["mute"]), (find + .1, c["front"]), (5.3, c["front"]), (5.8, s["good"]), (11.2, s["good"]), (11.7, c["mute"]), (loop, c["mute"])]
    spot = f'<circle cx="{bx}" cy="{by}" r="5" fill="{c["mute"]}">{animate("r", size, loop)}{animate("fill", tint, loop)}</circle>'
    stop = f"{bx} 0"
    scan = (f'<g><path d="M0 -122V70" stroke="{c["back"]}" stroke-width="4">'
            + animate("opacity", [(0, 0), (.9, 0), (1, 1), (find + .4, 1), (find + .8, 0), (loop, 0)], loop)
            + f"</path>{move([(0, f'{left} 0'), (1, f'{left} 0'), (find, stop), (loop, stop)], loop)}</g>")
    words = [("Trace the state", -390, "start", 1, find), ("Change one thing", 0, "middle", find, 6.4), ("Prove the rest", 390, "end", 6.4, 11.4)]
    moving = clip + base + wave + spot + scan
    still = base.replace(c["mute"], s["good"]) + f'<circle cx="{bx}" cy="{by}" r="12" fill="{s["good"]}"/>'
    for w, x, anchor, a, b in words:
        e = f'text-anchor="{anchor}"'
        glow = animate("opacity", [(0, .4), (a, .4), (a + .2, 1), (b, 1), (b + .2, .4), (loop, .4)], loop)
        moving += text(x, 116, w, 28, c["ink"], 700, SANS, e + ' opacity=".4"', glow)
        still += text(x, 116, w, 28, c["ink"], 700, SANS, e)
    return svg((846, 280), "Trace the state, change one thing, prove the rest",
               "A scan crosses a field of dots, finds the single broken one, fixes only that dot, and then every other dot is verified.", still, moving)


# ---------------------------------------------------------------- tools in orbit

def orbit(theme):
    c, s = THEMES[theme], SHADE[theme]
    loop, frames = 30, 30
    tools = [("React", 0), ("PostgreSQL", 1), ("TypeScript", 0), ("Node.js", 1), ("Next.js", 0), ("Express", 1), ("Supabase", 1),
             ("CSS", 0), ("REST APIs", 1), ("Three.js", 0), ("Webhooks", 1), ("GSAP", 0), ("Neon", 1), ("Vite", 0), ("Render", 1), ("Vercel", 0)]
    R, squash = 200, 1.45

    def spin(px, py, pz):
        tilt = .32
        y = py * math.cos(tilt) - pz * math.sin(tilt)
        z = py * math.sin(tilt) + pz * math.cos(tilt)
        p = 1 / (1 - z / R * .28)  # z towards the viewer
        return px * squash * p, y * p, z / R

    # a dotted globe: every ring turns by exactly one gap per beat, so a tiny loop looks endless
    n, beat = 30, loop / 30
    shots = []
    for f in range(5):
        pts = []
        for lat in range(-75, 76, 15):
            r, y = R * math.cos(math.radians(lat)), R * math.sin(math.radians(lat))
            for k in range(n):
                a = 2 * math.pi * (k + f / 4) / n
                X, Y, _ = spin(r * math.sin(a), y, r * math.cos(a))
                pts.append((X, Y))
        shots.append((beat * f / 4, points(pts)))
    head = f'<path stroke="{c["mute"]}" stroke-width="4.6" d="{shots[0][1]}"'
    moving, still = head + ">" + animate("d", shots, beat) + "</path>", head + "/>"
    for i, (name, side) in enumerate(tools):
        y = (i + .5) / len(tools) * 2 - 1
        r, a0 = math.sqrt(1 - y * y), i * 2.39996
        pos, size, fade = [], [], []
        for f in range(frames + 1):
            a = a0 + 2 * math.pi * f / frames
            X, Y, z = spin(R * r * math.sin(a), R * y, R * r * math.cos(a))
            t = loop * f / frames
            pos.append((t, f"{X:.0f} {Y:.0f}"))
            size.append((t, f"{.72 + .42 * (z + 1) / 2:.3f}"))
            fade.append((t, f"{.16 + .84 * smooth((z + .55) / 1.1):.2f}"))
        word = text(0, 10, name, 32, c["back"] if side else c["front"], 700, SANS, 'text-anchor="middle"')
        moving += f'<g opacity="{fade[0][1]}">{animate("opacity", fade, loop)}{move(pos, loop)}<g>{move(size, loop, "scale")}{word}</g></g>'
        still += f'<g opacity="{fade[0][1]}" transform="translate({pos[0][1]}) scale({size[0][1]})">{word}</g>'
    return svg((846, 500), "Tools in orbit", "A dotted globe turns with sixteen tools around it: " + ", ".join(t for t, _ in tools) + ".", still, moving)


SCENES = dict(platform=platform, decode=decode, debug=debug, orbit=orbit)
if __name__ == "__main__":
    for name in sys.argv[1:] or SCENES:
        for theme in THEMES:
            write(f"{name}-{theme}.svg", SCENES[name](theme))
