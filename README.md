<img src="assets/icon.svg" width="64" height="64" alt="">

# From Vibe Coding to Agentic Engineering

Reveal.js slide deck and portable follow-along kit (`OpenCode` + `Google Antigravity`) for a practical knowledge-sharing session.

[![CI](https://github.com/Noizrom/vibecoding/actions/workflows/ci.yml/badge.svg)](https://github.com/Noizrom/vibecoding/actions/workflows/ci.yml)
[![Reveal.js 5.2.1](https://img.shields.io/badge/Reveal.js-5.2.1-262626)](https://revealjs.com/)

## Screenshots

Captured from the running local site. The kit uses an illustrative exercise; no account or real application data was used.

![Desktop title slide with the presentation controls and theme selector](docs/screenshots/deck-desktop.webp)

<img src="docs/screenshots/kit-mobile.webp" width="390" alt="Mobile follow-along kit showing setup prerequisites and the OpenCode option">

## Structure

- `deck/handson/index.html` — hidden hands-on companion deck (not linked from the main deck; `/handons/` redirects to it).
- `deck/index.html` & `deck/style.css` — self-contained Reveal.js presentation (offline fonts, dark/light theme toggle, speaker notes via `S`).
- `deck/kit/index.html` — follow-along web page with prerequisites, OpenCode & Antigravity setup, and copyable prompts.
- `deck/kit/vibe-demo/` — starter kit files (`AGENTS.md`, `.agents/skills/`, `.opencode/`).
- `deck/kit/vibe-demo.tar.gz` — packaged archive of `deck/kit/vibe-demo/`.

The raw research notes contain internal details and are intentionally excluded.

## Run locally

You need Python 3; the presentation has no package installation or build step. The hands-on exercise separately needs Git, Bun, and either [OpenCode](https://opencode.ai/docs/) or [Google Antigravity](https://antigravity.google/download).

```bash
python3 -m http.server 4791 --bind 127.0.0.1 --directory deck

# Rebuild the follow-along archive after editing deck/kit/vibe-demo/
tar -czf deck/kit/vibe-demo.tar.gz -C deck/kit vibe-demo
```

Open <http://127.0.0.1:4791/> for slides or <http://127.0.0.1:4791/kit/> for the exercise. Use the arrow keys to advance and `S` for speaker notes. The slides run without internet access once served locally; model access and installer links need internet.

## Checks

Run `python3 scripts/check_site.py`. It serves the two entry points on loopback, checks their local links and assets, and compares the downloadable archive against the starter kit files.

## Attribution and license

The original presentation and kit have no published license. Vendored [Reveal.js](https://github.com/hakimel/reveal.js) is MIT-licensed. Fraunces, IBM Plex Sans, and JetBrains Mono are distributed under the SIL Open Font License. Their upstream notices are included under `deck/vendor/`. The presentation lists its research sources on the closing slides.
