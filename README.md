# RainDesk

**A zero-dependency, zero-MP3, 100% offline single-file ambient soundscape mixer & Pomodoro focus timer powered purely by your browser's Web Audio API.**

Open one HTML file — no internet, no account, no ads, no 50 MB audio downloads.

| Everyday Moment | Before (Typical Noise Sites / Apps) | With RainDesk |
| :--- | :--- | :--- |
| **Studying on a flight or weak Wi-Fi** | Streams buffer, fail offline, or require a paid desktop app | Double-click `index.html` — all 6 ambient sounds are synthesized live in your browser |
| **Just want rain + fireplace + a 25-min timer** | Open one tab for YouTube/Noisli, another for a Pomodoro app, dodge pop-ups | Mix 6 sound layers and run a 25/5 or 50/10 focus timer in one calm dark window |
| **Sharing a cozy desk setup or hosting your own** | Maintain audio CDNs, licenses, and build pipelines | Drop one single `index.html` on GitHub Pages or send it to a friend |

![RainDesk Demo](assets/demo.svg)

## Why RainDesk?

Most ambient noise tools are either SaaS websites behind login walls/subscriptions or desktop apps bundled with tens of megabytes of looped `.mp3` files (where you eventually hear the seam).

RainDesk generates every sound **procedurally in real time** using standard Web Audio API noise buffers, resonant filters, and slow LFO modulation:
- **Zero audio files** — the entire app is a single self-contained HTML file (~16 KB).
- **Zero repetition seams** — crackles, ocean swells, and wind gusts evolve continuously.
- **Zero tracking or external requests** — works completely offline and remembers your favorite mix in `localStorage`.

## Quick Start

1. **Open directly in any modern browser** (Chrome, Edge, Safari, Firefox):
   ```bash
   # macOS / Linux / Windows: double-click index.html, or serve locally:
   python -m http.server 8000
   ```
   Then open `http://localhost:8000` and click **Start Soundscape** (or press `Space`).

2. **Run the self-check suite** (verifies zero external URLs, valid SVG demo, and local HTTP serving; expected exit code: `0`):
   ```bash
   python -m unittest -v test_raindesk.py
   ```
   *(If you pass a non-existent file path to `python -m unittest missing_test.py`, it exits with non-zero code `1` as expected.)*

## Features

- **6 Procedural Sound Channels** (independent 0–100% sliders + mute):
  - **Soft Rain** — filtered pink/white noise rainfall wash
  - **Warm Fireplace** — low rumble + randomized warm wood crackles
  - **Ocean Waves** — LFO-modulated surf swells rolling in and out
  - **Night Wind** — sweeping resonant bandpass breeze
  - **Cafe Hum** — warm mid-low room murmur
  - **Deep Focus Drone** — gentle harmonic sine/triangle hum
- **4 One-Click Mood Presets**: `Rainy Study`, `Cozy Cabin`, `Ocean Drift`, `Deep Work`
- **Live Soundwave Visualizer**: real-time `<canvas>` frequency bar spectrum driven by Web Audio `AnalyserNode`
- **Built-in Pomodoro Timer**: `25/5`, `50/10`, and `15/3` presets with a soft Web Audio bell chime when a session finishes
- **Keyboard Shortcuts**: `Space` to play/pause audio, `M` to mute/unmute, `T` to start/pause timer
- **Auto-Saved Mix**: your slider levels and master volume persist automatically in `localStorage`

## Known Limitations

- **Synthesized, not field-recorded**: Web Audio procedural synthesis is great for soft background masking, but it does not replicate real bird calls, thunder claps, or hi-fi studio field recordings.
- **Browser autoplay policy**: Modern browsers block audio until the first user click or keypress, so you must click **Start Soundscape** (or pick a preset) once after opening the page.
- **Mobile screen-lock behavior**: Some mobile browsers suspend `AudioContext` when the screen locks or the tab is backgrounded.
- **No MP3/WAV export**: RainDesk is built for live listening, not offline audio file rendering.

## License

MIT
