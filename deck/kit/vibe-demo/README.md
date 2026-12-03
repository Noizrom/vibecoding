# vibe-demo: follow-along kit

Portable markdown config that turns the talk's practices into working agent setup for **OpenCode** or **Google Antigravity**.

| File | Practice | Works in |
| --- | --- | --- |
| `AGENTS.md` | Only tell it what it can't see | OpenCode & Antigravity |
| `.agents/skills/deslop/SKILL.md` | Eliminate AI slop (portable skill) | OpenCode & Antigravity |
| `.agents/skills/security-check/SKILL.md` | Security is not a vibe | OpenCode & Antigravity |
| `.opencode/commands/deslop.md` | `/deslop` slash command | OpenCode |
| `.opencode/agents/reviewer.md` | Read-only fresh-context reviewer | OpenCode |

## Prerequisites

Make sure `git` and `bun` are installed:

```bash
bun --version || curl -fsSL https://bun.sh/install | bash
git --version
```

## Setup (pick one)

**Option A — OpenCode (terminal, zero signup, built-in free models)**

```bash
curl -fsSL https://opencode.ai/v2/install | bash
cd vibe-demo && git init -q && git add -A && git commit -qm "kit" && opencode
```

**Option B — Google Antigravity (IDE / desktop app / `agy` CLI, free tier with Google account)**

1. Install from <https://antigravity.google/download>.
2. Initialize git inside `vibe-demo`:
   ```bash
   cd vibe-demo && git init -q && git add -A && git commit -qm "kit"
   ```
3. Open the `vibe-demo` folder in Antigravity (or run `agy` in the folder).

## Nine steps (matches the slides)

1. **Get the kit** — extract `vibe-demo.tar.gz`, run `git init` + first commit, and open your harness.
2. **Pick a free model** — OpenCode: `/models` (e.g. Big Pickle). Antigravity: select a free-tier Gemini model.
3. **Interview → spec** — OpenCode: `Shift+Tab` to **plan** (read-only), then send:
   `Interview me one question at a time until you could write a spec for a Bun + SQLite URL shortener API.`
   When done, `Shift+Tab` back to **build**: `Write that spec to SPEC.md.`
   *(Antigravity: run `/grill-me` or Planning mode, then save `SPEC.md`.)*
4. **Build test-first** — start a fresh session (`/new` in OpenCode, or new conversation in Antigravity):
   `Implement @SPEC.md test-first. Run bun test and show me the output.`
5. **Run the check yourself** — `!bun test` (or run `bun test` in the integrated terminal).
6. **Checkpoint** — `!git add -A` (creates a save point and stages new files for diff tools).
7. **Remove slop** — OpenCode: `/deslop`. Antigravity: `Run the deslop skill.`
8. **Fresh review** — OpenCode: `Use the reviewer subagent to review my changes.` *(If the free model pinned in `.opencode/agents/reviewer.md` has rotated out, edit or remove its `model:` line.)* Antigravity: open a fresh conversation or subagent and ask it to review your diff against `SPEC.md` (skip style).
9. **Security pass** — `Run the security-check skill.`

**Stuck or looping?** Apply the two-strike rule: `/undo` (or revert in visual diff), read the actual error yourself, narrow the spec, and retry in a fresh session.

> **Privacy note:** Free models change often, and several retain prompts to improve models. Use this demo repo—never paste company code, `.env` files, or secrets.
