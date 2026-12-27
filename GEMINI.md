# Haru OChem Web App — Repository & Operating Guide

This repository hosts the organic chemistry web app published at `https://haru-ochem.github.io/` directly from `main` (never `gh-pages`).

## Autonomous Operating Rules

1. **Parallel & safe sequencing:** Split independent tasks in parallel; serialize edits that touch the same file (`app.js`, `index.html`, `lec.js`).
2. **Cloud-first execution:** Run Playwright checks, CI, and remote coding in the cloud (Antigravity Remote Agents / GitHub Actions); reserve local execution only for tasks requiring local hardware.
3. **Minimal interruptions:** Proceed autonomously without asking for routine steps. Pause for explicit approval ONLY before irreversible actions (deletions, force push, production deploy, external transmission).
4. **Verify before reporting done:** Always run `.agents/skills/verify/SKILL.md` (mirrored at `.claude/skills/verify/SKILL.md`) and include real command/CI output as evidence.
5. **Decision gates & concise reports:** Stop only when a real architectural choice is needed (present options + rationale). Keep reports short: **Done / Verified / Remaining / Needs Decision**.

## Hard Invariants (Aligned with `CLAUDE.md` & `.github/workflows/check.yml`)

1. **Single-app organization:** Keep only this organic chemistry app in `haru-ochem`. Never push app updates to legacy `uosmk/ochem`.
2. **Preserve study progress key:** Never rename or break `ochem:state` in client storage.
3. **Zero legacy URL leaks:** Confirm `grep -rn "uosmk.github.io/ochem" --include="*.js" --include="*.html" .` returns zero matches (`build.py` handles migration).
4. **Safe Git workflow:** Always `git fetch` and build on top of latest `origin/main`. **Never force push.**
5. **Existing CI safety net (`.github/workflows/check.yml`):** Every push runs `tools/smoke.py` and `tools/check.sh` (auto-reverts `main` if `smoke.py` fails twice). Use `[skip ci]` only for pure non-code doc/rule commits.

## Shared AI OS Context

- **Automation Hubs (Google Drive):** `AI_GitHub_Hub` v2.1 (multi-owner 1-min Apps Script bridge using `GITHUB_TOKEN_HARU_OCHEM`), `AI_Notion_Hub`, `AI_OS_Hub` (`Outbox_Log`).
- **Companion Engine Repo:** `uosmk/ochem-mcp`.
