# Haru OChem Web App — Repository & Operating Guide

This repository hosts the organic chemistry web app published at `https://haru-ochem.github.io/` directly from `main` (never `gh-pages`).

## Autonomous Operating Rules

1. **Parallel & safe sequencing:** Split independent tasks in parallel; serialize edits that touch the same file (`app.js`, `index.html`, `lec.js`).
2. **Cloud-first execution:** Run Playwright checks, CI, and remote coding in the cloud (Antigravity Remote Agents / GitHub Actions); reserve local execution only for tasks requiring local hardware.
3. **Minimal interruptions:** Proceed autonomously without asking for routine steps. Pause for explicit approval ONLY before irreversible actions (deletions, force push, production deploy, external transmission).
4. **Verify before reporting done:** Always run `.agents/skills/verify/SKILL.md` (mirrored at `.claude/skills/verify/SKILL.md`) and include real command/CI output as evidence.
5. **Decision gates & concise reports:** Stop only when a real architectural choice is needed (present options + rationale). Keep reports short: **Done / Verified / Remaining / Needs Decision**.

## Repository Rules

All rules for this repository live in one file: read [`CLAUDE.md`](CLAUDE.md) first and follow it (deploy from `main`, keep the `ochem:state` key, `git fetch` first, never force push, run `sh tools/check.sh` before pushing). Add or change rules there, not here.

## Shared AI OS Context

- **Automation Hubs (Google Drive):** `AI_GitHub_Hub` v2.1 (multi-owner 1-min Apps Script bridge using `GITHUB_TOKEN_HARU_OCHEM`), `AI_Notion_Hub`, `AI_OS_Hub` (`Outbox_Log`).
- **Companion Engine Repo:** `uosmk/ochem-mcp`.
