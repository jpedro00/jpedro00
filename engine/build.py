"""Builds the two point-cloud SVGs used by the profile README. Standard library only.

    python engine/build.py hero    words.txt            -> assets-live/hero-{dark,light}.svg
    python engine/build.py year    public contributions -> assets-live/year-{dark,light}.svg + README numbers

Why a cloud can spell two words: a point has an x and a z. Seen from the front only x shows,
seen from the side only z does. Give x a pixel of one word and z a pixel of the next, and a
90 degree turn rewrites the text. While a word is facing you its depth is invisible, so that is
when the following word is loaded, and the loop never has to end.

Why paths and not circles: 1,270 animated circles ran at 21 fps while turning. The same points
grouped by depth into a few morphing paths run at the display's refresh rate.
"""
import collections, datetime, math, pathlib, random, re, sys, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets-live"
USER = "jpedro00"
THEMES = {
    "dark": dict(ink="#f0f3f6", front="#ff6a45", back="#5c93ff", mute="#3a424d"),
    "light": dict(ink="#14181d", front="#e0431c", back="#1f5fe0", mute="#c3cad3"),
}
STEPS = 8  # straight segments per turn


def ease(t):
    return t * t * t * (t * (6 * t - 15) + 10)


def turn():
    """(time, cos, sin, sin 2a) along one eased quarter turn, both ends included."""
    for i in range(STEPS + 1):
        u = i / STEPS
        lo, hi = 0.0, 1.0  # invert the easing, so samples are spread by angle as well as by time
        for _ in range(30):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if ease(mid) < u else (lo, mid)
        t = (u + lo) / 2
        a = math.pi / 2 * ease(t)
        yield t, math.cos(a), math.sin(a), math.sin(2 * a)


def points(pts):
    """Zero-length strokes with round caps: the cheapest way to draw many dots."""
    return "".join(f"M{round(x)} {round(y)}h0" for x, y in pts)


def animate(attr, frames, seconds):
    times = ";".join(f"{t / seconds:.4f}".rstrip("0").rstrip(".") for t, _ in frames)
    values = ";".join(str(v) for _, v in frames)
    return f'<animate attributeName="{attr}" dur="{seconds:g}s" repeatCount="indefinite" keyTimes="{times}" values="{values}"/>'


def svg(size, title, desc, still, moving, scale=1):
    w, h = size
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
<title id="t">{title}</title>
<desc id="d">{desc}</desc>
<style>.still{{display:none}}@media (prefers-reduced-motion:reduce){{.still{{display:inline}}.moving{{display:none}}}}</style>
<g transform="translate({w / 2:g} {h / 2:g}) scale({scale})" fill="none" stroke-linecap="round">
<g class="still">{still}</g>
<g class="moving">
{moving}
</g></g></svg>
"""


def write(name, body):
    OUT.mkdir(exist_ok=True)
    (OUT / name).write_text(body, encoding="utf-8", newline="\n")
    print(f"{name}: {len(body) // 1024} KB")


# ---------------------------------------------------------------- hero

def load_words():
    words = []
    for line in (ROOT / "engine/words.txt").read_text(encoding="utf-8").splitlines():
        if line.startswith("="):
            words.append([])
        elif line:
            words[-1].append(line)
    return words


def hero():
    rnd = random.Random(7)
    words = load_words()
    rows, cols = len(words[0]), len(words[0][0])
    tall = rows - 35  # rows that only the tilde uses
    dots = []
    for y in range(rows):
        lanes = [[x - (cols - 1) / 2 for x, c in enumerate(w[y]) if c == "#"] for w in words]
        n = max(map(len, lanes))
        if not n:
            continue  # the gap between the two lines
        full = []
        for lane in lanes:
            lane = lane or [0]
            pts = lane + [rnd.choice(lane) for _ in range(n - len(lane))]
            rnd.shuffle(pts)
            full.append(pts)
        for xs in zip(*full):
            dots.append((y, xs))

    pitch, dot, hold, spin, layers = 10, 8.7, 3.4, 2.1, 5
    total = 4 * (hold + spin)
    groups = [
        [d for d in dots if d[0] < tall],
        [d for d in dots if tall <= d[0] < tall + 16],
        [d for d in dots if d[0] >= tall + 16],
    ]

    def project(y, a, b, c, s, m):
        depth = b * c - a * s
        p = (1 - .4 * m) / (1 + depth * .0085 * m)
        return (a * c + b * s) * p * pitch, (y - (rows - 1) / 2 - depth * .13 * m) * p * pitch

    def layer(group, index, count, colours, tilde):
        """One path. Its points are re-dealt by depth at the start of every hold, when nobody can tell."""
        d, width, colour, fade = [], [], [], []
        for k in range(4):
            start, nxt = k * (hold + spin), (k + 1) % 4
            deal = sorted(group, key=lambda p: p[1][k] - p[1][nxt])  # far to near, halfway through the turn
            mine = deal[len(deal) * index // count:len(deal) * (index + 1) // count]
            deep = sum(p[1][nxt] - p[1][k] for p in mine) / len(mine) * .707
            near = .6 / (1 + deep * .0085) ** 2 * 1.5
            rest = points(project(y, xs[k], xs[nxt], 1, 0, 0) for y, xs in mine)
            d.append((start, rest)); width.append((start, dot)); colour.append((start, colours[k]))
            fade.append((start, 1 if k == 0 else 0))
            for t, c, s, m in turn():
                at = start + hold + spin * t
                d.append((at, points(project(y, xs[k], xs[nxt], c, s, m) for y, xs in mine)))
                width.append((at, f"{dot * (1 + (near - 1) * m):.2f}"))
            colour += [(start + hold, colours[k]), (start + hold + spin, colours[nxt])]
            fade += [(start + hold, 1 if k == 0 else 0), (start + hold + spin, 1 if nxt == 0 else 0)]
        out = animate("d", d, total) + animate("stroke-width", width, total) + animate("stroke", colour, total)
        if tilde:
            out += animate("opacity", fade, total)
        return f'<path stroke="{colours[0]}" stroke-width="{dot}" d="{d[0][1]}">{out}</path>'

    for theme, c in THEMES.items():
        # FRONT END is one colour, BACK END the other, FULL STACK is one line of each
        up = [c["ink"], c["front"], c["back"], c["front"]]
        low = [c["ink"], c["front"], c["back"], c["back"]]
        moving = [layer(groups[0], 0, 1, up, True)]
        for i in range(layers):
            moving += [layer(groups[1], i, layers, up, False), layer(groups[2], i, layers, low, False)]
        name = {(xs[0] * pitch, (y - (rows - 1) / 2) * pitch) for y, xs in dots}
        still = f'<path stroke="{c["ink"]}" stroke-width="{dot}" d="{points(sorted(name))}"/>'
        write(f"hero-{theme}.svg", svg(
            (846, 440), "João Pedro: front end, back end, full stack",
            f"A cloud of {len(dots)} points spells João Pedro. It turns a quarter and the same points "
            "spell Front End, then Back End, then Full Stack.", still, "\n".join(moving), 1.04))


# ---------------------------------------------------------------- year

def contributions():
    req = urllib.request.Request(f"https://github.com/users/{USER}/contributions", headers={"User-Agent": "profile-readme"})
    page = urllib.request.urlopen(req, timeout=30).read().decode("utf-8")
    days = {i: d for d, i in re.findall(r'data-date="([\d-]+)" id="([\w-]+)"', page)}
    counts = {}
    for cell, n in re.findall(r'<tool-tip[^>]*for="([\w-]+)"[^>]*>\s*([\d,]+|No) contribution', page):
        if cell in days:
            counts[datetime.date.fromisoformat(days[cell])] = 0 if n == "No" else int(n.replace(",", ""))
    if len(counts) < 360 or len(counts) != len(days):
        raise SystemExit(f"GitHub's calendar markup changed: {len(counts)} counts for {len(days)} days. Nothing was written.")
    return dict(sorted(counts.items()))


def year():
    data = contributions()
    first = min(data)
    first -= datetime.timedelta(days=(first.weekday() + 1) % 7)  # calendar weeks start on Sunday
    weeks = collections.Counter()
    for day, n in data.items():
        weeks[(day - first).days // 7] += n
    span = max((d - first).days // 7 for d in data) + 1
    total, active = sum(data.values()), sum(1 for n in data.values() if n)
    peak, best = max(weeks.items(), key=lambda kv: kv[1])

    width, height, row = 816, 236, 28
    step = width / span
    across = 3
    # above 3 columns x 52 rows a single dot stands for several contributions
    per = max(1, math.ceil(best / (across * 52)), math.ceil(total / 2600))
    dx = step / (across + .7)
    dy = min(dx, height / math.ceil(best / per / across))
    empty, dots, filled = [], [], collections.Counter()
    for day, n in data.items():
        w, wd = divmod((day - first).days, 7)
        cx, cy = (w + .5) * step - width / 2, (wd - 3) * row
        if not n:
            empty.append((cx, cx, cy, height / 2))
        for i in range(math.ceil(n / per)):
            slot = filled[w]; filled[w] += 1
            r, a = 1.62 * math.sqrt(i), i * 2.39996
            side = cx + (slot % across - (across - 1) / 2) * dx
            up = height / 2 - 4 - (slot // across) * dy
            dots.append((cx + r * math.cos(a), side, cy + r * math.sin(a), up))

    hold, spin = 4.2, 2.2
    loop = 2 * (hold + spin)

    def place(group, c, s, m):
        """x: calendar column, u: bar column, y: weekday row, h: height in the bar."""
        for x, u, y, h in group:
            p = 1 / (1 + (h * c - y * s) * .0011 * m)
            p *= 1 - .12 * m
            yield (x * (1 - s * s) + u * s * s) * p * 10, (y * c + h * s) * p * 10

    def path(group, dot, front, back):
        there = [(t, points(place(group, c, s, m))) for t, c, s, m in turn()]
        d = [(0, there[0][1])] + [(hold + spin * t, v) for t, v in there]
        d += [(2 * hold + spin + spin * (1 - t), v) for t, v in reversed(there)]
        tint = [(0, front), (hold, front), (hold + spin, back), (2 * hold + spin, back), (loop, front)]
        head = f'<path stroke="{front}" stroke-width="{dot * 10}" d="{there[0][1]}"'
        return head + "/>", head + ">" + animate("d", d, loop) + animate("stroke", tint, loop) + "</path>"

    for theme, c in THEMES.items():
        parts = [path(empty, 2.4, c["mute"], c["mute"]), path(dots, 3.8, c["front"], c["back"])]
        write(f"year-{theme}.svg", svg(
            (846, 270), f"{total} contributions in the last year",
            f"One dot per {'contribution' if per == 1 else f'{per} contributions'}. From the front they sit on their "
            f"calendar day; from the side they stack into weekly totals, peaking at {best}.",
            parts[0][0] + parts[1][0], parts[0][1] + "\n" + parts[1][1], .1))

    begin = first + datetime.timedelta(days=7 * peak)
    unit = "Each dot is one contribution" if per == 1 else f"Each dot is {per} contributions"
    text = (f"{unit}. From the front, the day it happened. From the side, how much that week took. "
            f"**{total:,}** in the last year over **{active}** active days; the tallest week, "
            f"starting {begin:%B} {begin.day}, holds **{best}**.")
    readme = ROOT / "README.md"
    old = readme.read_text(encoding="utf-8")
    new, hits = re.subn(r"(<!-- year:start -->\n).*?(\n<!-- year:end -->)", lambda m: m[1] + text + m[2], old, flags=re.S)
    if hits != 1:
        raise SystemExit("README.md is missing its year:start / year:end markers.")
    readme.write_text(new, encoding="utf-8", newline="\n")
    print(text)


if __name__ == "__main__":
    jobs = {"hero": hero, "year": year}
    for job in sys.argv[1:] or jobs:
        jobs[job]()
