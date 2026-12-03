<img src="assets/icon.svg" width="64" height="64" alt="">

# From Vibe Coding to Agentic Engineering

Reveal.js slide deck and portable follow-along kit (`OpenCode` + `Google Antigravity`) for a practical knowledge-sharing session.

## Structure

- `deck/index.html` & `deck/style.css` — self-contained Reveal.js presentation (offline fonts, dark/light theme toggle, speaker notes via `S`).
- `deck/kit/index.html` — follow-along web page with prerequisites, OpenCode & Antigravity setup, and copyable prompts.
- `deck/kit/vibe-demo/` — starter kit files (`AGENTS.md`, `.agents/skills/`, `.opencode/`).
- `deck/kit/vibe-demo.tar.gz` — packaged archive of `deck/kit/vibe-demo/`.
- `vibe-coding-source-material.md` — collected research notes and citations.

## Local preview & packaging

```bash
# Serve the deck locally
python3 -m http.server 4791 --directory deck

# Rebuild the follow-along archive after editing deck/kit/vibe-demo/
tar -czf deck/kit/vibe-demo.tar.gz -C deck/kit vibe-demo
```
