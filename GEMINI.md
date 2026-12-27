# Haru OChem Web App — Repository Guide (Antigravity & AI OS)

This repository hosts the organic chemistry web app published at `https://haru-ochem.github.io/` directly from the `main` branch (GitHub Pages; do not use `gh-pages`).

## Hard Invariants (Aligned with `CLAUDE.md` & `.github/workflows/check.yml`)

1. **Single-app organization:** Keep only this organic chemistry app in `haru-ochem`. Never push app updates to the legacy redirect repo `uosmk/ochem`.
2. **Preserve user study progress key:** Never rename or break `ochem:state` in client storage; renaming it makes existing users' mobile study history appear lost.
3. **Zero legacy URL leaks:** Before pushing, verify `grep -rn "uosmk.github.io/ochem" --include="*.js" --include="*.html" .` returns zero matches (`build.py` migrates old URLs to the new domain).
4. **Safe Git workflow:** Always run `git fetch` and build on top of the latest `origin/main` so concurrent sessions are never overwritten. **Never force push.**
5. **Existing CI safety net (`.github/workflows/check.yml`):** Every push runs `tools/smoke.py` (Playwright Chromium/WebKit) and `tools/check.sh`. If `tools/smoke.py` fails twice on `main`, CI automatically reverts the commit. Use `[skip ci]` only for pure non-code notes/docs commits.

## Shared AI OS Context

- **Automation Hubs (Google Drive):** `AI_GitHub_Hub` v2.1 (multi-owner 1-min Apps Script bridge using `GITHUB_TOKEN_HARU_OCHEM`), `AI_Notion_Hub`, and `AI_OS_Hub` (`Outbox_Log`).
- **Companion Engine Repo:** `uosmk/ochem-mcp` (offline chemistry calculation MCP engine).
