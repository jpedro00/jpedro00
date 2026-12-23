"""When the commits happen: a 24-hour dial with one dot per commit, from engine/commits.json."""
import json, math, pathlib
from build import THEMES, animate, points, write
from scenes import SANS, move, text


def clock():
    hours = json.loads((pathlib.Path(__file__).parent / "commits.json").read_text(encoding="utf-8"))["hours"]
    total, beat = sum(hours), .75
    loop = 24 * beat
    for theme, c in THEMES.items():
        muted = "#9aa4b0" if theme == "dark" else "#59636e"
        moving = still = ""
        for h, n in enumerate(hours):
            mid = math.radians(h * 15 - 90)
            pts = []
            for i in range(n):
                ring, side = divmod(i, 2)
                rad = 100 + ring * 12
                a = mid + (side - .5) * 12 / rad * (1 if n > 1 else 0)
                pts.append((rad * math.cos(a) * 10, rad * math.sin(a) * 10))
            tone = c["front"] if 6 <= h < 18 else c["back"]
            shape = f'stroke-width="94" d="{points(pts) or "M0 0"}"'
            t = h * beat
            glow = [(0, .28)] + ([(t, .28)] if t else []) + [(t + .12, 1), (t + 2.2, 1), (t + 5, .28)]
            if t + 5 >= loop:  # the light carries over midnight
                left = t + 5 - loop
                at = lambda x: 1 if x < t + 2.2 else 1 - .72 * (x - t - 2.2) / 2.8
                glow = [(0, f"{at(loop):.2f}"), (left, .28), (t, .28), (t + .12, 1)] + ([(t + 2.2, 1)] if t + 2.2 < loop else []) + [(loop, f"{at(loop):.2f}")]
            else:
                glow.append((loop, .28))
            moving += f'<path stroke="{tone}" {shape}>{animate("opacity", glow, loop)}</path>'
            still += f'<path stroke="{tone}" {shape}/>'
        marks = "".join(text(round(x), round(y) + 8, w, 24, muted, 600, SANS, 'text-anchor="middle"')
                        for x, y, w in ((0, -178, "midnight"), (0, 206, "noon"), (178, 0, "6 am"), (-190, 0, "6 pm")))
        hand = (f'<g><path d="M0 -78V-86" stroke="{c["ink"]}" stroke-width="6"/><animateTransform attributeName="transform" type="rotate" dur="{loop:g}s" repeatCount="indefinite" from="0" to="360"/></g>')
        count = ""
        for h, n in enumerate(hours):
            t = h * beat
            on = ([(0, 0), (t, 0)] if t else [(0, 1)]) + ([(t, 1)] if t else []) + [(t + beat, 1), (t + beat, 0)] + ([(loop, 0)] if h < 23 else [])
            count += f'<g opacity="0">{animate("opacity", on, loop)}{text(0, 10, f"{h:02}h", 46, c["ink"], 700, SANS, "text-anchor=" + chr(34) + "middle" + chr(34))}{text(0, 38, f"{n} commit" + "s" * (n != 1), 19, muted, 400, SANS, "text-anchor=" + chr(34) + "middle" + chr(34))}</g>'
        whole = text(0, 10, total, 46, c["ink"], 700, SANS, 'text-anchor="middle"') + text(0, 38, "commits", 19, muted, 400, SANS, 'text-anchor="middle"')
        write(f"clock-{theme}.svg", f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 846 500" role="img" aria-labelledby="t d">
<title id="t">{total} commits around the clock</title>
<desc id="d">A 24-hour dial with one dot per commit. The busiest hours are 10 and 11 in the morning.</desc>
<style>.still{{display:none}}@media (prefers-reduced-motion:reduce){{.still{{display:inline}}.moving{{display:none}}}}</style>
<g transform="translate(423 214)" fill="none" stroke-linecap="round">{marks}<g class="still"><g transform="scale(.1)">{still}</g>{whole}</g><g class="moving"><g transform="scale(.1)">{moving}</g>{hand}{count}</g></g></svg>
""")


if __name__ == "__main__":
    clock()
