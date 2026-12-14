---
name: artifact-page
description: Build standalone HTML pages, data briefs, guides, calculators, and interactive explainers with atomic platform facts, concrete AI-slop anti-patterns (floor only, zero positive templates), and headless dual-viewport visual verification. Visual direction, layout, and interaction are decided freely by the model for each topic.
---

# Artifact Page

Give the model atomic platform facts and a hard bad-example floor—never a rigid layout template or fixed palette menu. Visual direction, typography, color world, and interaction architecture belong to the model for each specific topic.

## 1. Atomic Platform Facts (Use On Demand)

- **Real Maps (MapLibre GL 5.1.0)**:
  - Library: `maplibre-gl@5.1.0` (`maplibre-gl.css` + `maplibre-gl.js` deferred; set `preserveDrawingBuffer: true` if capturing screenshots).
  - **Mainland China (GCJ-02)**: AMap keyless raster tiles `https://webrd0{1..4}.is.autonavi.com/appmaptile?lang=zh_cn&size=1&scale=2&style=8&x={x}&y={y}&z={z}` (satellite `webst01.is.autonavi.com/appmaptile?style=6&...`) + AMap navigation deep links (`uri.amap.com`).
  - **Outside China (WGS-84, never AMap)**: Esri keyless `World_Street_Map` / `World_Imagery` tiles (`https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}`, `CORS: *`) + OSRM routes + Google Maps links. Avoid OSM official tiles (HTTP 418 without custom UA), CARTO (missing-key watermarks), and remote OpenFreeMap vector styles (frequent timeouts).
- **Real Media & Payload Hygiene**:
  - Use real photos for physical products, venues, travel spots, and invitations, or purposefully generated visual assets—verify every image visually after download/generation.
  - Compress images to WebP (e.g., max width 1080–1200px, quality ~76) before shipping so mobile pages open immediately.
- **Optional Brand Reference (Never Mandatory)**:
  - If your team or workspace provides a brand palette, treat it as an optional reference only—always prioritize the palette that fits the subject matter best. Enforce high contrast on bright/pastel accents (dark text on bright/warm light fills, never white text on lime/cream).
- **Mandatory Dual-Viewport Self-Check**:
  - Check inline JS syntax (`node --check`).
  - Render the finished page in a headless browser at **both mobile (`390px`) and desktop (`1100px`)** widths, verify zero console/page errors, zero broken images (`naturalWidth === 0`), zero horizontal overflow, and readable chart labels, then **visually inspect the rendered screenshots** before delivery.

---

## 2. Unacceptable Bad-Example Floor (Guard the Floor, Never Cap the Ceiling)

Any output hitting any item below fails review and must be fixed before delivery:

- **AI-Slop Copy & Leaked Plumbing**:
  - Hollow antithesis slogans ("It's not just about X, it's about Y" / 「不缺 X，更缺 Y」 / 「决定胜负的，不只是 X」); repetitive defensive disclaimers under every section.
  - Technical plumbing leaked into user-facing copy, captions, or button labels (`OSRM`, `WGS-84`, `GCJ-02`, `Esri`, `Open-Meteo`, `MapLibre`, `localStorage`, `.ics`, `.vcf`, `SVG`).
  - Fabricated dates, fake reviews, invented coordinates, or leftover `[Name]` / `XXX` placeholders.
- **Cheap AI Shells & the "Blue SaaS Dashboard" Anti-Pattern**:
  - Light cool-gray backdrop (`#F4F6FA` / `#F5F7FB`) topped with 3–4 equal-width rounded white KPI cards (stuffed with mini sparklines + colored delta arrows) over more nested rounded white cards (cards inside cards).
  - Defaulting lazily to saturated platform blue/indigo (`#2563EB` / `#3B82F6` / `#4F46E5`) for primary buttons, sliders, or a giant electric-blue/purple gradient hero KPI card with white text and fake ring gauges.
  - Pastel pink/purple/teal/orange rounded icon squares pinned to every row, scattered colored status pills (`High ↑`, `Alert`), or an unrequested B2B app navbar (blue square logo + underlined tabs + fake user avatar circle).
  - Unrequested hero eyebrow pills, status dots or fake wax seals stamped over photos, fake macOS traffic-light window dots, bloated two-line gradient CTA buttons, white text on bright/light fills, or forcing every unrelated topic into one repetitive theme.
- **Hollow Content Shells**:
  - Travel guides, buying guides, dining shortlists, or invitations delivered as walls of text with no real imagery, missing prices/routes/practical pitfalls, or dead links.
  - Data briefs degraded into prose plus one bare table, or a cartoon icon masquerading as a chart.
- **Mobile & Chart Accidents**:
  - Scaling a wide fixed-`viewBox` SVG down onto a `390px` phone screen until labels shrink to illegible 4–5px ant text (chart text must remain ≥10px effective rendered size at `390px`).
  - Open polyline `<path>` missing `fill="none"` (rendering as a solid filled blob).
  - Broken or watermarked images, awkward cropping, horizontal overflow at `390px` or `1100px`, tiny unclickable touch targets, duplicate DOM `id`s, console errors, or shipping without rendered screenshot inspection.
