---
trigger: always_on
description: Enforce minimalist UI hierarchy, mobile-first readability, restrained color/cards, and the 8-point visual audit on haru-ochem.github.io screens.
---

# UI Design & 8-Point Audit Rules (`haru-ochem.github.io`)

Apply these rules whenever editing HTML, CSS, or UI components (`index.html`, `app.js`, layout/styles). If two principles conflict, state why briefly and pick the rule that fits the screen's purpose.

## Core Rules

- **Hierarchy:** Max 1-2 strong focal points per screen. Build hierarchy via size and font-weight, not gradients, heavy shadows, or glass effects.
- **Declutter:** Remove duplicate information and unnecessary dividers; separate groups with whitespace. Empty states show one next-action button without long copy.
- **Typography:** Raise only one emphasis lever at a time (never size + weight + color together). Keep line-height/letter-spacing uniform, support long names and 2-line wrapping, and avoid decorative brand fonts in UI.
- **Color & Contrast:** One strong accent color for the single primary action only. Avoid colored fills/gradients on content cards (highlight with a clean border instead). Maintain >= 4.5:1 text contrast; highlight only selected filter chips.
- **Cards & Lists:** Use cards only when grouping is required. In each row, emphasize only title + core indicator; keep row height, gaps, and type scale uniform across the list.
- **Mobile First:** Prefer vertical stacking on narrow screens (375px); verify zero text/button clipping or horizontal overflow. Keep icon stroke/fill uniform.

## Mandatory 8-Point Audit Before Reporting Done

Report pass/fail for all 8 items after UI changes:
1. Strong focal points <= 2
2. Single strong-color primary button
3. No excessive card fills/gradients
4. Row emphasis limited to title + core indicator
5. Uniform row height, spacing, and type steps
6. Consistent icon stroke weight and fill style
7. Zero mobile text/button overflow or clipping (375px)
8. No unnecessary increase in button count
