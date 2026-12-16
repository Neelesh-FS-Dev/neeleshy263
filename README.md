<div align="center">

<!-- Animated waving banner -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0d1117,50:7c4dff,100:00e5ff&height=180&section=header&text=Neelesh%20Yadav&fontSize=48&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=React%20Native%20%26%20React%20Developer&descAlignY=60&descSize=18" width="100%" alt="Neelesh Yadav banner" />

<!-- Animated typing headline -->
<a href="https://neeleshyadav.vercel.app">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=28&pause=1000&color=00E5FF&center=true&vCenter=true&width=700&lines=Hi%2C+I'm+Neelesh+Yadav+%F0%9F%91%8B;React+Native+%26+React+Developer;Shipping+mobile+apps+that+20K%2B+people+use;Building+durable+systems%2C+not+demos" alt="Typing SVG" />
</a>

<p>
<img src="https://img.shields.io/badge/Based%20in-Pune%2C%20India-00e5ff?style=flat-square&labelColor=0d1117" />
<img src="https://img.shields.io/badge/Experience-3%2B%20years-7c4dff?style=flat-square&labelColor=0d1117" />
<img src="https://img.shields.io/badge/Apps%20Shipped-10%2B-00ff88?style=flat-square&labelColor=0d1117" />
<img src="https://img.shields.io/badge/Active%20Users-20K%2B-ff6b35?style=flat-square&labelColor=0d1117" />
<img src="https://img.shields.io/badge/Avg%20Rating-4.5%E2%98%85-ffd700?style=flat-square&labelColor=0d1117" />
</p>

<p>
  <a href="mailto:neeleshy263@gmail.com"><img src="https://img.shields.io/badge/Email-neeleshy263%40gmail.com-EA4335?style=flat&logo=gmail&logoColor=white" /></a>
  <a href="https://neeleshyadav.vercel.app"><img src="https://img.shields.io/badge/Portfolio-neeleshyadav.vercel.app-000?style=flat&logo=vercel&logoColor=white" /></a>
  <a href="https://www.linkedin.com/in/neeleshyadav/"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat&logo=linkedin&logoColor=white" /></a>
  <a href="https://github.com/Neelesh-FS-Dev"><img src="https://img.shields.io/badge/GitHub-Follow-181717?style=flat&logo=github&logoColor=white" /></a>
  <a href="https://www.npmjs.com/~neeleshyadav"><img src="https://img.shields.io/badge/npm-@neeleshyadav-CB3837?style=flat&logo=npm&logoColor=white" /></a>
</p>

</div>

---

## 🧭 Dossier

```yaml
name:       Neelesh Yadav
role:       React Native & React Developer
location:   Pune, Maharashtra, India
experience: 3+ years (2.5 FT + 6-mo internship)
company:    EC Info Solutions Pvt. Ltd. (Sep 2023 – Present)
speciality: high-performance cross-platform mobile apps
currently:  shipping production apps, writing OSS, mentoring devs
open-to:    full-time roles & select freelance engagements
```

I'm a React Native engineer who cares about the details people don't ask for — **the 60fps scroll that never drops, the offline sync that actually restores, the chat that reconnects before you notice.** Over the last 3 years I've led end-to-end delivery of **5 production React Native apps** collectively serving **20,000+ active users** on the App Store & Play Store.

I also ship TypeScript-first **open source** (a secure, WebView-free HTML renderer for RN), mentor junior devs, and most evenings you'll find me upgrading RN versions before they hit a `0.x` release candidate.

---

## 🚀 Flagship Projects

<details open>
<summary><b>🧘 Soul33 — The Beacon</b> · <i>Spiritual Wellness & Meditation · 15K+ users · 4.7★</i></summary>

> A full-featured spiritual wellness platform with guided meditations, real-time group chat, a background audio engine, and multilingual content (English, Spanish, Mandarin).

**What I built**
- Scalable Redux store across 6 domain slices (auth, media, downloads, profile, updates, misc)
- Multi-stack navigation: Bottom Tab + Drawer + Auth Stack + 5 feature stacks
- **Real-time WebSocket group chat** — swipe-to-reply, typing indicators, read receipts, audio messages, auto-reconnect with heartbeat monitoring, message dedup, offline sync
- **Audio engine** with `react-native-track-player` — background playback, mini-player overlay across all screens, offline progress sync via AsyncStorage, S3 voice upload with waveform visualisation, per-user download queue
- **New React Native Architecture** migration → **+40% runtime performance**
- 50+ tablet-responsive screens, Firebase Crashlytics / FCM / ATT, production console suppression via Babel

**Stack** · React Native · TypeScript · Redux Toolkit · WebSocket · AWS S3 · Firebase · react-native-track-player

[App Store](https://apps.apple.com/us/app/soul33/id1496751333) · [Play Store](https://play.google.com/store/apps/details?id=com.ecinfosolutions.soul33) · [Website](https://www.soul33.com/the-app)

</details>

<details>
<summary><b>🎥 Yoke Yoga</b> · <i>Social Wellness · Live Streaming</i></summary>

> Reels-style social yoga platform with live classes, creator tools, and gamified insights.

- **ZegoCloud SDK** integration — live streaming with real-time audience chat, viewer management, quality controls
- Reels with intelligent caching + preload across 100+ screens
- Memoisation pass reduced re-renders by ~40% and kept FlatList scroll at a consistent 60fps
- React Native migration **0.72 → 0.79** with zero regression across all platforms

**Stack** · React Native · TypeScript · Redux Toolkit · ZegoCloud · Reanimated · FastImage

</details>

<details>
<summary><b>💄 Barva Skin Therapie</b> · <i>AR Beauty Commerce</i></summary>

> Shopify-powered skincare & beauty app with real-time AR lipstick try-on.

- **AR lipstick try-on** using **VisionCamera + MediaPipe** — cross-platform, no native AR SDK dependency, runs on device
- Full **Shopify Storefront API** integration — products, variants, collections, cart, checkout, customer auth, order history
- Push notifications, dynamic media pipeline, deep-link handling
- RN 0.81.1 + New Architecture enabled from day one

**Stack** · React Native · TypeScript · VisionCamera · MediaPipe · Shopify Storefront API · Reanimated

</details>

<details>
<summary><b>🎮 Culture Max</b> · <i>Card Game & Cultural Content</i></summary>

> Gamified cultural learning app with rewards, analytics, and monetisation.

- Led React Native upgrade **0.72 → 0.81.1** with **New Architecture enabled**
- **Native modernisation**: Android Java → **Kotlin**, iOS Objective-C → **Swift**
- Rewards, gamification, in-app purchases, analytics event pipeline
- Full CI/CD via GitHub Actions cutting deployment time by **60%**

**Stack** · React Native · TypeScript · Kotlin · Swift · Firebase · GitHub Actions

</details>

<details>
<summary><b>📦 @neeleshyadav/react-native-html-renderer</b> · <i>Open Source · npm</i></summary>

> A modern, TypeScript-first HTML renderer for React Native — renders into **100% native views**, no WebView.

- **XSS sanitisation on by default** — strips `<script>`, `<iframe>`, `on*` handlers, `javascript:` / `vbscript:` / `data:text/html` URLs, prototype pollution attempts
- **Automatic dark mode** via `useColorScheme()` with per-tag overrides
- **Full accessibility** — ARIA → RN accessibility props mapping for screen readers
- **LRU caching** — 50 parsed DOM trees + 200 image dimensions, poison-resistant cache keys
- **~118 Jest tests** across 7 suites covering parser, sanitiser, cache, styles, a11y, renderer, utils
- Max DOM depth = 100 prevents stack-overflow attacks; per-node error boundaries keep the rest of the tree rendering

**Stack** · TypeScript · React Native · htmlparser2 · css-to-react-native · Jest · Turborepo · react-native-builder-bob

[npm](https://www.npmjs.com/package/@neeleshyadav/react-native-html-renderer) · [GitHub](https://github.com/Neelesh-FS-Dev/react-native-html-renderer)

</details>

<details>
<summary><b>💸 EquiPay</b> · <i>Offline-First Expense Splitting</i></summary>

> Premium expense-splitting app with a Min Cash Flow settlement engine.

- **Min Cash Flow algorithm** reduces settlement transactions by **up to 70%** — greedy O(n²) that iteratively matches max creditor with max debtor
- Fully offline — no backend, **100% local SQLite (WAL mode)** with singleton connection manager
- **Interactive circular SVG debt graph** with animated directional arrows proportional to debt magnitude
- Three split modes (equal / unequal / percentage) with real-time preview validation
- Multi-user perspective switching — view the app as any member, balances recompute live
- Custom timestamp + base36 ID generator — collision-resistant, human-readable

**Stack** · React Native 0.84 · TypeScript · Zustand · SQLite · Reanimated · React Native SVG

</details>

<details>
<summary><b>💼 SmartJobTracker (ApplyMate)</b> · <i>AI-Assisted Job Tracker</i></summary>

> Offline-first job application tracker with three-mode Smart Import.

- **3-mode Smart Import** — natural language, recruiter email parsing, **on-device OCR** for screenshots
- Dual dashboards: searchable list + Kanban board with instant drag-and-drop status moves
- Analytics suite — response rate, offer rate, weekly applications, status breakdown (bar + pie charts)
- Dual-state architecture: Redux Toolkit for auth + custom global listener pattern for high-frequency job updates

**Stack** · React Native · TypeScript · Redux Toolkit · AsyncStorage · react-native-text-recognition · react-native-chart-kit

[GitHub](https://github.com/Neelesh-FS-Dev/Smartjobtracker)

</details>

<details>
<summary><b>📍 RNGeoFence</b> · <i>Geofence Attendance</i></summary>

> Location-aware attendance app with real-time GPS geofence validation.

- Live distance calculation between user and configured office coordinates with in-zone / out-of-zone state
- `react-native-maps` visualisation with office marker + rendered geofence circle
- Local persistence via AsyncStorage supporting multiple daily sessions
- Clean architecture: screens / components / custom hooks / service layer / design tokens
- Full handling for permission-denied, GPS-disabled, timeout, and error states

**Stack** · React Native · TypeScript · react-native-maps · @react-native-community/geolocation · Custom Hooks

[GitHub](https://github.com/Neelesh-FS-Dev/RNGeoFence)

</details>

<details>
<summary><b>🌿 Netra's Organic</b> · <i>Organic Food E-commerce</i></summary>

> Shopify-powered organic food marketplace with bundle configurator and catering workflows.

- Full Shopify Storefront API — products, variants, cart, checkout, customer accounts
- Bundle configurator for subscription boxes
- Push notifications & order tracking
- FlatList scroll-perf tuning for long catalogues

**Stack** · React Native · TypeScript · Redux Toolkit · Shopify Storefront API · Firebase

</details>

---

## 🛠 Tech I Reach For

```
  MOBILE  ████████████████████  React Native · TypeScript · Reanimated · Redux Toolkit
          ████████████████████  New Architecture · VisionCamera · react-native-track-player
          ███████████████████░  React Navigation · MMKV · AsyncStorage · Gesture Handler

  WEB     ████████████████░░░░  React.js · Next.js · Vite · Tailwind CSS
          ██████████████░░░░░░  Framer Motion · Shadcn/UI · Radix

  BACKEND ██████████████░░░░░░  Node.js · REST · GraphQL · WebSockets
          ████████████████░░░░  Firebase (Auth, Firestore, Functions, Crashlytics, FCM)
          ██████████████░░░░░░  Shopify Storefront API · ZegoCloud · AWS S3 / Lambda

  NATIVE  ████████████░░░░░░░░  Kotlin · Swift · Java · Objective-C (bridging)

  DEVOPS  ████████████████░░░░  GitHub Actions · Fastlane · Xcode · Android Studio
          ██████████████░░░░░░  Vercel · App Store Connect · Play Console
```

---

## 📐 How I Work

- **Ship first, polish forever.** Production > perfect.
- **Own the full stack of the feature.** Architecture, UI, state, API contract, release notes — all mine.
- **Performance is a feature.** `React.memo` / `useMemo` / `useCallback` aren't cargo cult — measure with Flipper, verify 60fps, ship.
- **Types pay rent.** TypeScript strict. No `any`. Discriminated unions over optional flags.
- **CI owns the release button.** Manual `./gradlew bundleRelease` is a smell.
- **Read the migration guide.** Then read it again before the `upgrade-helper` diff.

---

## 📊 By the Numbers

<div align="center">

| Metric | Value |
| :----- | :---- |
| 📱 Production apps shipped | **10+** |
| 👥 Combined active users | **20,000+** |
| ⭐ Average store rating | **4.5+** |
| ⚡ Re-renders reduced | **40%** |
| 🚀 Deploy time cut | **60%** |
| 🌐 API latency improved | **800ms → 400ms** |
| 🎓 Developers mentored | **100+** |
| 💻 React Native migrations led | **3** (0.72 → 0.79 → 0.81.1) |
| 📦 npm packages maintained | **1 (active)** |

</div>

---

## ⚡ Live Data

<div align="center">

<img src="https://img.shields.io/github/followers/Neelesh-FS-Dev?label=Followers&style=for-the-badge&logo=github&labelColor=0d1117&color=00e5ff" />
<img src="https://img.shields.io/github/last-commit/Neelesh-FS-Dev/which-bin?label=which-bin%20last%20commit&style=for-the-badge&labelColor=0d1117&color=7c4dff" />
<img src="https://img.shields.io/github/last-commit/Neelesh-FS-Dev/travel-planner?label=travel-planner%20last%20commit&style=for-the-badge&labelColor=0d1117&color=00ff88" />

<br /><br />

<!-- LIVE:START -->
| Project | Stack | Last pushed |
| :-- | :-- | :-- |
| [which-bin](https://github.com/Neelesh-FS-Dev/which-bin) | Python | 2026-12-04 |
| [good-window](https://github.com/Neelesh-FS-Dev/good-window) | Go | 2026-12-04 |
| [travel-planner](https://github.com/Neelesh-FS-Dev/travel-planner) | TypeScript | 2026-12-04 |
| [youtube-video-downloader](https://github.com/Neelesh-FS-Dev/youtube-video-downloader) | TypeScript | 2026-11-19 |
| [RNGeoFence](https://github.com/Neelesh-FS-Dev/RNGeoFence) | TypeScript | 2026-04-13 |
| [Smartjobtracker](https://github.com/Neelesh-FS-Dev/Smartjobtracker) | TypeScript | 2026-04-04 |

<sub>Auto-refreshed 2026-12-16 04:19 UTC by GitHub Actions</sub>
<!-- LIVE:END -->

</div>

---

## 🐍 Contribution Snake

<div align="center">

<!-- Generated daily by .github/workflows/snake.yml (Platane/snk) -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Neelesh-FS-Dev/neeleshy263/output/github-contribution-grid-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Neelesh-FS-Dev/neeleshy263/output/github-contribution-grid-snake.svg" />
  <img alt="Snake eating my contribution graph" src="https://raw.githubusercontent.com/Neelesh-FS-Dev/neeleshy263/output/github-contribution-grid-snake.svg" />
</picture>

</div>

---

## 📈 GitHub

<div align="center">

<img src="https://github-readme-stats.vercel.app/api?username=Neelesh-FS-Dev&show_icons=true&theme=tokyonight&hide_border=true&bg_color=0d1117&title_color=00e5ff&icon_color=7c4dff" height="165" />
<img src="https://github-readme-stats.vercel.app/api/top-langs/?username=Neelesh-FS-Dev&layout=compact&theme=tokyonight&hide_border=true&bg_color=0d1117&title_color=00e5ff" height="165" />

<br />

<img src="https://streak-stats.demolab.com?user=Neelesh-FS-Dev&theme=tokyonight&hide_border=true&background=0d1117&ring=00e5ff&fire=ff6b35&currStreakLabel=00e5ff" height="165" />

<br /><br />

<img src="https://github-profile-trophy.vercel.app/?username=Neelesh-FS-Dev&theme=tokyonight&no-frame=true&no-bg=true&column=7&margin-w=8" />

<br /><br />

<img src="https://github-readme-activity-graph.vercel.app/graph?username=Neelesh-FS-Dev&theme=tokyo-night&hide_border=true&bg_color=0d1117&color=00e5ff&line=7c4dff&point=ff6b35" width="95%" />

</div>

---

## 🧪 Currently Exploring

- 🏗️ **Reusable RN component library** — Reanimated + TypeScript + Storybook
- 📦 Expanding **@neeleshyadav/react-native-html-renderer** with SSR-compatible hydration
- 🐍 **FastAPI** — adding typed Python backends to my toolchain
- 🧠 **AI SDK on Vercel** — gateway + tool calling for AI-powered app features
- 🦀 Tinkering with **Rust** for RN native modules (JSI + TurboModules)

---

## 🧩 Open Source

- 📦 [**@neeleshyadav/react-native-html-renderer**](https://www.npmjs.com/package/@neeleshyadav/react-native-html-renderer) — Modern, secure, WebView-free HTML renderer for React Native. TypeScript-first, ~118 tests, automatic dark mode, full accessibility.
- 🧭 [**RNGeoFence**](https://github.com/Neelesh-FS-Dev/RNGeoFence) — Reference architecture for geofence-based attendance in RN.
- 💼 [**Smartjobtracker**](https://github.com/Neelesh-FS-Dev/Smartjobtracker) — Offline-first job tracker with on-device OCR.
- 💸 [**EquiPay**](https://github.com/Neelesh-FS-Dev/EquiPay) — Min Cash Flow settlement engine + SQLite.

---

## 📫 Let's Connect

<div align="center">

**Open to new roles & freelance — let's build something people love to use.**

<br />

<a href="mailto:neeleshy263@gmail.com"><img src="https://img.shields.io/badge/-neeleshy263%40gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white" /></a>
<a href="https://neeleshyadav.vercel.app"><img src="https://img.shields.io/badge/-Portfolio-000?style=for-the-badge&logo=vercel&logoColor=white" /></a>
<a href="https://www.linkedin.com/in/neeleshyadav/"><img src="https://img.shields.io/badge/-LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" /></a>

<br /><br />

<img src="https://komarev.com/ghpvc/?username=Neelesh-FS-Dev&label=Profile+views&color=00e5ff&style=flat-square" alt="Profile views" />

<br /><br />

<sub><i>"Shipped beats perfect, but shipped-and-documented beats shipped."</i></sub>

</div>

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:00e5ff,100:7c4dff&height=110&section=footer&animation=twinkling" width="100%" alt="footer wave" />
