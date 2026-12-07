# PetalType Studio Notes

PetalType is a standalone botanical typography studio. It grows plant forms around typed letters and lets people compose, animate, export, and share a phrase-based artwork.

## Product goals

- Keep the experience immediate: typing grows the design without a setup flow.
- Give people hands-on control over typography, plants, color, and movement.
- Make the finished artwork easy to export and share as a reproducible recipe.
- Keep the app lightweight and usable as a static website.

## How it is built

The app lives in `index.html` and has no package or build dependencies. Canvas 2D renders the live composition and animation. SVG export draws vector paths, while browser APIs produce PNG, H.264 MP4, and frame-sequence downloads. MP4 export uses a small local ISO BMFF muxer and requires browser H.264 encoding support; the PNG frame sequence remains available when it is unsupported. Recipe settings are encoded into a URL hash so a shared link can restore the same seeded composition.

The original, generated Romantic-style piano loop is `assets/music.wav`; `scripts/generate_music.py` recreates its stereo piano-like tones using only Python's standard library. Music is off by default on desktop and mobile; the explicit sound toggle starts or stops it. Playback pauses while the page is hidden and resumes when it becomes visible again if music is still enabled. Browsers with Web Audio support use a fade-in and 2x gain; other browsers fall back to the normal media volume.

## Main controls

- **Grow:** type letters to develop a botanical wordmark.
- **Compose:** enter a phrase, choose a motion and garden style, and adjust the artwork.
- **Motion preview:** play, pause, or scrub the animation and set reveal duration.
- **Exports:** save PNG, vector SVG, MP4, or a PNG frame sequence.
- **Recipe link:** copy the current composition settings into a shareable URL.

## Development

Serve the project directory locally with `python3 -m http.server 8000`, then open `http://localhost:8000`. The app is static and can be hosted on any static web host.
