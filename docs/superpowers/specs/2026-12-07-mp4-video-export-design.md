# MP4 Video Export Design

## Intent
Replace the WebM video download with MP4 so exported motion is easier to attach and play across desktop and mobile software.

## Goals and constraints
- Preserve the existing deterministic, fixed-timestamp rendering and PNG/PNG-sequence export behavior.
- Encode H.264 and package the frames as MP4 in the browser, without a server or a large runtime conversion dependency.
- Detect unsupported H.264/MP4 browser configurations and explain that MP4 is unavailable, leaving the PNG frame-sequence export as the fallback.
- Update user-facing format references in the app, About page, README, project notes, and GitHub repository description where authorized/configurable.
- Preserve existing unrelated uncommitted work in the checkout.
- Publish the requested changes to the existing production site after verification; keep deployment target and account consistent with the existing Vercel project.

## Approaches
1. **Browser H.264 + MP4 muxing, with PNG sequence fallback (recommended).** Fits the static app, supports fixed timestamps, and avoids a heavy phone-side conversion. H.264 support is browser/device dependent, so unsupported configurations retain the PNG sequence option.
2. **Keep WebM alongside MP4.** Broader codec choice, but retains the attachment compatibility problem and adds UI complexity.
3. **Convert through a bundled/server converter.** Can widen format support but adds significant download, memory, infrastructure, or hosting requirements for this static zero-dependency app.

## Implementation calls
- Use `VideoEncoder` with supported AVC/H.264 configuration and a lightweight in-page MP4 muxer; retain the existing 60-to-30-fps retry where supported.
- Keep the PNG frame-sequence export intact as the compatibility fallback; do not silently create another format when MP4 is unsupported.
- Verify export capability and build behavior before a production release. Update the GitHub repository description only if authenticated and the exact existing repository is confirmed.
