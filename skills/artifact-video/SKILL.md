---
name: artifact-video
description: Build short videos, motion infographics, 3D product teardowns, and 3D terrain flythroughs with atomic audio/TTS/render facts and a strict bad-film floor (zero positive templates). Rendering engine (HTML/GSAP, Three.js, native Metal/OpenGL shaders, Python/FFmpeg, 3D DEM) and shot design are chosen freely by the model.
---

# Artifact Video

Give the model atomic audio, TTS, and deterministic video-encoding facts plus a hard bad-film floor—never lock the model into one rendering engine or motion-graphics template. Choose the best renderer for the subject (HTML/CSS/GSAP, Three.js, native GPU/Metal SDF raymarching, Python/matplotlib/PIL, real 3D DEM terrain meshes, or hybrid compositing).

## 1. Atomic Capabilities & Platform Facts (Use On Demand)

- **Neural Voiceover + Word-Level Timestamps**:
  - `edge-tts` provides free, keyless neural voices with word/sentence boundary timestamps across Chinese (`zh-CN-XiaoyiNeural`, `zh-CN-XiaoxiaoNeural`, `zh-CN-YunxiNeural`, `zh-CN-YunyangNeural`, `zh-HK-HiuMaanNeural`, `zh-TW-HsiaoChenNeural`) and English/multilingual (`en-US-AndrewMultilingualNeural`, `en-US-AvaMultilingualNeural`, `en-US-EmmaMultilingualNeural`) voices. High concurrency may hit temporary rate limits; macOS `say` works offline as a fallback.
  - Trim leading/trailing silence (`silenceremove`) and shift timestamps accordingly so narration starts tightly on beat 1.
- **Deterministic Frame-Stepping (When Using HTML / Canvas / WebGL)**:
  - Expose a deterministic `seek(t)` hook (supporting `async seek(t)` for tile/texture loads) and drive rendering frame-by-frame via headless Chromium piped directly into FFmpeg rather than real-time screen capture (prevents dropped frames and clock drift).
  - Encode final output as **H.264 (`libx264`, `-pix_fmt yuv420p`) + AAC + `-movflags +faststart`** so every mobile browser, iOS, Android, and messaging app plays it instantly.
  - Mix voiceover + BGM/SFX with sidechain ducking and normalize integrated loudness around **-16 LUFS** (`loudnorm`) with zero clipping.
- **Native GPU / Custom Pipelines**:
  - On macOS/Apple Silicon or Linux GPU hosts, native `swiftc`/`clang++` (Metal/OpenGL shaders), Python (`numpy`/`PIL`/elevation DEM tiles), image generation, and FFmpeg filtergraphs are all fair game when the subject calls for true 3D lighting, volumetric atmosphere, or continuous 3D terrain.

---

## 2. Unacceptable Bad-Film Floor (Guard the Floor, Never Cap the Ceiling)

Inspect the final encoded `.mp4` before shipping. Any item below fails review and must be fixed:

- **Broken Audio or Playback**:
  - Silent video when narration/audio is expected, black/white/frozen frames, A/V desync, BGM drowning out voiceover or clipping, or non-`h264 (yuv420p) + aac + faststart` streams that fail on mobile.
- **Cheap Shortcut Visuals**:
  - Faking a 3D map flythrough with a tilted flat 2D map or disconnected straight lines; blank/gray missing tiles or exposed terrain mesh edges.
  - Faking a 3D hardware showcase with untextured primitive boxes or crushed pitch-black silhouettes.
  - Stacking SaaS headers, progress bars, and multi-column card grids into a "moving webpage."
  - Using a harsh, monotonous raw sine-wave hum as background music.
- **Typography & Safe-Zone Accidents**:
  - Missing font glyphs (tofu boxes), overlapping subtitles or captions lingering into the next beat/end card, text colliding with the main subject or overflowing 9:16 vertical safe zones (top status area, bottom caption area, right-side action rail), or HUD numbers out of sync with the scene.
- **Leaked Plumbing & Bloated File Sizes**:
  - Rendering raw technical attributions (`Esri`, `Mapzen`, `OpenStreetMap`, `OSRM`, `WGS-84`, `MapLibre`) inside the video frame.
  - Uncontrolled bitrate causing a 15–30s vertical clip to bloat to 40+ MB and stall on mobile (keep short clips lean—typically under ~15 MB).
- **Unverified Delivery**:
  - Shipping without extracting verification keyframe contact sheets from the final `.mp4`, visually inspecting them, and running `ffprobe` to verify video/audio streams, resolution, duration, and codec.
