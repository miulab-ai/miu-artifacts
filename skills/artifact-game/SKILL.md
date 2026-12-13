---
name: artifact-game
description: Build playable, high-juice 2D physics, one-thumb action/survivor, puzzle/card, and 3D WebGL HTML5 mini-games that run at 60fps on both mobile (including iOS WKWebView) and desktop. Includes game-feel primitives (hitstop, trauma² screen shake, squash-and-stretch springs, object pools, pentatonic Web Audio synth), Matter.js 2D physics, Three.js 3D WebGL, sprite-sheet workflows, and mandatory visual/runtime verification.
---

# Artifact Game

Build standalone HTML5 games that feel alive in 3 seconds on both phones and desktops — no text tutorials, no floaty hand-rolled physics, and no 15fps mobile WebView stalls.

## 1. Read the Matching `references/` First

Before writing game code, read `references/game-juice.html` plus the engine reference for your genre:
- **Core game feel, synth audio, one-thumb controls & local bests**: `references/game-juice.html` (fixed-timestep loop, hitstop freeze frames, quadratic `trauma²` screen shake, squash-and-stretch springs, zero-GC particle/floating-text object pools, pentatonic ascending Web Audio synthesizer, floating thumbstick)
- **2D rigid-body physics, merge & tabletop games**: `references/game-physics-2d.html` (Matter.js fixed step + safe post-collision merge queue, visual spring deformation decoupled from physics bodies, aim guide & drop projection, danger-line grace countdown, layered character rendering + evolution strip)
- **3D WebGL driving, runners & spatial puzzles**: `references/game-3d-webgl.html` (Three.js ES Module, sunset sky shader + `FogExp2`, pooled infinite road/scenery, smooth chase camera + dynamic sprint FOV, live auto-cruise on frame 1)

## 2. Engine Selection & Mobile 60fps Redlines

- **2D rigid-body physics**: use **Matter.js 0.20** (`https://cdn.jsdelivr.net/npm/matter-js@0.20.0/build/matter.min.js` or a self-hosted copy) for stacking, rolling, merging, throwing, or billiards — do not hand-write brittle collision math.
- **3D WebGL**: use **Three.js 0.174 ES Module** (`https://cdn.jsdelivr.net/npm/three@0.174.0/build/three.module.min.js` or a matched self-hosted pair of `three.module.min.js` + `three.core.min.js`). Always set `preserveDrawingBuffer: true` and clamp `renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2))`.
- **High-frequency action / survivor / bullet-hell / card games**: native Canvas 2D with `dpr = Math.min(devicePixelRatio || 1, 2)` and pre-allocated object pools (enemies, bullets, pickups, particles, floating text) to avoid GC frame drops.
- **Mobile WebView (especially iOS WKWebView / WeChat) 60fps & fast-load rules**:
  - Inline all game logic and procedural art into a single `index.html` (beyond the engine CDN/cache script, avoid chained blocking `.js` files).
  - **Never call `ctx.shadowBlur`, `ctx.clip(new Path2D(...))`, or per-entity `createRadialGradient` / `new Path2D` inside `requestAnimationFrame`**. Pre-render static character layers, glows, or clipped shapes onto offscreen canvases once at startup, and blit them with `ctx.drawImage` every frame.

## 3. Art Direction & Game Feel (Juice)

- **Pick the right visual route for the art style**:
  - **Layered procedural Canvas art**: radial shading, crisp outlines, and reactive facial/state expressions (blinking, startled on collision, smiling on merge) — ultra-light bundle, razor-sharp silhouettes, lively characters.
  - **Transparent AI sprite sheets**: when rich illustration styles (cel-shaded, pixel art, storybook, felt/craft, card portraits) fit better, generate a single 2K transparent 3×3 sprite sheet in one call for consistent art direction, slice by alpha bounding boxes into transparent WebP sprites, and draw on Canvas.
- **Zero-text onboarding & 3-second clarity**: frame 1 renders a live, playable world with visual affordances (evolution strip, aim guide, auto-cruise) — never bury the start behind a paragraph of rules.
- **Multi-layer feedback**: every key action triggers at least three synchronized layers — squash/stretch or hit-flash + pooled particles/shockwave/floating text + `trauma²` shake & 3–5 frame hitstop (big merges, boss kills, near-misses) + pitch-ascending pentatonic Web Audio sound (with a mute toggle).
- **Tight replay loop**: 15–60 second rounds or crisp upgrade beats (3-choice roguelike cards, combo multipliers, danger-line countdowns), with zero-latency one-tap restart.

## 4. One-Thumb Mobile Portrait Ergonomics

- Lock `touch-action: none` and `overscroll-behavior: none` to prevent browser pull-to-refresh and double-tap zoom.
- Design for one thumb: floating touch joystick anywhere on screen, drag-to-aim and release, or swipe steering — offset input zones so the player's finger never covers the hero. Add keyboard (`WASD` / arrows / `Space`) for desktop automatically.
- Render a complete live scene on frame 1 (never a black screen or empty canvas). For score sharing, generate a dynamic Canvas result card on the game-over overlay.

## 5. Verification Before Delivery

1. Extract inline JS and syntax-check with `node --check`.
2. Render and visually inspect screenshots at both mobile (~390px) and desktop (~1100px) widths to verify frame-1 scene rendering, HUD spacing, no horizontal overflow, and zero blank canvases.
3. Play-test live interactions in a browser (input, scoring, audio toggle, restart) before delivering.
