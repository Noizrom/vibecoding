---
name: deslop
description: Remove AI-generated slop from uncommitted changes without changing behavior. Use after an AI-heavy coding session or when asked to deslop or clean up generated code.
---

Remove AI-generated slop from the current changes (`git diff HEAD` and any untracked files under `src/` or `test/`). Behavior must stay identical.

Remove:
- comments that restate the code or don't match the file's style
- try/catch blocks and null checks on paths that can't fail
- `any` casts and other type workarounds
- helpers, wrappers, and abstractions used only once
- options, logging, or features nobody asked for

Make the smallest edits possible. Delete rather than add. Run `bun test` afterwards and paste the output.
End with a 1-3 sentence summary of what you removed.
