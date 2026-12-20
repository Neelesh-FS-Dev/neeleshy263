#!/usr/bin/env python3
"""Render the GitHub activity card from live GitHub data, in dark and light themes.

Reads the public account through the GraphQL API: followers, public non-fork repositories,
their stars and language bytes, and contributions in the last year. Writes
assets/stats-dark.svg and assets/stats-light.svg. The output has no timestamp, so the file only
changes when the numbers do.

Token: GITHUB_TOKEN or GH_TOKEN. If neither is set, the script asks the gh CLI for one (local runs).
Stdlib only.
"""
import json
import os
import pathlib
import subprocess
import sys
import urllib.request

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from svgkit import THEMES, doc, group, rect, text  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
OWNER = os.environ.get("OWNER", "Neelesh-FS-Dev")

QUERY = """
query($login: String!) {
  user(login: $login) {
    followers { totalCount }
    repositories(first: 100, privacy: PUBLIC, ownerAffiliations: OWNER, isFork: false) {
      totalCount
      nodes {
        stargazerCount
        languages(first: 8, orderBy: {field: SIZE, direction: DESC}) {
          edges { size node { name } }
        }
      }
    }
    contributionsCollection { contributionCalendar { totalContributions } }
  }
}
"""


def token():
    tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if tok:
        return tok
    return subprocess.run(["gh", "auth", "token"], check=True, capture_output=True, text=True).stdout.strip()


def fetch():
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": OWNER}}).encode(),
        headers={"Authorization": f"bearer {token()}", "Content-Type": "application/json",
                 "User-Agent": "profile-stats"},
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        payload = json.load(resp)
    if payload.get("errors"):
        raise SystemExit(f"GraphQL error: {payload['errors']}")
    return payload["data"]["user"]


def summarise(user):
    repos = user["repositories"]["nodes"]
    stars = sum(r["stargazerCount"] for r in repos)
    bytes_by_lang = {}
    for r in repos:
        for e in r["languages"]["edges"]:
            name = e["node"]["name"]
            bytes_by_lang[name] = bytes_by_lang.get(name, 0) + e["size"]
    total = sum(bytes_by_lang.values()) or 1
    top = sorted(bytes_by_lang.items(), key=lambda kv: (-kv[1], kv[0]))[:6]
    return {
        "followers": user["followers"]["totalCount"],
        "repos": user["repositories"]["totalCount"],
        "stars": stars,
        "contributions": user["contributionsCollection"]["contributionCalendar"]["totalContributions"],
        "languages": [(name, size / total) for name, size in top],
    }


def card(theme, s):
    t = THEMES[theme]
    W, H = 1200, 360
    b = []
    b.append(text(48, 56, "GITHUB ACTIVITY", t, size=11.5, fam="mono", fill=t["muted"], spacing=1.6))
    b.append(text(48, 86, "Public account figures, refreshed daily from the GitHub API", t, size=22, weight=600))

    tiles = [
        (f"{s['followers']:,}", "follower" if s["followers"] == 1 else "followers"),
        (f"{s['repos']:,}", "public repositories"),
        (f"{s['stars']:,}", "stars across those repositories"),
        (f"{s['contributions']:,}", "contributions in the last year"),
    ]
    for i, (value, label) in enumerate(tiles):
        x = 48 + (i % 2) * 220
        y = 124 + (i // 2) * 112
        body = (
            rect(x, y, 208, 100, t, rx=14)
            + text(x + 20, y + 52, value, t, size=34, weight=600, fill=t["accent"])
            + text(x + 20, y + 78, label, t, size=12.5, fill=t["muted"])
        )
        b.append(group(round(0.1 + i * 0.08, 2), body))

    # Languages: one accent, fading with rank, so the card stays monochrome.
    px, py, pw = 508, 124, 644
    b.append(rect(px, py, pw, 212, t, rx=14))
    b.append(text(px + 24, py + 34, "LANGUAGES, BY BYTES ACROSS PUBLIC REPOS", t, size=10.5, fam="mono",
                  fill=t["dim"], spacing=1.2))
    bar_x, bar_w = px + 200, 340
    for i, (name, share) in enumerate(s["languages"]):
        y = py + 60 + i * 26
        opacity = round(1.0 - i * 0.13, 2)
        b.append(text(px + 24, y + 12, name, t, size=13, fam="mono", fill=t["text"]))
        b.append(f'<rect x="{bar_x}" y="{y}" width="{bar_w}" height="10" rx="5" fill="{t["line"]}"/>')
        b.append(f'<rect x="{bar_x}" y="{y}" width="{max(bar_w * share, 4):.1f}" height="10" rx="5" '
                 f'fill="{t["accent"]}" fill-opacity="{opacity}"/>')
        b.append(text(px + pw - 24, y + 12, f"{share * 100:.1f}%", t, size=12, fam="mono",
                      fill=t["muted"], anchor="end"))
    return W, H, "GitHub activity", "Followers, public repositories, stars, contributions and top languages.", "".join(b)


def main():
    s = summarise(fetch())
    for theme in THEMES:
        W, H, title, desc, body = card(theme, s)
        out = ROOT / "assets" / f"stats-{theme}.svg"
        out.write_text(doc(theme, W, H, title, desc, body), encoding="utf-8")
        print(f"wrote {out.relative_to(ROOT)}")
    print(json.dumps({k: v for k, v in s.items() if k != "languages"}), [n for n, _ in s["languages"]])


if __name__ == "__main__":
    main()
