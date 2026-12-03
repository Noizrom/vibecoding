---
name: security-check
description: Pre-launch security pass for web apps and APIs. Use before deploying or publishing, or when the user mentions auth, API keys, rate limiting, CORS or row-level security.
---

Check each item. Report pass or fail with file:line evidence. Don't fix anything until the user approves the list.

1. Access control on every route and table (row-level security if the app uses Supabase).
2. No secrets in client code: `VITE_`, `NEXT_PUBLIC_` and `EXPO_PUBLIC_` values ship to every visitor.
3. Login and other abuse-prone endpoints are rate-limited. Real and fake accounts get the same response and timing.
4. Security headers (CSP at least) are set and CORS is not `*`.
5. Every new dependency exists on the registry and is the package you meant (watch for invented names).
6. User input is validated before it reaches the database or the shell.
