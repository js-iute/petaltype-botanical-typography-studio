# PetalType Studio Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Expand the standalone PetalType page with art direction controls, a motion timeline, reliable export options, shareable reproducible recipes, and distinct botanical looks.

**Architecture:** Keep the zero-dependency single-file canvas app. Extend its render state and controls in `index.html`; use URL hash state for recipe sharing, SVG path serialization for true vector stills, and canvas animation for raster/video outputs. Preserve existing keyboard typing and responsive layout.

**Tech Stack:** HTML, CSS, vanilla JavaScript, Canvas 2D, SVG, browser File/Blob APIs, MediaRecorder.

**Spec:** User request dated 2026-12-05 in the active conversation.

## Global Constraints

- Keep the app as a standalone `index.html` with no runtime package dependencies.
- Preserve typing, Grow/Compose mode switching, existing palettes, motions, and existing export flows.
- New recipe links must restore the same deterministic garden from phrase, palette, motion, seed, and style.
- SVG output must contain vector paths rather than an embedded raster preview.
- Unsupported browser export capabilities must produce a visible explanation and available fallback.

## Review Focus

- Long phrases and tight tracking should remain centered and fit the stage (control/layout task).
- Pausing and scrubbing must not restart or permanently hide the one-time reveal (motion task).
- Transparent and vector output must preserve the chosen canvas size and full phrase (export task).
- Shared recipe values must be validated and malformed hashes must fall back safely (recipe task).
- Dragging flowers on touch and desktop must not hijack phrase typing or panel controls (interaction task).

---

### Task 1: Artwork controls and botanical styles

**Files:** Modify `index.html`.

- [ ] Add labelled controls for type scale, tracking, flower scale, sway strength, motion speed, and style; keep the existing density slider.
- [ ] Make layout sizing account for scale and tracking, and apply flower size and movement settings in the renderer.
- [ ] Add three authored garden looks with distinct stem/flower/detail treatments and include style in generated garden state.
- [ ] Add stable seeded randomness for generated poster letters and their botanical elements.
- [ ] Verify the text still centers and fits at min/max scale and tracking; verify each style changes actual drawn artwork.

### Task 2: Motion preview timeline

**Files:** Modify `index.html`.

- [ ] Add play/pause control and a scrubber with elapsed/duration readout.
- [ ] Separate total reveal elapsed time from cyclic motion phase; pause and scrub update the preview without creating a repeating text reveal.
- [ ] Add reveal-duration control and an export-start selector (`Finished artwork` or `Play reveal`).
- [ ] Verify pause freezes the frame, resume advances it, and scrubbing before/after the reveal shows the corresponding state.

### Task 3: Export and direct manipulation

**Files:** Modify `index.html`.

- [ ] Add transparent PNG and canvas-size presets while retaining 1080 square output.
- [ ] Replace raster-in-SVG output with vector paths for text, stems, leaves, flowers, and decorative details.
- [ ] Make video and frame exports honor selected dimensions and selected export start behavior, with visible progress/errors.
- [ ] Add pointer hit-testing and dragging for generated flower heads; persist offsets in the recipe.
- [ ] Verify frame ZIP integrity, PNG alpha, vector-only SVG content, and drag behavior on pointer events.

### Task 4: Shareable recipes

**Files:** Modify `index.html`.

- [ ] Encode phrase, palette, motion, density, typeface, controls, style, seed, reveal duration, and flower offsets in a versioned URL hash.
- [ ] Restore and validate recipe state on page load; show `Copy recipe link` feedback and retain a reset path.
- [ ] Verify a copied URL restores deterministic art and invalid/oversized hashes safely fall back.

### Task 5: Regression verification

**Files:** Verify `index.html` and focused temporary harnesses (no required runtime dependencies).

- [ ] Run JavaScript syntax validation and HTML structure/unique-ID checks.
- [ ] Run focused checks for renderer settings, one-time reveal, export handlers, ZIP structure, and hash round-trip.
- [ ] Inspect the final diff for duplicated controls/IDs and confirm the original typing flow remains wired.
