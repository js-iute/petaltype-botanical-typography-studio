# MP4 Video Export Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Replace WebM download with broadly compatible H.264 MP4 export while preserving PNG frame-sequence export.

**Architecture:** Keep deterministic canvas rendering and WebCodecs in `index.html`; add a small ISO BMFF muxer that writes AVC samples using the encoder's decoder configuration. Detect codec support before encoding, retry at 30 fps when 60 fps is unsupported, and leave PNG sequence export as the fallback. Update descriptions and deploy the verified site.

**Tech Stack:** Static HTML/CSS/JavaScript, Canvas 2D, WebCodecs, ISO Base Media File Format (MP4), Vercel static deployment, GitHub repository metadata.

**Spec:** `docs/superpowers/specs/2026-12-07-mp4-video-export-design.md`

## Global Constraints

- No server, build step, or large conversion dependency.
- Preserve fixed-timestamp rendering and PNG/PNG-sequence exports.
- When H.264 encoding is unsupported, report the issue and leave PNG frames available.
- Preserve pre-existing uncommitted changes; do not include unrelated changes in release.
- Publish only to the existing confirmed production target.

## Review Focus

- No AVC configuration metadata from the encoder: fail clearly and do not download a broken file.
- H.264 config supports 30 fps but not 60 fps: retry at 30 fps.
- H.264 unsupported: show a helpful status while keeping PNG sequence export enabled.
- MP4 container timing/sample offsets: ensure samples have monotonic timestamps and a valid `avc1` sample entry.
- Long clips, high-resolution canvases, and encoder queue stalls: retain limits, queue backpressure, and timeout behavior.

---

### Task 1: MP4 container and H.264 encoding

**Files:**
- Modify: `index.html` video encoding/muxing functions around `webmFromFrames`, `encodeWebM`, and `exportVideo`.

**Interfaces:**
- Keep the public UI entry point `exportVideo()` and canvas pipeline `posterFrame()` unchanged.
- Replace `webmFromFrames(...)` with MP4 packaging that accepts encoded AVC samples, dimensions, duration, and fps.
- Require the encoder output callback's AVC decoder configuration record before packaging.

- [ ] Implement ISO BMFF box helpers and a video-only MP4 (`ftyp`, `mdat`, `moov`, `trak`, `stbl`) with AVC sample tables and `avc1`/`avcC` configuration.
- [ ] Configure `VideoEncoder` for an AVC profile and `avc.format: 'avc'`; query support at the selected dimensions/fps and retain queue backpressure and flush timeout.
- [ ] Preserve 60 fps to 30 fps retry and fixed frame timestamps; return an `.mp4` Blob only after all expected samples are encoded and muxed.
- [ ] Update status/error messages and download extension/MIME type to MP4; keep `exportFrames()` and its ZIP download unchanged.
- [ ] Verify unsupported AVC and missing decoder metadata report errors without disabling PNG sequence export.

### Task 2: User-facing descriptions

**Files:**
- Modify: `index.html`, `about.html`, `README.md`, `docs/project-notes/petaltype-studio.md`.

- [ ] Replace references to the WebM export with MP4; describe the browser support limitation and PNG frame-sequence fallback accurately.
- [ ] Preserve unrelated existing local edits in all files.
- [ ] Search the project for remaining user-facing WebM references and ensure the PNG sequence description remains.

### Task 3: Verify and publish

**Files:**
- Modify GitHub repository description through authenticated `gh` only after confirming `origin`.
- Publish the scoped change to the existing production deployment.

- [ ] Run syntax/static checks and an available browser export check, including MP4 playback/mux validation and PNG sequence regression.
- [ ] Inspect `git diff` and stage only MP4-related changes; preserve pre-existing working-tree changes.
- [ ] Update the GitHub repository description to say MP4 only if the authenticated repository matches `origin`.
- [ ] Deploy to the existing production Vercel project after verifying project identity and release contents.
- [ ] Confirm the production URL serves updated copy and report deployment details.
