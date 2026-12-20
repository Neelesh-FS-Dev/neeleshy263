"""Shared SVG kit for the profile visuals.

One monochrome palette with a single accent. Motion is CSS keyframes and SMIL only, with no
JavaScript and no external CSS. Every element is visible at rest, so the static snapshot and the
reduced-motion view are complete. Stdlib only.
"""
import re
from html import escape

SANS = "Inter, 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'SF Mono', 'JetBrains Mono', Menlo, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "dark": {
        "bg": "#0A0B0D", "panel": "#111316", "line": "#262A31", "grid": "#1A1D22",
        "text": "#ECEEF1", "muted": "#8A909A", "dim": "#5B616C", "accent": "#2DD4BF",
    },
    "light": {
        "bg": "#FAFAFA", "panel": "#FFFFFF", "line": "#D9DCE1", "grid": "#E9EBEF",
        "text": "#0E1116", "muted": "#596069", "dim": "#8E95A0", "accent": "#0F766E",
    },
}

_CSS = """
.sans{font-family:__SANS__}
.mono{font-family:__MONO__}
.reveal{animation:reveal .8s cubic-bezier(.2,.7,.2,1) both;animation-delay:var(--d,0s)}
@keyframes reveal{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.flow{stroke-dasharray:3 9;animation:flow 1.4s linear infinite}
@keyframes flow{to{stroke-dashoffset:-12}}
.blink{animation:blink 2.4s ease-in-out infinite}
@keyframes blink{0%,100%{opacity:.3}50%{opacity:1}}
.drift{animation:drift 20s linear infinite}
@keyframes drift{from{transform:translate(0,0)}to{transform:translate(-24px,-24px)}}
.hl{animation:hl 6s linear infinite;animation-delay:var(--d,0s);fill-opacity:0}
@keyframes hl{0%{fill-opacity:.22}16%,100%{fill-opacity:0}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def css():
    return _CSS.replace("__SANS__", SANS).replace("__MONO__", MONO)


def esc(s):
    return escape(str(s), quote=True)


def doc(theme, w, h, title, desc, body, static=False):
    """Wrap body in a complete SVG document. static=True freezes every animation at rest."""
    t = THEMES[theme]
    style = css() + ("*{animation:none!important}" if static else "")
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-labelledby="title desc">\n'
        f'<title id="title">{esc(title)}</title>\n'
        f'<desc id="desc">{esc(desc)}</desc>\n'
        f'<defs>\n'
        f'<pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">'
        f'<circle cx="1" cy="1" r="1" fill="{t["grid"]}"/></pattern>\n'
        f'<marker id="arrow" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="6" markerHeight="6" '
        f'orient="auto-start-reverse"><path d="M0 0 L8 4 L0 8 z" fill="{t["muted"]}"/></marker>\n'
        f'<clipPath id="frame"><rect width="{w}" height="{h}" rx="16"/></clipPath>\n'
        f'<style>{style}</style>\n'
        f'</defs>\n'
        f'<rect width="{w}" height="{h}" rx="16" fill="{t["bg"]}"/>\n'
        f'<g clip-path="url(#frame)"><g class="drift"><rect x="-24" y="-24" width="{w + 48}" '
        f'height="{h + 48}" fill="url(#dots)"/></g></g>\n'
        f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="16" fill="none" stroke="{t["line"]}"/>\n'
        f'{body}\n'
        f'</svg>\n'
    )


def group(delay, inner):
    return f'<g class="reveal" style="--d:{delay}s">{inner}</g>'


def text(x, y, s, t, size=14, fam="sans", fill=None, weight=None, anchor=None, spacing=None, delay=None):
    cls = fam
    style = ""
    if delay is not None:
        cls = "reveal " + fam
        style = f' style="--d:{delay}s"'
    attrs = [f'x="{x}"', f'y="{y}"', f'font-size="{size}"', f'fill="{fill or t["text"]}"']
    if weight:
        attrs.append(f'font-weight="{weight}"')
    if anchor:
        attrs.append(f'text-anchor="{anchor}"')
    if spacing is not None:
        attrs.append(f'letter-spacing="{spacing}"')
    return f'<text class="{cls}"{style} {" ".join(attrs)}>{esc(s)}</text>'


def rect(x, y, w, h, t, rx=12, fill=None, stroke=None, dashed=False, stroke_w=1, extra=""):
    dash = ' stroke-dasharray="5 4"' if dashed else ""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
            f'fill="{fill or t["panel"]}" stroke="{stroke or t["line"]}" stroke-width="{stroke_w}"{dash}{extra}/>')


def line(x1, y1, x2, y2, t, color=None, dashed=False, marker=False, w=1):
    dash = ' stroke-dasharray="4 4"' if dashed else ""
    mark = ' marker-end="url(#arrow)"' if marker else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color or t["line"]}" '
            f'stroke-width="{w}"{dash}{mark}/>')


def path(d, t, color=None, dashed=False, marker=False, w=1.2):
    dash = ' stroke-dasharray="4 4"' if dashed else ""
    mark = ' marker-end="url(#arrow)"' if marker else ""
    return f'<path d="{d}" fill="none" stroke="{color or t["line"]}" stroke-width="{w}"{dash}{mark}/>'


def flow(d, t, color=None):
    """A slowly moving dashed overlay that shows direction on a connector."""
    return (f'<path d="{d}" fill="none" stroke="{color or t["accent"]}" stroke-opacity=".55" '
            f'stroke-width="1.2" class="flow"/>')


def dot(d, t, dur, begin=0, color=None, r=3.2):
    """A particle that travels along path d, fading in and out at the ends.

    Before its begin time it sits on the path start with opacity 0, so nothing flashes at (0,0).
    """
    c = color or t["accent"]
    m = re.match(r"\s*M\s*([-\d.]+)[\s,]+([-\d.]+)", d)
    sx, sy = (m.group(1), m.group(2)) if m else ("0", "0")
    return (f'<circle cx="{sx}" cy="{sy}" r="{r}" fill="{c}" opacity="0"><animateMotion dur="{dur}s" '
            f'begin="{begin}s" repeatCount="indefinite" path="{d}"/>'
            f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.12;.88;1" '
            f'dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/></circle>')


def node(x, y, w, h, title, sub, t, delay=0, learning=False, primary=False,
         title_size=15, sub_size=10.5, tag=None):
    """A labelled box. Dashed outline marks learning; an accent outline marks a primary node."""
    stroke = t["accent"] if primary else None
    parts = [rect(x, y, w, h, t, dashed=learning, stroke=stroke)]
    parts.append(text(x + 16, y + h / 2 - 2, title, t, size=title_size, weight=600,
                      fill=t["muted"] if learning else None))
    if sub:
        parts.append(text(x + 16, y + h / 2 + 16, sub, t, size=sub_size, fam="mono", fill=t["muted"]))
    if learning:
        parts.append(text(x + w - 12, y + 18, tag or "LEARNING", t, size=9, fam="mono",
                          fill=t["dim"], anchor="end", spacing=1))
    return group(delay, "".join(parts))


def corner_brackets(t, w, h, inset=24, size=22):
    """Four L-shaped corner marks, a technical-frame accent."""
    i, s = inset, size
    corners = [
        f"M{i} {i + s} V{i} H{i + s}",
        f"M{w - i - s} {i} H{w - i} V{i + s}",
        f"M{i} {h - i - s} V{h - i} H{i + s}",
        f"M{w - i - s} {h - i} H{w - i} V{h - i - s}",
    ]
    return "".join(
        f'<path d="{d}" fill="none" stroke="{t["dim"]}" stroke-width="1.2"/>' for d in corners
    )
