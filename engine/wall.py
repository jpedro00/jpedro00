"""The numbers wall. Visitors open an issue titled "claim 07"; a workflow runs this file.

    python engine/wall.py claim   read open issues, update wall.json and README, queue replies
    python engine/wall.py reply   after the push succeeded, answer and close those issues
    python engine/wall.py draw    only redraw the README table

Every open claim is processed on every run, so a cancelled or failed run loses nothing.
To remove someone, delete their line in wall.json and run "draw".
"""
import json, os, pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
STORE = ROOT / "engine/wall.json"
QUEUE = pathlib.Path(os.environ.get("RUNNER_TEMP", ROOT / "engine")) / "wall-replies.json"
REPO = "jpedro00/jpedro00"
SIZE, COLUMNS = 50, 10


def gh(*args):
    return subprocess.run(["gh", *args, "--repo", REPO], check=True, capture_output=True, text=True, encoding="utf-8").stdout


def settle(claims, issues):
    """Pure: returns the new claims and one reply per claim issue. Oldest issue wins."""
    claims, replies = dict(claims), []
    for issue in sorted(issues, key=lambda i: i["number"]):
        asked = re.fullmatch(r"claim (\d{2})", issue["title"].strip(), re.I | re.A)
        user = issue["author"]["login"]
        if not asked or not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})", user):
            continue
        number = asked[1]
        held = next((n for n, u in claims.items() if u.lower() == user.lower()), None)
        if int(number) >= SIZE:
            say = f"The wall goes from 00 to {SIZE - 1}. Pick one of those and try again."
        elif held:
            say = f"You already hold {held}. It's one number per person."
        elif number in claims:
            say = f"{number} was taken a moment before you. Pick another free one."
        else:
            claims[number] = user
            say = f"{number} is yours. Your avatar is on the wall: https://github.com/jpedro00"
        replies.append({"number": issue["number"], "body": say})
    return dict(sorted(claims.items())), replies


def draw(claims):
    cells = []
    for i in range(SIZE):
        n = f"{i:02}"
        if n in claims:
            u = claims[n]
            cell = f'<a href="https://github.com/{u}"><img src="https://github.com/{u}.png?size=72" width="36" height="36" alt="{n}, taken by {u}"></a>'
        else:
            cell = f'<a href="https://github.com/{REPO}/issues/new?title=claim+{n}&body=Press+Create+to+take+this+number.">{n}</a>'
        cells.append(f'<td align="center" width="84">{cell}</td>')
    rows = "\n".join("<tr>" + "".join(cells[i:i + COLUMNS]) + "</tr>" for i in range(0, SIZE, COLUMNS))
    table = f"<table>\n{rows}\n</table>\n\n**{SIZE - len(claims)}** of {SIZE} still free."
    readme = ROOT / "README.md"
    new, hits = re.subn(r"(<!-- wall:start -->\n).*?(\n<!-- wall:end -->)", lambda m: m[1] + table + m[2],
                        readme.read_text(encoding="utf-8"), flags=re.S)
    if hits != 1:
        raise SystemExit("README.md is missing its wall:start / wall:end markers.")
    readme.write_text(new, encoding="utf-8", newline="\n")


def main(job):
    claims = json.loads(STORE.read_text(encoding="utf-8"))
    if job == "claim":
        issues = json.loads(gh("issue", "list", "--state", "open", "--limit", "500", "--json", "number,title,author"))
        claims, replies = settle(claims, issues)
        STORE.write_text(json.dumps(claims, indent=2) + "\n", encoding="utf-8", newline="\n")
        QUEUE.write_text(json.dumps(replies), encoding="utf-8")
    if job in ("claim", "draw"):
        draw(claims)
    if job == "reply":
        for r in json.loads(QUEUE.read_text(encoding="utf-8")):
            gh("issue", "close", str(r["number"]), "--comment", r["body"])


if __name__ == "__main__":
    main(sys.argv[1])
