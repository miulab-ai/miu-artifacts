# Miu Artifacts

English | [简体中文](README.zh-CN.md)

Three lightweight, zero-dependency Agent Skills (`artifact-page`, `artifact-game`, and `artifact-video`) built around a single lesson from running 15+ same-model benchmarks:

> **Give frontier models atomic platform facts and a hard bad-example floor — never rigid positive templates.**

In v1 we shipped 14 positive HTML reference templates (~192 KB) with preset layouts and fixed palettes. Same-model testing showed those positive templates capped the model's ceiling: pages converged toward the same handful of layouts, and rigid video templates forced flat 2D maps and browser slides instead of true 3D GPU rendering.

In v2 we deleted all 14 positive HTML templates (**-92% skill footprint**), added `artifact-video`, and kept only:
1. **Atomic platform & tooling facts** (China GCJ-02 vs overseas WGS-84 map tiles, Matter.js/Three.js, sprite-sheet normalization, free neural TTS with word timestamps, deterministic FFmpeg H.264/AAC encoding).
2. **Concrete bad-example floors** (including the "Blue SaaS Dashboard" AI-slop fingerprint, iOS WKWebView 15fps traps, and fake-3D map/hardware video shortcuts).
3. **Mandatory headless visual verification** before delivery.

Full engineering note, telemetry charts, interactive before/after sliders, and playable demos: **[How to Get AI to Build Good Artifacts](https://miulab.ai/artifacts/)**

## Install

Works with Claude Code, Codex, Antigravity, Cursor, OpenClaw, and any agent that reads `SKILL.md`.

```bash
npx skills add miulab-ai/miu-artifacts
```

Or copy manually:

```bash
git clone https://github.com/miulab-ai/miu-artifacts.git
cp -R miu-artifacts/skills/artifact-page ~/.agents/skills/
cp -R miu-artifacts/skills/artifact-game ~/.agents/skills/
cp -R miu-artifacts/skills/artifact-video ~/.agents/skills/
```

## What Unshackling Unlocks (Pages + Games + 3D Video)

Once positive templates were removed, the exact same model autonomously picked Metal GPU SDF raymarching for a 3D hardware teardown, continuous 3D DEM terrain + 3D pins + neural voiceover for a Western Sichuan road-trip flythrough, and custom Shanghai Bund rooftop art for a mobile cat-catching game:

![3D hardware teardown video, 3D Sichuan terrain flythrough video, and Shanghai Bund rooftop cat game](docs/showcase-v2-3modal.jpg)

- **Watch live 3D videos & play new demos**: [miulab.ai/artifacts/#unshackled-en](https://miulab.ai/artifacts/#unshackled-en)
- **Playable games**: [Bund Rooftop Cat Catcher ↗](https://miulab.ai/artifacts/demos/zh/games/bund-cat/) · [Party Card Club ↗](https://miulab.ai/artifacts/demos/zh/party-cards/) · [Merge Cats ↗](https://miulab.ai/artifacts/demos/en/games/merge-cats/) · [Midnight Ramen Stand ↗](https://miulab.ai/artifacts/demos/en/games/survivor/) · [Golden Hour Coastal Run ↗](https://miulab.ai/artifacts/demos/en/games/coastal-drive/)

## 4 Real Page Before / After Comparisons

Every pair below is live and interactive on `miulab.ai` — open both sides, drag sliders, and resize to phone width:

### 1. Product Buying Guide (Home Espresso Machines)
- **Before**: Dark hero banner, five pill nav links, four KPI boxes, and two preamble paragraphs push real machine photos past 1,190px.
- **After**: Opens straight into real machine photos, prices, one pro/con, a diff-only spec table, and a 3-year total-cost calculator.
- **Live demos**: [Before ↗](https://miulab.ai/artifacts/demos/en/espresso-before/) · [After ↗](https://miulab.ai/artifacts/demos/en/espresso-after/)

![Espresso buying guide before and after](docs/en/compare-espresso.jpg)

### 2. Event Invitation (30th Birthday Winter Supper)
- **Before**: Four nested white cards floating on dark pine, a badge stamped over the photo, a fake wax seal, and raw `.ics` copy on buttons.
- **After**: One continuous cotton-paper sheet, crisp hairline rules, unobstructed candlelit photo, and clean calendar export.
- **Live demos**: [Before ↗](https://miulab.ai/artifacts/demos/en/invite-before/) · [After ↗](https://miulab.ai/artifacts/demos/en/invite-after/)

![Winter supper invitation before and after](docs/en/compare-invite.jpg)

### 3. Interactive Concept Explainer (Transformer Self-Attention)
- **Before**: Fake macOS traffic-light dots, colorful Q/K/V pills, and a nested lab box bury the first diagram below a full screen.
- **After**: Clickable tokens and attention arcs directly below the title, with matrix derivation tucked inside `<details>`.
- **Live demos**: [Before ↗](https://miulab.ai/artifacts/demos/en/attention-before/) · [After ↗](https://miulab.ai/artifacts/demos/en/attention-after/)

![Self-Attention explainer before and after](docs/en/compare-attention.jpg)

### 4. Interactive Financial Model (Single-SKU P&L Sandbox)
- **Before**: Duplicated KPI summaries push the sensitivity heatmap off-screen whenever you drag sliders.
- **After**: Zero KPI duplication; 10 sliders stay pinned on the left while the waterfall chart and Return × ROI heatmap update beside them.
- **Live demos**: [Before ↗](https://miulab.ai/artifacts/demos/en/pnl-before/) · [After ↗](https://miulab.ai/artifacts/demos/en/pnl-after/)

![Single-SKU P&L model before and after](docs/en/compare-pnl.jpg)

## What's Inside

| Skill | Files | Focus |
| --- | --- | --- |
| `artifact-page` | [`SKILL.md`](skills/artifact-page/SKILL.md) | Dual-track China/overseas map tile facts, WebP hygiene, optional brand contrast rules, Blue SaaS Dashboard anti-pattern & bad-example floor, 390px/1100px visual verification |
| `artifact-game` | [`SKILL.md`](skills/artifact-game/SKILL.md) · [`sprite_normalize.py`](skills/artifact-game/scripts/sprite_normalize.py) | Matter.js 2D, Three.js 3D WebGL, sprite-sheet grid slicing & baseline anchor normalization, iOS WKWebView 60fps & touch/state redlines |
| `artifact-video` | [`SKILL.md`](skills/artifact-video/SKILL.md) | Free neural TTS + word timestamps (`edge-tts`), deterministic frame-stepping + H.264/AAC/-16 LUFS encoding, free choice of renderer (HTML/GSAP, Metal GPU shaders, 3D DEM), bad-film floor |

## License

[MIT](LICENSE)
