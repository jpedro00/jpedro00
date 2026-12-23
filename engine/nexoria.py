"""The NEXORIA pieces. The valley needs a checkout of the game (its sprites) and Pillow:

    python engine/nexoria.py valley path/to/NEXORIA
    python engine/nexoria.py mind   path/to/NEXORIA
    python engine/nexoria.py score  waveforms.json
"""
import base64, io, json, math, pathlib, random, sys
from build import THEMES, animate, write
from scenes import MONO, SANS, move, text

S = 2  # one game pixel is two units here
CREAM, GOLD, BROWN, EDGE = "#fff3cf", "#ffcf70", "#35211a", "#8a5a34"
LETTERS = {
    "N": "10001 11001 11101 10111 10011 10001 10001", "E": "11111 10000 10000 11110 10000 10000 11111",
    "X": "10001 10001 01010 00100 01010 10001 10001", "O": "01110 10001 10001 10001 10001 10001 01110",
    "R": "11110 10001 10001 11110 10100 10010 10001", "I": "11111 00100 00100 00100 00100 00100 11111",
    "A": "01110 10001 10001 11111 10001 10001 10001",
}


def data(im, **kw):
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True, **kw)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


class Art:
    """Loads game sprites once and hands out <use> references."""

    def __init__(self, game):
        from PIL import Image
        self.Image, self.root, self.defs, self.size = Image, pathlib.Path(game) / "apps/client-godot/art", {}, {}

    def open(self, name):
        return self.Image.open(self.root / f"{name}.png").convert("RGBA")

    def use(self, name, x=0, y=0, extra=""):
        """x is the centre and y the feet, in game pixels."""
        key = name.replace("/", "_")
        if key not in self.defs:
            im = self.open(name)
            self.size[key] = im.size
            self.defs[key] = f'<image id="{key}" width="{im.width * S}" height="{im.height * S}" href="{data(im)}"/>'
        w, h = self.size[key]
        return f'<use href="#{key}" x="{(x - w / 2) * S:g}" y="{(y - h) * S:g}" {extra}/>'


def window(a, b, loop, fade=.3, peak=1):
    """Opacity frames: visible from a to b."""
    frames = [(0, 0)] if a > 0 else [(0, peak)]
    if a > 0:
        frames += [(a, 0), (min(a + fade, b), peak)]
    frames += [(b - fade, peak), (b, 0), (loop, 0)] if b < loop else [(loop, peak)]
    return animate("opacity", frames, loop)


def logo(cell, y0, loop=None):
    """The word in blocks. With a loop, letters rise from below one by one, as in the trailer."""
    rows = ["#fffbe8", "#fff3cf", "#ffe9b0", "#ffdc8c", "#ffcf70", "#ffbe55", "#f5a83f"]
    width = 7 * 6 * cell - cell
    out = ""
    for i, ch in enumerate("NEXORIA"):
        x0 = 423 - width / 2 + i * 6 * cell
        body = ""
        for dy, colour in ((cell * .55, "#4a2140"), (0, None)):
            for r, bits in enumerate(LETTERS[ch].split()):
                for run in range(5):
                    if bits[run] == "1":
                        body += f'<rect x="{x0 + run * cell:g}" y="{y0 + r * cell + dy:g}" width="{cell + .6:g}" height="{cell + .6:g}" fill="{colour or rows[r]}"/>'
        rise = move([(0, "0 260"), (.2 + i * .13, "0 260"), (.75 + i * .13, "0 -14"), (.95 + i * .13, "0 0"), (loop, "0 0")], loop) if loop else ""
        out += f"<g>{body}{rise}</g>"
    return out


# ---------------------------------------------------------------- the valley, from a cabin to the Moon

def valley(game):
    from PIL import ImageDraw
    art, rnd, loop = Art(game), random.Random(4), 44
    ground = art.open("vale").crop((560, 180, 983, 440))
    for name, x, y in [("tree5", 18, 62), ("tree0", 62, 48), ("tree2", 108, 58), ("bioma/ipe_amarelo", 152, 44), ("tree4", 200, 56),
                       ("tree1", 246, 50), ("berry", 84, 74), ("stone", 176, 70), ("bush", 226, 78), ("reed", 292, 118), ("reed", 270, 196),
                       ("tree3", 8, 168), ("mushroom", 38, 176), ("bioma/ipe_rosa", 4, 262), ("bush", 62, 254), ("stone", 246, 246),
                       ("flower", 100, 200), ("flower", 215, 176), ("fern", 74, 236)]:
        im = art.open(name)
        shade = art.Image.new("RGBA", ground.size)
        ImageDraw.Draw(shade).ellipse((x - im.width * .36, y - 5, x + im.width * .36, y + 4), fill=(10, 40, 30, 110))
        ground = art.Image.alpha_composite(ground, shade)
        ground.paste(im, (x - im.width // 2, y - im.height), im)
    back = data(ground.convert("RGB").quantize(96, dither=0))

    def bob(inner, a=0):
        return f'<g>{inner}<animateTransform attributeName="transform" type="translate" dur=".46s" begin="-{a}s" calcMode="discrete" repeatCount="indefinite" values="0 0;0 -4"/></g>'

    def actor(name, stops, phase=0, hidden=None):
        frames = [(t, f"{x * S:g} {y * S:g}") for t, x, y in stops]
        fade = window(*hidden, loop, .4) if hidden else ""
        return f"<g{' opacity=' + chr(34) + '0' + chr(34) if hidden else ''}>{fade}{bob(art.use(name), phase)}{move(frames, loop)}</g>"

    def panel(x, y, title, plan, a, b, part=.6, w=236):
        bar = (f'<rect x="{x + 14}" y="{y + 57}" width="{w - 28}" height="6" fill="#1d110c"/><rect x="{x + 14}" y="{y + 57}" width="{(w - 28) * part:g}" height="6" fill="{GOLD}">'
               + animate("width", [(0, 0), (a, 0), (b, (w - 28) * part), (loop, (w - 28) * part)], loop) + "</rect>")
        return (f'<g opacity="0">{window(a, b, loop)}<rect x="{x}" y="{y}" width="{w}" height="72" fill="{BROWN}" stroke="{EDGE}" stroke-width="3"/>'
                + text(x + w / 2, y + 25, title, 19, CREAM, 600, SANS, 'text-anchor="middle"')
                + text(x + w / 2, y + 47, "→ " + plan, 17, GOLD, 600, SANS, 'text-anchor="middle"') + bar + "</g>")

    def built(name, x, y, at, until=loop):
        """Drops in with a small bounce and stays."""
        drop = move([(0, "0 -26"), (at, "0 -26"), (at + .22, "0 4"), (at + .36, "0 0"), (loop, "0 0")], loop)
        dust = "".join(f'<circle cx="{(x + dx) * S}" cy="{(y - 2) * S}" r="0" fill="#e8d9a8">{animate("r", [(0, 0), (at + .2, 0), (at + .45, 9), (at + .9, 0), (loop, 0)], loop)}</circle>' for dx in (-26, -10, 8, 24))
        return f'<g opacity="0">{window(at, until, loop, .12)}<g>{art.use(name, x, y)}{drop}</g></g>{dust}'

    fire = f'<g opacity="0">{window(14.5, loop, loop)}<g>{art.use("campfire", 158, 172)}</g><ellipse cx="316" cy="330" rx="26" ry="16" fill="#ffd56b" opacity=".35">{animate("opacity", [(0, .2), (.3, .45), (.5, .25), (.8, .5), (1, .2)], 1)}</ellipse></g>'

    launch, away = 36.2, 39.6
    rise = [(0, 0), (launch, 0)] + [(launch + (away - launch) * k / 10, -560 * (k / 10) ** 2.4) for k in range(1, 11)] + [(loop, -560)]
    flame = "".join(f'<ellipse cx="0" cy="{8 + i * 12}" rx="{15 - i * 3}" ry="{16 - i * 2}" fill="{c}"/>' for i, c in enumerate(["#ff7a2e", "#ffb545", "#fff0b0"]))
    rocket = (f'<g opacity="0">{window(33.6, away, loop, .15)}<g><g transform="translate(412 432)"><g opacity="0">{window(launch - .5, away, loop, .1)}{flame}</g></g>'
              f'{art.use("inv_foguete", 206, 216)}{move([(t, f"0 {y:.0f}") for t, y in rise], loop)}</g></g>')
    smoke = "".join(
        f'<circle cx="{412 + rnd.randint(-20, 20)}" cy="440" r="0" fill="#eef0ea" opacity=".85">{animate("r", [(0, 0), (launch + i * .07, 0), (launch + 1 + i * .07, rnd.randint(16, 34)), (launch + 3.2, 0), (loop, 0)], loop)}'
        f'{animate("cx", [(0, 412), (launch, 412), (launch + 2.6, 412 + rnd.randint(-190, 190)), (loop, 412)], loop)}</circle>' for i in range(14))

    # people: a day of errands, a night of fear, then work
    people = [
        actor("models/m1", [(0, 120, 150), (4.8, 120, 150), (8.2, 272, 150), (11, 272, 150), (13.5, 190, 178), (20.4, 190, 178), (22.4, 250, 238), (26, 250, 238), (28.5, 150, 200), (loop, 150, 200)], 0),
        actor("models/h4", [(0, 70, 205), (6, 70, 205), (11.6, 92, 160), (20.8, 92, 160), (23, 236, 226), (26.4, 236, 226), (29, 96, 205), (loop, 96, 205)], .2),
        actor("models/m3", [(0, 200, 120), (5, 200, 120), (12, 214, 200), (20, 214, 200), (22, 262, 226), (26, 262, 226), (29, 176, 128), (loop, 176, 128)], .1),
        actor("models/h2", [(0, 160, 215), (7, 160, 215), (13, 132, 182), (20.2, 132, 182), (22.6, 224, 240), (26, 224, 240), (28.6, 58, 214), (loop, 58, 214)], .3),
        actor("animal3", [(0, 40, 226), (10, 150, 236), (18, 30, 222), (loop, 60, 230)], .15),
        actor("animal0", [(0, 236, 96), (12, 252, 104), (26, 252, 104), (31, 262, 168), (loop, 262, 168)], .25),
    ]
    wolf = actor("animal1", [(0, -30, 200), (19.8, -30, 200), (22.4, 120, 214), (23.4, 128, 200), (25.6, -40, 190), (loop, -40, 190)], .1, (19.6, 25.8))
    alarm = "".join(f'<g opacity="0">{window(a, a + 1.1, loop, .1)}{text(x, y, "!", 40, "#ff6a45", 800, SANS, chr(39).join(["text-anchor=", "middle", ""]))}</g>' for x, y, a in [(380, 288, 20.2), (186, 252, 20.5), (264, 296, 20.3)])

    dark = [(0, .62), (3.6, .62), (4.6, 0), (18.4, 0), (19.6, .56), (25.4, .56), (26.6, 0), (39.4, 0), (40.6, .93), (43.4, .93), (loop, .62)]
    night = f'<rect width="846" height="520" fill="#0a0f2c" opacity=".62">{animate("opacity", dark, loop)}</rect>'
    glow = f'<circle cx="316" cy="326" r="120" fill="url(#lamp)" opacity="0">{window(19, 26, loop)}</circle>'
    stars = "".join(f'<rect x="{rnd.randint(10, 830)}" y="{rnd.randint(10, 500)}" width="{(n := rnd.choice((2, 3, 4)))}" height="{n}" fill="#fff"/>' for _ in range(70))
    moon = (f'<g opacity="0">{window(40.4, 43.8, loop, .5)}{stars}<g transform="translate(423 285) scale(2.1)">{art.use("inv_base_lunar", 0, 28)}</g></g>')
    title = (f'<g>{window(0, 4.4, loop, .5)}{logo(15, 150, loop)}<g opacity="0">{window(1.6, 4.4, loop, .5)}'
             + text(423, 318, "A game by TironiTech", 27, CREAM, 600, SANS, 'text-anchor="middle"') + "</g></g>")

    chapters = [(0, 4.5, "The valley never stops"), (4.6, 11.4, "They get thirsty"), (11.5, 18.9, "They make their own plans"), (19, 26.2, "They fear the wolf"),
                (26.3, 33.2, "They build"), (33.3, 39.8, "They aim higher"), (39.9, 44, "From a cabin to the Moon")]
    caption = "".join(f'<g opacity="0">{window(a, b, loop, .25)}{text(423, 573, w, 33, CREAM, 700, SANS, "text-anchor=" + chr(34) + "middle" + chr(34))}</g>' for a, b, w in chapters)
    ticks = "".join(f'<rect x="{40 + a / loop * 766:.0f}" y="528" width="{(b - a) / loop * 766 - 4:.0f}" height="5" fill="#5a3a26"/><rect x="{40 + a / loop * 766:.0f}" y="528" width="0" height="5" fill="{GOLD}">'
                    + animate("width", [(0, 0), (a, 0), (b - .05, (b - a) / loop * 766 - 4), (loop, (b - a) / loop * 766 - 4)], loop) + "</rect>" for a, b, _ in chapters)

    town = [built("hut", 108, 142, 16.6, 27), fire, built("house", 108, 146, 27.2), built("inv_moinho", 232, 112, 28.4), built("shop", 36, 132, 29.6),
            built("inv_fabrica", 44, 206, 30.8), built("inv_laboratorio", 172, 106, 32), built("inv_plataforma", 206, 236, 33.2)]
    panels = [panel(478, 178, "Thirst 59%", "Drink at the river", 6.4, 11.2, .9), panel(60, 150, "Raising a shelter", "Cabin", 12.4, 17, 1),
              panel(438, 150, "Remembering", "The wolf came at night", 22.8, 26, .8, 262), panel(478, 150, "Building a rocket", "Leave the planet", 33.8, 36.4, 1)]
    still = f'{art.use("house", 108, 146)}{art.use("inv_moinho", 232, 112)}{art.use("models/m1", 190, 178)}{art.use("models/h4", 120, 200)}{logo(13, 30)}{text(423, 573, "The valley never stops", 33, CREAM, 700, SANS, "text-anchor=" + chr(34) + "middle" + chr(34))}'
    write("nexoria.svg", f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 846 600" role="img" aria-labelledby="t d">
<title id="t">NEXORIA: the valley never stops</title>
<desc id="d">In a pixel-art valley, villagers drink at the river, raise a cabin, flee a wolf at night, build a town and launch a rocket to a base on the Moon.</desc>
<style>image{{image-rendering:pixelated}}.still{{display:none}}@media (prefers-reduced-motion:reduce){{.still{{display:inline}}.moving{{display:none}}}}</style>
<defs><clipPath id="c"><rect width="846" height="600" rx="8"/></clipPath><clipPath id="v"><rect width="846" height="520"/></clipPath>
<radialGradient id="lamp"><stop stop-color="#ffc861" stop-opacity=".5"/><stop offset="1" stop-color="#ffc861" stop-opacity="0"/></radialGradient>
{''.join(art.defs.values())}</defs>
<g clip-path="url(#c)"><rect width="846" height="600" fill="#22130e"/><image width="846" height="520" href="{back}"/>
<g class="still">{still}</g><g class="moving"><g clip-path="url(#v)">{"".join(town) + smoke + rocket + "".join(people) + night + glow + wolf + alarm + "".join(panels) + moon + title}</g>{ticks}{caption}</g></g></svg>
""")


# ---------------------------------------------------------------- nine wants, one decision

WANTS = ["Stay home", "Fish", "Explore", "Mine", "Hunt", "Gather wood", "Build", "Meet someone", "Rest"]
MINDS = [  # sprite, who, example scores, reason (translated from cognition.rs)
    ("models/m1", "Curious and brave", [6, 9, 27, 12, 8, 10, 14, 13, 5], "I want to see what is out there"),
    ("models/h4", "Ambitious", [2, 7, 11, 19, 9, 16, 28, 8, 4], "I want to raise something of my own"),
    ("models/m3", "Warm and sociable", [10, 12, 8, 4, 2, 9, 13, 26, 11], "I want to be with someone from the valley"),
]


def mind(game):
    for theme in THEMES:
        c, art = THEMES[theme], Art(game)
        muted = "#9aa4b0" if theme == "dark" else "#59636e"
        turn_, loop = 5.5, 16.5
        x0, full, top, step = 250, 540, 118, 40
        moving = still = ""
        order = [max(range(9), key=lambda i: m[2][i]) for m in MINDS]
        for i, want in enumerate(WANTS):
            y = top + i * step
            label = text(x0 - 16, y + 21, want, 23, c["ink"], 600, SANS, 'text-anchor="end"')
            frames, tint = [(0, 14)], [(0, c["mute"])]
            for k, (_, _, score, _) in enumerate(MINDS):
                t, goal = k * turn_, score[i] / 30 * full
                wobble = random.Random(i * 7 + k)
                frames += [(t + .5, 14), (t + 1.1, goal * wobble.uniform(.5, 1.2)), (t + 1.7, goal * wobble.uniform(.6, 1.15)), (t + 2.4, goal), (t + 5, goal), (t + 5.4, 14)]
                win = c["front"] if order[k] == i else c["mute"]
                tint += [(t + 2.4, c["mute"]), (t + 2.6, win), (t + 5, win), (t + 5.3, c["mute"])]
            frames.append((loop, 14)); tint.append((loop, c["mute"]))
            moving += label + f'<rect x="{x0}" y="{y}" width="14" height="28" fill="{c["mute"]}">{animate("width", [(t, f"{v:.0f}") for t, v in frames], loop)}{animate("fill", tint, loop)}</rect>'
            v = MINDS[0][2][i] / 30 * full
            still += label + f'<rect x="{x0}" y="{y}" width="{v:.0f}" height="28" fill="{c["front"] if order[0] == i else c["mute"]}"/>'
        for k, (sprite, who, _, why) in enumerate(MINDS):
            a, b = k * turn_, (k + 1) * turn_
            head = f'<g transform="translate(66 88) scale(1.35)">{art.use(sprite, 0, 0)}</g>' + text(120, 44, who, 31, c["ink"], 700)
            say = text(120, 78, f"“{why}”", 25, c["front"], 600)
            moving += f'<g opacity="{0 if k else 1}">{window(a, b, loop, .3)}{head}<g opacity="0">{window(a + 2.5, b, loop, .2)}{say}</g></g>'
            still += head + say if not k else ""
        write(f"mind-{theme}.svg", f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 846 490" role="img" aria-labelledby="t d">
<title id="t">Nine wants, one decision</title>
<desc id="d">Three villagers decide in turn. Bars for {", ".join(WANTS).lower()} compete until one wins: explore for the curious one, build for the ambitious one, meet someone for the sociable one.</desc>
<style>image{{image-rendering:pixelated}}.still{{display:none}}@media (prefers-reduced-motion:reduce){{.still{{display:inline}}.moving{{display:none}}}}</style>
<defs>{''.join(art.defs.values())}</defs><g class="still">{still}</g><g class="moving">{moving}</g></svg>
""")


# ---------------------------------------------------------------- the soundtrack, drawn from the audio itself

def score(path):
    tracks = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    for theme in THEMES:
        c = THEMES[theme]
        tone = ["#f2c14e", "#7fd0ea", "#ff9a66"] if theme == "dark" else ["#a87400", "#1f7f9f", "#c4501c"]
        muted = "#9aa4b0" if theme == "dark" else "#59636e"
        loop, each, moving, still, clips = 33, 11, "", "", ""
        for k, tr in enumerate(tracks):
            y, n = 92 + k * 122, len(tr["wave"])
            gap = 806 / n
            d = "".join(f"M{20 + (i + .5) * gap:.1f} {y - max(1.5, v * 34):.1f}V{y + max(1.5, v * 34):.1f}" for i, v in enumerate(tr["wave"]))
            line = f'stroke-width="{gap * .56:.1f}" stroke-linecap="round" d="{d}"'
            head = text(20, y - 46, tr["title"], 27, c["ink"], 700) + text(826, y - 46, tr["place"], 21, muted, 400, SANS, 'text-anchor="end"')
            a, b = k * each, (k + 1) * each
            frames = [(0, 0)] + ([(a, 0)] if a else []) + [(b - .3, 846), (loop, 846)]
            clips += f'<clipPath id="p{k}"><rect y="{y - 40}" width="0" height="80">{animate("width", frames, loop)}</rect></clipPath>'
            moving += head + f'<path stroke="{c["mute"]}" {line}/><path stroke="{tone[k]}" clip-path="url(#p{k})" {line}/>'
            still += head + f'<path stroke="{tone[k]}" {line}/>'
        write(f"score-{theme}.svg", f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 846 390" role="img" aria-labelledby="t d">
<title id="t">Three tracks from the NEXORIA soundtrack</title>
<desc id="d">Waveforms of {", ".join(t["title"] for t in tracks)}, drawn from the recordings, with a playhead crossing each one.</desc>
<style>.still{{display:none}}@media (prefers-reduced-motion:reduce){{.still{{display:inline}}.moving{{display:none}}}}</style>
<defs>{clips}</defs><g fill="none"><g class="still">{still}</g><g class="moving">{moving}</g></g></svg>
""")


if __name__ == "__main__":
    dict(valley=valley, mind=mind, score=score)[sys.argv[1]](sys.argv[2])
