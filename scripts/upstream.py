"""Rebuild the upstream pull request parts of README.md from the GitHub search API.

Runs daily in GitHub Actions (GITHUB_TOKEN) or locally (GH_TOKEN, or no token at all).
Standard library only. It rewrites:
- the block between the UPSTREAM:START and UPSTREAM:END markers,
- the line between the MERGEDLINE:START and MERGEDLINE:END markers,
- assets/merged-light.svg and assets/merged-dark.svg, the merged pull requests chart.
"""
import collections
import datetime
import json
import os
import pathlib
import re
import urllib.parse
import urllib.request

USER = "zuraiz-anjum"
ROOT = pathlib.Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
ASSETS = ROOT / "assets"
EMOJI = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F]")
START, END = "<!-- UPSTREAM:START -->", "<!-- UPSTREAM:END -->"
LINE_START, LINE_END = "<!-- MERGEDLINE:START -->", "<!-- MERGEDLINE:END -->"

# Projects named first in the merged line, in this order, if they have a merged PR.
PREFERRED = [
    ("xlang-ai/OSWorld", "OSWorld"),
    ("openenv/OpenEnv", "OpenEnv"),
    ("BerriAI/litellm", "LiteLLM"),
    ("Farama-Foundation/Gymnasium", "Gymnasium"),
    ("comet-ml/opik", "Opik"),
    ("mozilla-ai/any-llm", "any-llm"),
    ("stacklok/toolhive", "ToolHive"),
]
MAX_NAMED = 5

THEMES = {
    "light": {"text": "#1f2328", "muted": "#59636e", "grid": "#d1d9e0", "line": "#0969da", "fill": "#0969da"},
    "dark": {"text": "#f0f6fc", "muted": "#9198a1", "grid": "#3d444d", "line": "#4493f8", "fill": "#4493f8"},
}


def search(q):
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    items, page = [], 1
    while True:
        url = "https://api.github.com/search/issues?" + urllib.parse.urlencode({"q": q, "per_page": 100, "page": page})
        req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": USER})
        if token:
            req.add_header("Authorization", f"Bearer {token}")
        with urllib.request.urlopen(req, timeout=30) as r:
            batch = json.load(r)["items"]
        items += batch
        if len(batch) < 100:
            return items
        page += 1


def repo_of(item):
    return item["repository_url"].split("/repos/", 1)[1]


def grouped(items):
    by = collections.defaultdict(list)
    for it in items:
        by[repo_of(it)].append(it)
    return sorted(by.items(), key=lambda kv: (-len(kv[1]), kv[0].lower()))


def lines(items, newest_first=True):
    out = []
    for repo, prs in grouped(items):
        out.append(f"**{repo}**\n")
        for pr in sorted(prs, key=lambda p: p["number"], reverse=newest_first):
            title = " ".join(EMOJI.sub("", pr["title"]).replace("|", "/").split())
            out.append(f"- [#{pr['number']}]({pr['html_url']}) {title}")
        out.append("")
    return out


def merged_line(merged):
    repos = {repo_of(p).lower() for p in merged}
    named = [name for repo, name in PREFERRED if repo.lower() in repos][:MAX_NAMED]
    rest = len(repos) - len(named)
    if not named:
        return f"**Merged fixes in {rest} open source {'project' if rest == 1 else 'projects'}.**"
    if rest:
        tail = f"{rest} more {'project' if rest == 1 else 'projects'}"
        return f"**Merged fixes in {', '.join(named)} and {tail}.**"
    if len(named) == 1:
        return f"**Merged fixes in {named[0]}.**"
    return f"**Merged fixes in {', '.join(named[:-1])} and {named[-1]}.**"


def weekly_totals(merged, today):
    """Running total of merged PRs at the end of each week (weeks start Monday, UTC)."""
    days = sorted(datetime.datetime.strptime(p["closed_at"], "%Y-%m-%dT%H:%M:%SZ").date() for p in merged)
    if not days:
        return []
    week = days[0] - datetime.timedelta(days=days[0].weekday())
    last = today - datetime.timedelta(days=today.weekday())
    out, i = [], 0
    while week <= last:
        end = week + datetime.timedelta(days=7)
        while i < len(days) and days[i] < end:
            i += 1
        out.append((week, i))
        week = end
    return out


def chart(points, theme):
    c = THEMES[theme]
    w, h = 720, 260
    left, right, top, bottom = 44, 56, 56, 40
    pw, ph = w - left - right, h - top - bottom
    peak = max(v for _, v in points)
    step = next(s for s in (1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000) if peak / s <= 5)
    ymax = max(step, -(-peak // step) * step)
    n = len(points)

    def x(i):
        return left + (pw * i / (n - 1) if n > 1 else pw / 2)

    def y(v):
        return top + ph - ph * v / ymax

    def f(v):
        return f"{v:.1f}".rstrip("0").rstrip(".")

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
        f'aria-labelledby="t">',
        f'<title id="t">Merged upstream pull requests: {peak} by the week of {points[-1][0].day} {points[-1][0]:%b %Y}</title>',
        '<style>text{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans",Helvetica,Arial,sans-serif}</style>',
        f'<text x="{left}" y="22" font-size="15" font-weight="600" fill="{c["text"]}">Merged upstream pull requests</text>',
        f'<text x="{left}" y="40" font-size="12" fill="{c["muted"]}">Running total by week, from the GitHub search API</text>',
    ]
    for v in range(0, ymax + 1, step):
        out.append(f'<line x1="{left}" y1="{f(y(v))}" x2="{left + pw}" y2="{f(y(v))}" stroke="{c["grid"]}" stroke-width="1"/>')
        out.append(f'<text x="{left - 8}" y="{f(y(v) + 4)}" font-size="11" text-anchor="end" fill="{c["muted"]}">{v}</text>')
    every = max(1, -(-n // 8))
    for i, (week, _) in enumerate(points):
        if i % every == 0 or i == n - 1:
            if i != n - 1 and n - 1 - i < every:
                continue
            out.append(f'<text x="{f(x(i))}" y="{h - bottom + 18}" font-size="11" text-anchor="middle" '
                       f'fill="{c["muted"]}">{week.day} {week:%b}</text>')
    coords = " ".join(f"{f(x(i))},{f(y(v))}" for i, (_, v) in enumerate(points))
    out.append(f'<polygon points="{f(x(0))},{f(y(0))} {coords} {f(x(n - 1))},{f(y(0))}" fill="{c["fill"]}" fill-opacity="0.12"/>')
    out.append(f'<polyline points="{coords}" fill="none" stroke="{c["line"]}" stroke-width="2" '
               f'stroke-linejoin="round" stroke-linecap="round"/>')
    lx, ly = x(n - 1), y(peak)
    out.append(f'<circle cx="{f(lx)}" cy="{f(ly)}" r="4" fill="{c["line"]}"/>')
    out.append(f'<text x="{f(lx + 10)}" y="{f(ly + 5)}" font-size="14" font-weight="600" fill="{c["text"]}">{peak}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def write_if_changed(path, text):
    if path.exists() and path.read_text(encoding="utf-8") == text:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return True


def replace_between(text, start, end, body):
    a, b = text.index(start), text.index(end) + len(end)
    return text[:a] + start + "\n" + body + "\n" + end + text[b:]


def main():
    base = f"author:{USER} type:pr -user:{USER}"
    merged = search(base + " is:merged")
    open_ = search(base + " is:open")
    m_repos, o_repos = len({repo_of(p) for p in merged}), len({repo_of(p) for p in open_})
    block = [f"Merged upstream: **{len(merged)}** across **{m_repos}** {'project' if m_repos == 1 else 'projects'}. "
             f"In review: **{len(open_)}** across **{o_repos}** projects. Open ones are proposals until a maintainer merges them.",
             "",
             "<details>",
             "<summary>Every upstream pull request, merged and open</summary>",
             "",
             "#### Merged",
             ""] + lines(merged) + ["#### In review", ""] + lines(open_) + [
             "<sub>Updated daily from the GitHub search API by <code>scripts/upstream.py</code>.</sub>",
             "",
             "</details>"]
    text = README.read_text(encoding="utf-8")
    new = replace_between(text, START, END, "\n".join(block))
    new = replace_between(new, LINE_START, LINE_END, merged_line(merged))
    changed = []
    if new != text:
        README.write_text(new, encoding="utf-8", newline="\n")
        changed.append("README.md")
    points = weekly_totals(merged, datetime.datetime.now(datetime.timezone.utc).date())
    if points:
        for theme in THEMES:
            path = ASSETS / f"merged-{theme}.svg"
            if write_if_changed(path, chart(points, theme)):
                changed.append(f"assets/{path.name}")
    if changed:
        print(f"updated {', '.join(changed)}: {len(merged)} merged, {len(open_)} open")
    else:
        print("no change")


if __name__ == "__main__":
    main()
