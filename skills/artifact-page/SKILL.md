---
name: artifact-page
description: Build crisp, human-grade standalone HTML artifacts — travel guides with real maps, product comparisons with TCO calculators, data briefs with multi-dimensional SVG charts, interactive explainers, invitations, and profiles. Eliminates AI slop via concrete good-vs-bad references, physical-medium visual worlds, real images/data, atomic domain components, and mandatory visual self-inspection.
---

# Artifact Page

Build standalone HTML pages meant for real humans to read, decide from, and share on both mobile and desktop — not generic AI-slop card templates.

## 1. Three Core Principles

### 1.1 Read the matching `references/` before writing HTML
Do not improvise stripped-down versions from memory. Before writing code, read `references/anti-ai-slop.html` plus the domain component reference that fits the task:
- **Travel & city itineraries**: `references/components-travel.html` (dual-track real maps + full-day multi-waypoint navigation, live + multi-day weather with forecast links, currency/tax-refund converter, booking links, packing checklist)
- **Dining / group shortlists**: `references/components-decision.html` + `references/components-travel.html` (photo filterable catalog + synced map pins)
- **Product buying decisions**: `references/components-decision.html` (above-the-fold verdict cards with real product photos, "differences only" comparison matrix, 3-year TCO & payback calculator)
- **Data briefs / industry research / financial sandboxes / health logs**: `references/components-data.html` (desktop left-controls + right-chart sandbox, waterfall/heatmap/sensitivity, 4-quadrant scatter/dumbbell/dual-axis/trend SVG charts; pure HTML bar charts in `references/charts.html`)
- **Invitations / personal bios / interactive explainers / Office delivery**: `references/components-utility.html` (one-click calendar `.ics` export, `.vcf` contact card + QR, interactive concept demo + collapsible derivation, multi-page deck/sheet preview)
- **3D interactive showcases & full-page structures**: `references/3d.html`, `references/layouts.html`, `references/template.html`, `references/example-trip.html`, `references/example-report.html` (for playable games, load the `artifact-game` skill)

### 1.2 Real visuals and real data — never text-only walls
- **Travel, dining, shopping, invitations, deliverables**: pair distinct, recent, watermark-free real photos (or fitting illustrations) with each section — never reuse the cover photo across cards, and never ship a wall of bare text.
- **Data briefs, research, financial models, health dashboards**: lead with **3–4 distinct SVG visualizations** (scatter, dumbbell, diverging growth bars, waterfall, dual-axis trend) rather than plain prose + one table. Never fake visuals with centered cartoon icons.
- **Minimal tech bios / profiles**: earn trust through crisp typography, real clickable links (GitHub, X, LinkedIn, official site), and subtle 16–20px brand marks.

### 1.3 Direct, substantive, zero AI slop (see `references/anti-ai-slop.html`)
- **Pick a physical-medium visual world**: choose from the 5 visual worlds in `references/anti-ai-slop.html` based on the real-world object the page represents — *darkroom / cinema dark*, *printed tinted-stock poster*, *cool-white Swiss grid*, *warm newsprint / cotton paper*, or *tactile instrument bezel*. Do not default every page to plain white minimal cards.
- **Drop decorative shells**: use a continuous paper surface with whitespace and `1px` rules instead of nested high-radius white cards, oversized two-line SaaS buttons, floating status dots, badge pills over photos, fake wax seals, or fake macOS traffic-light dots.
- **No AI slogans or leaked implementation jargon**:
  - Headlines state facts, numbers, or verdicts — never empty antithesis slogans (e.g., avoid *"Tea chains don't lack stores, they lack good business"* / *「茶饮不缺门店，更缺好生意」*, *"What wins isn't just speed"*).
  - Never expose technical plumbing to readers in visible copy or captions (`OSRM`, `WGS-84`, `GCJ-02`, `Esri`, `Open-Meteo`, `MapLibre`, `localStorage`, `.ics`, `.vcf`, `SVG`).
- **Say each fact once; cut fluff, never practical depth**: even when the user gives a one-line prompt, deliver actionable details they can act on immediately (prices, transit exits + walk minutes, closed days & pitfalls, direct official/booking/ticket/forecast links).
- **Readability & responsive floor**: body `15–17px`, line-height `1.65–1.8`, UI labels `>=13px`, inputs `>=16px` (prevents iOS zoom), touch targets `>=44px`, `flex-wrap: wrap` on tag/button groups, and `html, body { overflow-x: clip }`.

## 2. Real Maps (China / Global Dual-Track)

For pages with real locations and routes, use **MapLibre GL JS 5.1.0** (at most 1 WebGL context per page, `preserveDrawingBuffer: true`, full code in `references/components-travel.html`):
- **Global / Overseas**: **Esri `World_Street_Map`** keyless raster tiles (`server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}`, `CORS: *`) + OSRM road/walk polylines + Google Maps single-stop and full-day multi-waypoint links (`https://www.google.com/maps/dir/?api=1&origin=...&destination=...&waypoints=...`). Avoid OSM official tiles (HTTP 418) and keyless CARTO tiles (watermark).
- **Mainland China**: Amap keyless raster tiles (`webrd0{1..4}.is.autonavi.com`) + GCJ-02 coordinates and real route polylines + Amap navigation deep links (`uri.amap.com`).
- If verified coordinates cannot be obtained, omit the map rather than fabricating coordinates.

## 3. Images & Load Speed

- Download verified real photos locally into the page folder and visually inspect them to confirm zero watermarks, broken aspect ratios, or wrong subjects.
- Compress images to **WebP** before delivery (e.g., via `cwebp`, `ffmpeg`, or Pillow): target `<=120 KB` for covers and `<=60 KB` for card thumbnails, resizing wide images to `<=1080px`.
- Add `fetchpriority="high" decoding="async"` on the hero image, `loading="lazy" decoding="async"` plus explicit `width`/`height` on below-the-fold images, `defer` on heavy scripts, and avoid slow external font chains when system/local stacks suffice.

## 4. Data Integrity Boundaries

- When real personal or proprietary numbers are unavailable, realistic examples may be used if clearly marked once as *"Example"* / *「示例」* — never leave `[Name]` or `XXX` placeholders, and never invent reviews, credentials, awards, sales figures, or headcounts.
- For personal care, medication, or emergency sheets, leave unprovided private fields blank for the user to fill in while keeping public emergency numbers and standard instructions intact.

## 5. Self-Inspection Before Delivery

Never deliver HTML solely by reading your own code:
1. Check inline JavaScript syntax (`node --check`).
2. Render the page in a headless browser at both **mobile (~390px)** and **desktop (~1100px)** widths and visually inspect screenshots for broken images, narrow-screen wrapping/overflow, blank maps or canvases, clipped text, and visual polish.
3. Fix every visual defect found, then re-verify before handing off.
