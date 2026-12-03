---
description: Remove AI slop from the uncommitted diff without changing behavior
---

Remove AI-generated slop from the current changes. Behavior must stay the same.

Status:
!`git status --short`

Diff:
!`git diff HEAD`

If `git diff HEAD` is empty, inspect any untracked files under `src/` and `test/`.

Remove:
- comments that restate the code or don't match the file's style
- try/catch blocks and null checks on paths that can't fail
- `any` casts and other type workarounds
- helpers, wrappers and abstractions used only once
- options, logging or features nobody asked for

Make the smallest edits possible. Delete rather than add. Run `bun test` afterwards and show the output.
End with a 1-3 sentence summary of what you removed.
