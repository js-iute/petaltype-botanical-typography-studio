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

Open [http://localhost:8000](http://localhost:8000). The soundtrack is stored at `assets/music.mp3`. Browsers may require a click or key press before they allow audio playback.

When hosted on Vercel, enable **Web Analytics** in the project's Analytics dashboard to collect page views. The integration uses Vercel's static HTML script and does not add a build step or package dependency.

## Export notes

PNG and SVG exports use the selected canvas size. MP4 export uses fixed-timestamp H.264 encoding when supported by the browser; otherwise the app reports that MP4 is unavailable and the PNG frame sequence remains available.

## Project structure

```text
.
├── assets/
│   ├── mp4-muxer.js
│   └── music.mp3
├── docs/
│   └── project-notes/
│       └── petaltype-studio.md
└── index.html
```

## Technology

PetalType is a zero-dependency browser app built with HTML, CSS, JavaScript, Canvas 2D, and SVG.
