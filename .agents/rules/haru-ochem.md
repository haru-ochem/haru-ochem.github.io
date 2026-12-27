---
trigger: always_on
description: Enforce haru-ochem.github.io deployment, ochem:state persistence, legacy URL checks, and safe git/CI rules.
---

# Haru OChem Safety Rules

- Deploy exclusively from `main` (`https://haru-ochem.github.io/`); never create or deploy to `gh-pages`.
- Never rename or alter the storage key `ochem:state`.
- Before committing JS or HTML changes, confirm `grep -rn "uosmk.github.io/ochem" --include="*.js" --include="*.html" .` produces no matches.
- Always `git fetch` before pushing and never force push (`--force` / `-f`).
- Respect `.github/workflows/check.yml` (`tools/smoke.py` and `tools/check.sh`); run `sh tools/check.sh` when modifying app code so CI does not auto-revert `main`.
