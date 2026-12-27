---
name: verify
description: Self-verify haru-ochem.github.io web app screens, study state persistence, legacy URL hygiene, Playwright smoke tests, and check.sh before reporting completion.
---
# Verify — `haru-ochem/haru-ochem.github.io`

Run every check below after any JS, HTML, CSS, or content change and include actual command outputs as evidence in the final report.

## 1. Quick Hygiene & Automated Checks

```bash
# 1) Zero legacy domain leaks
grep -rn "uosmk.github.io/ochem" --include="*.js" --include="*.html" . && exit 1 || echo "OK: zero legacy URLs"

# 2) Project check script
sh tools/check.sh

# 3) Headless browser smoke test (requires Playwright)
OCHEM_APP="$PWD" python3 tools/smoke.py
```

## 2. Screens & User Flows to Verify

- Main home screen loads cleanly on desktop and mobile viewports (no uncaught console errors).
- Unit/lesson screen opens, term popups display properly, and practice problems split cleanly on small screens.
- Local preview server check when inspecting visually: `python3 -m http.server 8000` -> open `http://localhost:8000`.

## 3. Boundary Conditions to Break-Test

- `ochem:state` localStorage key remains intact and backward-compatible across reload (never renamed).
- Small mobile viewport (e.g., 375px width / WebKit) renders questions without horizontal overflow.
- Concurrent `origin/main` commits: run `git fetch` before pushing; never force push.

## 4. Pass Criteria

- Zero `uosmk.github.io/ochem` matches in `.js`/`.html`.
- `sh tools/check.sh` and `tools/smoke.py` pass without errors.
- GitHub Actions `.github/workflows/check.yml` (`검사`) succeeds on `main` without triggering auto-revert.
