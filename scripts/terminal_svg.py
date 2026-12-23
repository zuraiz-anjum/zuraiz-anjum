"""Turn a saved terminal capture into an animated SVG, one file per GitHub theme.

Usage: python3 scripts/terminal_svg.py assets/grader-redteam-run.txt assets/grader-redteam

The first two lines of the capture (commit and command) are a header and are not drawn.
Every other line is drawn exactly as captured. Lines appear one after another, the
finished screen holds, and the loop starts again. Standard library only.
"""
import pathlib
import sys
from xml.sax.saxutils import escape

FONT = 'ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace'
THEMES = {
    "light": {"bg": "#f6f8fa", "border": "#d1d9e0", "text": "#1f2328", "muted": "#59636e",
              "prompt": "#0969da", "bad": "#cf222e", "good": "#1a7f37"},
    "dark": {"bg": "#151b23", "border": "#3d444d", "text": "#f0f6fc", "muted": "#9198a1",
             "prompt": "#4493f8", "bad": "#ff7b72", "good": "#3fb950"},
}
STEP = 0.22      # seconds between lines
HOLD = 3.5       # seconds the finished screen stays up
FADE = 0.4       # seconds to clear before the loop restarts
LINE_H = 18
FONT_PX = 12.5
CHAR_W = 7.6     # a generous monospace advance at 12.5px


def kind(line):
    if line.startswith("$ "):
        return "prompt"
    word = line.split(" ", 1)[0]
    if word == "MISSED" or line.endswith("checks missed") and not line.startswith("0 "):
        return "bad"
    if word == "CAUGHT" or line.startswith("0 of "):
        return "good"
    if word == "SKIPPED":
        return "muted"
    return "text"


def build(lines, theme):
    c = THEMES[theme]
    pad_x, pad_top, bar = 18, 44, 30
    width = int(max(len(s) for s in lines) * CHAR_W + 2 * pad_x)
    height = pad_top + LINE_H * len(lines) + 16
    total = STEP * len(lines) + HOLD + FADE
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
        f'role="img" aria-labelledby="t">',
        '<title id="t">Recorded run of grader-redteam against a naive grader and a hardened grader</title>',
        "<style>",
        f"text{{font-family:{FONT};font-size:{FONT_PX}px;white-space:pre}}",
        "tspan{white-space:pre}",
        ".l{opacity:0}",
        ".b{font-weight:600}",
    ]
    for i in range(len(lines)):
        on = 100 * STEP * (i + 1) / total
        off = 100 * (total - FADE) / total
        out.append(f"@keyframes k{i}{{0%,{on - 0.01:.2f}%{{opacity:0}}{on:.2f}%,{off:.2f}%{{opacity:1}}100%{{opacity:0}}}}")
        out.append(f".l{i}{{animation:k{i} {total:.2f}s linear infinite}}")
    out += [
        "@media (prefers-reduced-motion:reduce){.l{animation:none;opacity:1}}",
        "</style>",
        f'<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="8" fill="{c["bg"]}" stroke="{c["border"]}"/>',
        f'<line x1="0.5" y1="{bar}" x2="{width - 0.5}" y2="{bar}" stroke="{c["border"]}"/>',
    ]
    for j, col in enumerate(("#ff5f57", "#febc2e", "#28c840")):
        out.append(f'<circle cx="{18 + 18 * j}" cy="15" r="5" fill="{col}"/>')
    out.append(f'<text x="{width / 2:.0f}" y="19" text-anchor="middle" fill="{c["muted"]}">grader-redteam (recorded run)</text>')
    for i, line in enumerate(lines):
        y = pad_top + LINE_H * (i + 1) - 4
        k = kind(line)
        cls = f"l l{i}" + (" b" if line.endswith("checks missed") else "")
        body = escape(line)
        if k == "prompt":
            body = f'<tspan fill="{c["prompt"]}">$</tspan>{escape(line[1:])}'
            fill = c["text"]
        elif k in ("bad", "good", "muted") and not line.endswith("checks missed"):
            word, rest = line.split(" ", 1)
            body = f'<tspan fill="{c[k]}" font-weight="600">{escape(word)}</tspan> {escape(rest)}'
            fill = c["text"]
        else:
            fill = c[k]
        out.append(f'<text class="{cls}" x="{pad_x}" y="{y}" fill="{fill}" xml:space="preserve">{body}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main():
    src, stem = pathlib.Path(sys.argv[1]), sys.argv[2]
    lines = src.read_text(encoding="utf-8").splitlines()[2:]
    while lines and not lines[-1].strip():
        lines.pop()
    for theme in THEMES:
        path = pathlib.Path(f"{stem}-{theme}.svg")
        path.write_text(build(lines, theme), encoding="utf-8", newline="\n")
        print(f"wrote {path} ({path.stat().st_size} bytes, {len(lines)} lines)")


if __name__ == "__main__":
    main()
