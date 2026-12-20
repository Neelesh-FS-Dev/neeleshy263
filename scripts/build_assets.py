#!/usr/bin/env python3
"""Build the hand-designed profile visuals in dark and light themes.

    python3 scripts/build_assets.py            # writes assets/<name>-<theme>.svg
    python3 scripts/build_assets.py --static   # also writes assets/static/<name>-<theme>.png
                                               # (needs Google Chrome; set CHROME to override)

Every figure shown here comes from the owner's evidence ledger or résumé. The GitHub stats card is
generated separately by scripts/update_stats.py. Stdlib only.
"""
import os
import pathlib
import subprocess
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from svgkit import THEMES, corner_brackets, dot, doc, esc, flow, group, line, node, path, rect, text  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
STATIC = ASSETS / "static"
CHROME = os.environ.get(
    "CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
)


def hero(t):
    W, H = 1200, 360
    b = [corner_brackets(t, W, H)]
    b.append(f'<circle cx="72" cy="86" r="4" fill="{t["accent"]}" class="blink"/>')
    b.append(text(88, 91, "OPEN TO FULL-TIME ROLES  ·  PUNE, INDIA", t, size=12, fam="mono",
                  fill=t["muted"], spacing=1.2, delay=0.1))
    b.append(text(72, 172, "Neelesh Yadav", t, size=60, weight=650, spacing=-1, delay=0.25))
    b.append(text(72, 216, "Full-Stack Software Engineer", t, size=26, weight=500, delay=0.4))
    b.append(text(72, 258, "Mobile  ·  Web  ·  Backend  ·  AI-assisted development", t, size=15,
                  fam="mono", fill=t["accent"], delay=0.55))
    b.append(text(72, 296, "React and React Native products, from client to API and database.", t,
                  size=16, fill=t["muted"], delay=0.7))

    # Network on the right: edges first, then particles, then nodes on top.
    N = {"client": (800, 122), "api": (962, 86), "db": (1104, 150),
         "hub": (912, 226), "storage": (1092, 276), "push": (806, 282)}
    E = [("client", "hub"), ("hub", "api"), ("api", "db"), ("hub", "storage"),
         ("hub", "push"), ("client", "api")]
    for a, c in E:
        (x1, y1), (x2, y2) = N[a], N[c]
        b.append(line(x1, y1, x2, y2, t, w=1))
    travel = [("client", "hub", 3.6, 0), ("hub", "api", 3.0, 0.8), ("api", "db", 4.0, 1.6),
              ("hub", "storage", 3.4, 0.4), ("hub", "push", 4.2, 2.0), ("client", "api", 5.0, 1.0)]
    for a, c, dur, begin in travel:
        (x1, y1), (x2, y2) = N[a], N[c]
        b.append(dot(f"M{x1} {y1} L{x2} {y2}", t, dur, begin))
    for name, (x, y) in N.items():
        if name == "hub":
            b.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{t["accent"]}"/>')
        else:
            b.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{t["bg"]}" stroke="{t["muted"]}" stroke-width="1.2"/>')
        label_y = y + (26 if name != "hub" else 28)
        b.append(text(x, label_y, name, t, size=10.5, fam="mono", fill=t["dim"], anchor="middle"))
    return W, H, "Neelesh Yadav, Full-Stack Software Engineer",\
        "Animated hero: a data network with moving particles beside the name and role.", "".join(b)


def architecture(t):
    W, H = 1200, 520
    cols = [48, 450, 852]
    cw = 300
    rows = [180, 270, 360, 450]
    b = []
    b.append(text(48, 56, "SYSTEM ARCHITECTURE", t, size=11.5, fam="mono", fill=t["muted"], spacing=1.6))
    b.append(text(48, 86, "The shape of the apps I ship, from client to database", t, size=22, weight=600))
    for x, label in zip(cols, ["CLIENTS", "API LAYER", "DATA AND SERVICES"]):
        b.append(text(x, 128, label, t, size=11, fam="mono", fill=t["dim"], spacing=1.4))

    # Bus connectors between columns.
    bus1, bus2 = 399, 801
    b.append(line(bus1, 180, bus1, 360, t))
    for y in (180, 270, 360):
        b.append(line(348, y, bus1, y, t))
        b.append(line(bus1, y, 450, y, t))
    b.append(line(bus2, 180, bus2, 450, t))
    for y in (180, 270, 360):
        b.append(line(750, y, bus2, y, t))
    for y in rows:
        b.append(line(bus2, y, 852, y, t))

    # Particles travel under the boxes, so each one disappears behind a node and reappears.
    b.append(dot("M348 180 H852", t, 4.6, 0))
    b.append(dot("M852 180 H348", t, 4.6, 2.3, color=t["muted"]))
    b.append(dot("M348 270 H750", t, 3.4, 0.6))
    b.append(dot("M750 270 H348", t, 3.4, 2.3, color=t["muted"]))
    b.append(dot("M852 360 H801 V180 H750", t, 5.2, 1.0))

    boxes = [
        (0, 180, "React Native apps", "iOS and Android · TypeScript"),
        (0, 270, "React web app", "Vite · React Router · prerendered"),
        (0, 360, "Admin and storefront", "React 19 · role-guarded portals"),
        (1, 180, "REST and RPC", "Node.js · Supabase Edge (Deno)"),
        (1, 270, "WebSocket", "Authenticated · heartbeat · reconnect"),
        (1, 360, "Auth", "JWT · OAuth 2.0 · session cookies"),
        (2, 180, "PostgreSQL", "RLS · SECURITY DEFINER RPCs"),
        (2, 270, "Redis", "Rate limiting and caching"),
        (2, 360, "Payments", "Webhook signature verification"),
        (2, 450, "Push and storage", "FCM · APNs · S3 presigned URLs"),
    ]
    for i, (c, yc, title, sub) in enumerate(boxes):
        b.append(node(cols[c], yc - 31, cw, 62, title, sub, t, delay=round(0.1 + i * 0.05, 2),
                      title_size=15, sub_size=10.5))
    b.append(text(48, 496, "Illustrative. Arkmantra runs on Supabase Postgres with RLS and RPCs; "
                           "Soul33 uses an authenticated WebSocket.", t, size=11, fam="mono", fill=t["dim"]))
    return W, H, "System architecture",\
        "Clients, API layer and data services, with animated requests moving between them.", "".join(b)


def ecosystem(t):
    W, H = 1200, 560
    b = []
    b.append(text(48, 56, "TECHNOLOGY ECOSYSTEM", t, size=11.5, fam="mono", fill=t["muted"], spacing=1.6))
    b.append(text(48, 86, "What I use in shipped work, and what I'm learning", t, size=22, weight=600))
    b.append(text(1152, 86, "solid: shipped   ·   dashed: learning", t, size=11.5, fam="mono",
                  fill=t["dim"], anchor="end"))

    clusters = {
        "Mobile": (48, 124), "Backend": (435, 124), "Web": (822, 124),
        "Delivery": (48, 346), "AI tooling": (435, 346), "Learning": (822, 346),
    }
    members = {
        "Mobile": (["React Native", "TypeScript", "Reanimated", "Redux Toolkit",
                    "React Navigation", "New Architecture"], False),
        "Backend": (["Node.js", "PostgreSQL", "Supabase", "Firebase", "WebSocket", "Redis"], False),
        "Web": (["React 19", "Vite", "Tailwind CSS", "TanStack Query", "Next.js", "GSAP"], False),
        "Delivery": (["GitHub Actions", "Fastlane", "TestFlight", "Play Console", "Jest", "Maestro"], False),
        "AI tooling": (["Claude Code", "Gemini API", "OpenAI API", "SSE streaming", "Rate limits",
                        "Prompt grounding"], False),
        "Learning": (["Rust (JSI)", "MCP servers", "Tool calling", "FastAPI", "Go"], True),
    }
    # Connectors through the gutters, drawn before the clusters so their panels sit on top.
    gutters = [
        ((378, 214), (435, 214)), ((765, 214), (822, 214)),
        ((213, 304), (213, 346)), ((600, 304), (600, 346)),
        ((378, 436), (435, 436)), ((765, 436), (822, 436)),
    ]
    for (x1, y1), (x2, y2) in gutters:
        b.append(line(x1, y1, x2, y2, t))
    b.append(dot("M378 206 H435", t, 2.4, 0))
    b.append(dot("M435 222 H378", t, 2.4, 1.2, color=t["muted"]))
    b.append(dot("M822 206 H765", t, 2.8, 0.4))
    b.append(dot("M765 222 H822", t, 2.8, 1.8, color=t["muted"]))
    b.append(dot("M213 304 V346", t, 2.0, 0))
    b.append(dot("M600 346 V304", t, 2.0, 0.8))
    b.append(dot("M378 436 H435", t, 2.2, 0))
    b.append(dot("M765 436 H822", t, 3.0, 0, color=t["muted"]))

    for name, (x, y) in clusters.items():
        b.append(f'<rect x="{x}" y="{y}" width="330" height="180" rx="14" fill="{t["panel"]}" '
                 f'stroke="{t["line"]}"/>')
        b.append(text(x + 18, y + 26, name.upper(), t, size=10.5, fam="mono", fill=t["dim"], spacing=1.4))
        items, learning = members[name]
        for i, label in enumerate(items):
            col, row = i % 2, i // 2
            nx = x + 18 + col * 153
            ny = y + 38 + row * 46
            stroke = t["muted"] if learning else t["line"]
            dashed = ' stroke-dasharray="4 4"' if learning else ""
            d = group(round(0.15 + i * 0.05, 2), (
                f'<rect x="{nx}" y="{ny}" width="147" height="38" rx="8" fill="{t["bg"]}" '
                f'stroke="{stroke}"{dashed}/>'
                + text(nx + 12, ny + 24, label, t, size=11.5, fam="mono",
                       fill=t["muted"] if learning else t["text"])
                + ("" if learning else f'<circle cx="{nx + 136}" cy="{ny + 19}" r="2.6" fill="{t["accent"]}"/>')
            ))
            b.append(d)
    return W, H, "Technology ecosystem",\
        "Clusters of technologies: solid nodes are shipped work, dashed nodes are learning.", "".join(b)


def api_flow(t):
    W, H = 1200, 372
    b = []
    b.append(text(48, 56, "REQUEST LIFECYCLE", t, size=11.5, fam="mono", fill=t["muted"], spacing=1.6))
    b.append(text(48, 86, "Order placement, as the client and the server handle it", t, size=22, weight=600))
    steps = [
        ("Mobile app", "writes to a local outbox"),
        ("POST /orders", "Idempotency-Key header"),
        ("Validate", "auth, schema, server prices"),
        ("PostgreSQL RPC", "row locks, one transaction"),
        ("201 Created", "order id returned"),
    ]
    xs = [48 + i * 230 for i in range(5)]
    for i in range(4):
        b.append(line(xs[i] + 186, 193, xs[i + 1] - 2, 193, t, marker=True))
    b.append(path(f"M1060 236 V292 H370 V238", t, color=t["muted"], dashed=True, marker=True))
    b.append(dot("M48 193 H1152", t, 5.5, 0))
    b.append(dot("M48 193 H1152", t, 5.5, 2.75))
    b.append(dot("M1060 236 V292 H370 V236", t, 5.5, 1.6, color=t["muted"]))
    for i, (x, (title, sub)) in enumerate(zip(xs, steps)):
        body = (
            f'<rect x="{x}" y="150" width="184" height="86" rx="12" fill="{t["panel"]}" stroke="{t["line"]}"/>'
            + text(x + 16, 172, f"{i + 1:02d}", t, size=10, fam="mono", fill=t["dim"])
            + text(x + 16, 196, title, t, size=15, weight=600)
            + text(x + 16, 218, sub, t, size=10, fam="mono", fill=t["muted"])
        )
        b.append(group(round(0.1 + i * 0.1, 2), body))
    b.append(text(715, 318, "Retry with the same Idempotency-Key returns the stored response, with no second write",
                  t, size=12, fill=t["muted"], anchor="middle"))
    b.append(text(48, 352, "Illustrative flow, based on Arkmantra's order placement and the Anchor Mart outbox.",
                  t, size=11, fam="mono", fill=t["dim"]))
    return W, H, "Request lifecycle",\
        "Five steps from the mobile outbox to a 201 response, with a retry path that replays the stored response.",\
        "".join(b)


def realtime(t):
    W, H = 1200, 350
    b = []
    b.append(text(48, 56, "REALTIME CHAT", t, size=11.5, fam="mono", fill=t["muted"], spacing=1.6))
    b.append(text(48, 86, "One authenticated socket per app, with heartbeats and reconnects", t, size=22, weight=600))
    devices = [
        (48, "Device A", "React Native · AppState, NetInfo"),
        (465, "Gateway", "one authenticated socket per app"),
        (882, "Device B", "React Native · read receipts"),
    ]
    for i, (x, title, sub) in enumerate(devices):
        body = (
            f'<rect x="{x}" y="140" width="270" height="92" rx="14" fill="{t["panel"]}" '
            f'stroke="{t["accent"] if title == "Gateway" else t["line"]}"/>'
            + text(x + 20, 176, title, t, size=16, weight=600)
            + text(x + 20, 200, sub, t, size=10.5, fam="mono", fill=t["muted"])
        )
        b.append(group(round(0.1 + i * 0.1, 2), body))
    for x1, x2 in [(318, 465), (735, 882)]:
        b.append(line(x1, 176, x2, 176, t))
        b.append(line(x1, 204, x2, 204, t))
    b.append(text(391, 166, "message", t, size=10, fam="mono", fill=t["dim"], anchor="middle"))
    b.append(text(391, 228, "read receipt", t, size=10, fam="mono", fill=t["dim"], anchor="middle"))
    b.append(text(808, 166, "message", t, size=10, fam="mono", fill=t["dim"], anchor="middle"))
    b.append(text(808, 228, "read receipt", t, size=10, fam="mono", fill=t["dim"], anchor="middle"))
    b.append(dot("M318 176 H465", t, 2.6, 0))
    b.append(dot("M735 176 H882", t, 2.6, 0.6))
    b.append(dot("M882 204 H735", t, 2.6, 1.3, color=t["muted"]))
    b.append(dot("M465 204 H318", t, 2.6, 1.9, color=t["muted"]))

    chips = ["connected", "heartbeat", "drop", "backoff + jitter", "reconnect", "queue flushes"]
    for i, label in enumerate(chips):
        x = 48 + i * 188
        if i:
            b.append(line(x - 24, 282, x, 282, t))
        b.append(
            f'<rect x="{x}" y="262" width="164" height="40" rx="10" fill="{t["panel"]}" stroke="{t["line"]}"/>'
            f'<rect x="{x}" y="262" width="164" height="40" rx="10" fill="{t["accent"]}" class="hl" '
            f'style="--d:{i}s"/>'
            + text(x + 82, 287, label, t, size=11.5, fam="mono", anchor="middle")
        )
    b.append(text(48, 334, "Soul33's chat sustains 200+ concurrent sessions. Anchor Mart's support chat "
                           "keeps a 50-message outbound queue.", t, size=13, fill=t["muted"]))
    return W, H, "Realtime chat",\
        "Two devices connected through one gateway, with a repeating reconnect sequence.", "".join(b)


def offline_data(t):
    W, H = 1200, 350
    b = []
    b.append(text(48, 56, "OFFLINE-FIRST DATA", t, size=11.5, fam="mono", fill=t["muted"], spacing=1.6))
    b.append(text(48, 86, "Writes survive dropped connections: an outbox on the device, idempotent on the server",
                  t, size=22, weight=600))
    b.append(rect(36, 112, 552, 138, t, rx=16, fill="none", dashed=True))
    b.append(text(48, 130, "WORKS WITHOUT SIGNAL", t, size=10, fam="mono", fill=t["dim"], spacing=1.2))
    xs = [48, 336, 624, 912]
    steps = [
        ("Device outbox", "redux-persist · AsyncStorage"),
        ("Sync on reconnect", "capped exponential backoff"),
        ("API", "Idempotency-Key · rate limits"),
        ("PostgreSQL", "RLS · one transaction per write"),
    ]
    for i in range(3):
        b.append(line(xs[i] + 242, 193, xs[i + 1] - 2, 193, t, marker=True))
    b.append(path("M1032 236 V278 H168 V238", t, color=t["muted"], dashed=True, marker=True))
    b.append(dot("M48 193 H1152", t, 5, 0))
    b.append(dot("M48 193 H1152", t, 5, 2.5))
    b.append(dot("M1032 236 V278 H168 V236", t, 5, 1.5, color=t["muted"]))
    for i, (x, (title, sub)) in enumerate(zip(xs, steps)):
        body = (
            f'<rect x="{x}" y="150" width="240" height="86" rx="12" fill="{t["panel"]}" stroke="{t["line"]}"/>'
            + text(x + 18, 186, title, t, size=15, weight=600)
            + text(x + 18, 210, sub, t, size=10.5, fam="mono", fill=t["muted"])
        )
        b.append(group(round(0.1 + i * 0.1, 2), body))
    b.append(text(600, 302, "server ack removes the item from the outbox", t, size=11, fam="mono",
                  fill=t["muted"], anchor="middle"))
    b.append(text(48, 334, "Verified: Anchor Mart's delivery app (outbox with Idempotency-Key) and "
                           "Soul33's offline download queue.", t, size=13, fill=t["muted"]))
    return W, H, "Offline-first data flow",\
        "Four steps from a device outbox to PostgreSQL, with an acknowledgement path back to the device.",\
        "".join(b)


def ai_workflow(t):
    W, H = 1200, 400
    b = []
    b.append(text(48, 56, "AI IN THE DELIVERY LOOP", t, size=11.5, fam="mono", fill=t["muted"], spacing=1.6))
    b.append(text(48, 86, "Claude Code is in my daily loop. The portfolio assistant is a shipped LLM feature.",
                  t, size=22, weight=600))
    b.append(text(48, 140, "BUILD", t, size=10.5, fam="mono", fill=t["dim"], spacing=1.4))
    b.append(text(48, 268, "PRODUCT", t, size=10.5, fam="mono", fill=t["dim"], spacing=1.4))
    xs = [48, 330, 612, 894]
    lane1 = [("Claude Code", "used daily in my repos", False),
             ("Tests", "Jest · Playwright · Maestro", False),
             ("CI", "GitHub Actions workflows", False),
             ("Release", "Fastlane · TestFlight · Play", False)]
    lane2 = [("Question", "asked in the portfolio assistant", False),
             ("Model", "Gemini, OpenAI-compatible fallback", False),
             ("Tool calls", "MCP and function calling", True),
             ("Answer", "streamed back over SSE", False)]
    b.append(dot("M48 187 H1140", t, 6, 0))
    b.append(dot("M48 315 H1140", t, 6, 3))
    for lane, y in ((lane1, 152), (lane2, 280)):
        for i in range(3):
            learning = lane[i + 1][2]
            b.append(line(xs[i] + 249, y + 35, xs[i + 1] - 3, y + 35, t, marker=True, dashed=learning))
        for i, (title, sub, learning) in enumerate(lane):
            b.append(node(xs[i], y, 246, 70, title, sub, t, delay=round(0.1 + i * 0.1, 2),
                          learning=learning, title_size=15, sub_size=10.5))
    b.append(text(48, 384, "Shipped: Claude Code in daily use, and a streaming assistant with provider fallback "
                           "and per-client rate limits. Learning: MCP and tool calling.",
                  t, size=13, fill=t["muted"]))
    return W, H, "AI in the delivery loop",\
        "Two lanes: the build pipeline from Claude Code to release, and the assistant path from question to answer.",\
        "".join(b)


def metrics(t):
    W, H = 1200, 400
    b = []
    b.append(text(48, 56, "ENGINEERING METRICS", t, size=11.5, fam="mono", fill=t["muted"], spacing=1.6))
    b.append(text(48, 86, "Figures from shipped work. Each one traces to a source I can name.", t, size=22,
                  weight=600))
    tiles = [
        ("3.9", "years of professional experience", "Résumé · since Jan 2023"),
        ("8", "apps live on the App Store and Google Play", "Résumé · EC Info Solutions role"),
        ("200+", "concurrent WebSocket sessions", "Soul33 realtime chat"),
        ("40%", "fewer re-renders on the Yoke feed", "Profiled with React DevTools and Flipper"),
        ("4.9 / 4.6", "store rating, Yoke (iOS / Android)", "App Store and Google Play"),
        ("800 → 400 ms", "REST response time, Node.js and MySQL", "Indexing and caching"),
    ]
    for i, (value, label, src) in enumerate(tiles):
        x = [48, 420, 792][i % 3]
        y = [112, 252][i // 3]
        body = (
            rect(x, y, 360, 120, t, rx=14)
            + rect(x + 24, y + 16, 18, 2, t, rx=1, fill=t["accent"], stroke=t["accent"])
            + text(x + 24, y + 62, value, t, size=40, weight=600, fill=t["accent"])
            + text(x + 24, y + 88, label, t, size=14)
            + text(x + 24, y + 108, src, t, size=10, fam="mono", fill=t["dim"])
        )
        b.append(group(round(0.1 + i * 0.08, 2), body))
    return W, H, "Engineering metrics",\
        "Six verified figures: years, apps on stores, concurrent sessions, re-render reduction, store rating, API latency.",\
        "".join(b)


def projects(t):
    W, H = 1200, 476
    b = []
    b.append(text(48, 56, "SELECTED PROJECTS", t, size=11.5, fam="mono", fill=t["muted"], spacing=1.6))
    b.append(text(48, 86, "Shipped products, with figures I can stand behind", t, size=22, weight=600))
    cards = [
        ("LIVE", "Arkmantra", "D2C commerce platform", "React 19 · TypeScript · Supabase",
         [("83", "routes, 75 of them lazy-loaded"), ("292", "commits in the repository"),
          ("15 min", "payment reconciler cycle")]),
        ("ON STORES", "Soul33", "Meditation and community", "React Native · TypeScript · WebSocket",
         [("15,000+", "users"), ("50", "screens across 11 feature areas"),
          ("200+", "concurrent WebSocket sessions")]),
        ("CUSTOMER APP ON PLAY", "Anchor Mart", "Procurement, delivery, web", "React Native · TanStack Query",
         [("110", "Jest test files"), ("46", "Maestro mobile E2E flows"),
          ("Outbox", "idempotent sync when offline")]),
        ("ON STORES", "Yoke Yoga", "Social wellness and classes", "React Native · ZEGOCLOUD · Redux",
         [("4.9", "App Store rating, 4.6 on Google Play"), ("64", "screens across 12 navigators"),
          ("40%", "fewer re-renders on the feed")]),
    ]
    for i, (tag, name, kind, stack, metrics_) in enumerate(cards):
        x = 54 + i * 276
        y = 124
        body = [rect(x, y, 264, 320, t, rx=14)]
        body.append(f'<circle cx="{x + 22}" cy="{y + 28}" r="3.5" fill="{t["accent"]}" class="blink"/>')
        body.append(text(x + 34, y + 32, tag, t, size=10, fam="mono", fill=t["accent"], spacing=1))
        body.append(text(x + 22, y + 74, name, t, size=22, weight=600))
        body.append(text(x + 22, y + 98, kind, t, size=13, fill=t["muted"]))
        body.append(text(x + 22, y + 122, stack, t, size=10, fam="mono", fill=t["dim"]))
        body.append(line(x + 22, y + 142, x + 242, y + 142, t))
        for k, (value, label) in enumerate(metrics_):
            vy = y + 180 + k * 52
            body.append(text(x + 22, vy, value, t, size=24, weight=600))
            body.append(text(x + 22, vy + 20, label, t, size=12.5, fill=t["muted"]))
        b.append(group(round(0.1 + i * 0.1, 2), "".join(body)))
    return W, H, "Selected projects",\
        "Four flagship products, each with its live status and three verified figures.", "".join(b)


VISUALS = [
    ("hero", hero),
    ("architecture", architecture),
    ("ecosystem", ecosystem),
    ("api-flow", api_flow),
    ("realtime", realtime),
    ("offline-data", offline_data),
    ("ai-workflow", ai_workflow),
    ("metrics", metrics),
    ("projects", projects),
]


def snapshot(svg_path, png_path, w, h):
    """Render a static frame with Chrome, at 2x for crisp display."""
    cmd = [
        CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=2",
        f"--window-size={w},{h}", f"--screenshot={png_path}", svg_path.as_uri(),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)


def main():
    static = "--static" in sys.argv
    ASSETS.mkdir(exist_ok=True)
    STATIC.mkdir(exist_ok=True)
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="profile-static-"))
    for name, fn in VISUALS:
        for theme, t in THEMES.items():
            w, h, title, desc, body = fn(t)
            svg = doc(theme, w, h, title, desc, body)
            out = ASSETS / f"{name}-{theme}.svg"
            out.write_text(svg, encoding="utf-8")
            print(f"wrote {out.relative_to(ROOT)}")
            if static:
                frozen = tmp / f"{name}-{theme}.svg"
                frozen.write_text(doc(theme, w, h, title, desc, body, static=True), encoding="utf-8")
                png = STATIC / f"{name}-{theme}.png"
                snapshot(frozen, png, w, h)
                print(f"wrote {png.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
