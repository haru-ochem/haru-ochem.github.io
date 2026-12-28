---
trigger: always_on
description: Flexible UI design guidelines and suggested 8-point visual check for haru-ochem.github.io screens (not rigid blockers).
---

# UI Design Guidelines (`haru-ochem.github.io`)

Use these principles as **flexible guidelines**, not hard requirements, when editing HTML, CSS, or UI components (`index.html`, `app.js`, layout/styles). Adapt or relax any guideline whenever the screen's purpose, usability, or visual character calls for it—just briefly note the reason when making an intentional trade-off.

## Core Guidelines

- **Hierarchy:** Prefer 1-2 strong focal points per screen. Build hierarchy via size and font-weight rather than heavy gradients, shadows, or glass effects.
- **Declutter:** Reduce duplicate information and unnecessary dividers; use whitespace to separate groups. Keep empty states simple with one clear next-action button.
- **Typography:** Prefer raising one emphasis lever at a time (avoid stacking size + weight + color unnecessarily). Keep line-height/letter-spacing consistent and plan for long names or 2-line wrapping.
- **Color & Contrast:** Reserve the strongest accent color for the main primary action where practical. Avoid heavy colored fills/gradients on content cards (a clean border is often clearer). Aim for >= 4.5:1 text contrast and emphasize active filter chips.
- **Cards & Lists:** Use cards when grouping helps. In each row, emphasize title + core indicator and keep row height, gaps, and type scale consistent across the list.
- **Mobile First:** Prefer vertical stacking on narrow screens (375px) and watch for text/button clipping or horizontal overflow. Keep icon stroke/fill consistent.

## Suggested 8-Point Visual Check

Review when helpful after UI changes (note trade-offs instead of treating as hard blockers):
1. Strong focal points kept to ~1-2 places
2. Single strong-color primary button
3. Restrained card fills/gradients
4. Row emphasis focused on title + core indicator
5. Consistent row height, spacing, and type steps
6. Consistent icon stroke weight and fill style
7. No mobile text/button overflow or clipping (375px)
8. Lean button count without unnecessary additions
