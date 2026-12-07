# PetalType — Botanical Typography Studio

PetalType turns a phrase into a small animated garden. Type letters to grow vines and flowers, then shape the composition with botanical styles, seasonal palettes, motion controls, and shareable recipes.

## Features

- Grow botanical lettering as you type, or compose a phrase as a poster.
- Adjust type scale, letter spacing, flower size, plant density, sway, speed, and reveal timing.
- Choose from seasonal colorways and three garden styles.
- Preview, pause, and scrub motion; drag flowers to rearrange the composition.
- Export artwork as PNG or vector SVG, and motion as MP4 or a PNG frame sequence.
- Copy a recipe link to share and recreate a composition.
- Listen to the included looping soundtrack, with a music toggle.

[http://petaltype.vercel.app]

## Run locally

PetalType has no build step or package dependencies. Serve the project directory over HTTP:

```sh
git clone https://github.com/js-iute/petaltype-botanical-typography-studio.git
cd petaltype-botanical-typography-studio
python3 -m http.server 8000
```

Open [http://localhost:8000](http://localhost:8000). PetalType's original, Romantic-era-inspired piano loop is stored at `assets/music.wav`; music is off by default, and the music toggle starts or stops it. Playback pauses while the page is hidden and resumes when it becomes visible again if music is still enabled. Browsers with Web Audio support apply a gentle fade-in with 2x gain; other browsers play at their normal maximum level.

The site uses Google Analytics and Vercel Web Analytics for usage metrics. See the [analytics disclosure](about.html#site-analytics) for details.

## Export notes

PNG and SVG exports use the selected canvas size. MP4 export uses fixed-timestamp H.264 encoding when supported by the browser; otherwise the app reports that MP4 is unavailable and the PNG frame sequence remains available.

## Project structure

```text
.
├── assets/
│   ├── mp4-muxer.js
│   └── music.wav
├── scripts/
│   └── generate_music.py
├── docs/
│   └── project-notes/
│       └── petaltype-studio.md
└── index.html
```

## Technology

PetalType is a zero-dependency browser app built with HTML, CSS, JavaScript, Canvas 2D, and SVG.
