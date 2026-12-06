# GEMINI.md — Nuansa UI/UX Design Rules

When building, redesigning, or polishing any UI in this project, follow the **`nuansa-ui-ux-design`** skill (`nuansa-ui-ux-design/SKILL.md`) strictly.

## Non-Negotiable Rules (Always Enforce)

1. **Lock Design Direction First:** Before writing CSS/HTML/JSX, commit to a 6-line Design Direction (`Personality`, `Archetype & 60-30-10 Palette`, `Typography`, `Shape & Surfaces`, `Signature Detail`, `Sameness Check`).
2. **Ban AI Clichés:** NEVER ship `Inter` + `#3b82f6`/`#8b5cf6` defaults, purple-on-dark glow, gradient buttons, gradient headline text, heavy drop shadows on every card, or emoji (`🚀`, `✨`, `🔥`) as UI icons.
3. **Color 60-30-10 Discipline:**
   - ~60% dominant neutral canvas (`#f5f6f2` warm, `#ffffff` crisp, `#eef1f5` cool, or `#0a0c0f` dark).
   - ~30% surface (`--color-surface`), muted (`--color-surface-muted`), `1px` hairline borders, ink text.
   - ~10% accent (`--color-primary` / `--color-action`); NEVER exceed 25% of first screen.
   - Compute `--color-on-primary` (contrast check vs white/black) and `--color-primary-text` (≥ 4.5:1 on surface).
   - Dark mode overrides semantic tokens under `:root[data-theme="dark"]` and uses `rgb(... / 0.16)` for soft tints.
4. **Tokens Before Pages:** Define `:root` / `@theme` semantic variables FIRST. Zero raw one-off hexes or inline styles inside page components.
5. **Typography & 4/8px Scale:** Max 1–2 font families, 2–3 weights, 6–8 scale sizes (`font: inherit` on inputs/buttons). Spacing strictly on `4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 96, 128px`. Header, sections, and footer share one centered container.
6. **Low Text & 1-1-1 Cards:** Hero ≤ 30 words; headline ≤ 8 words; card description ≤ 15 words; button ≤ 3 words (verb + object). Replace prose with numbers, badges, progress bars, and interactive HTML/CSS mini-demos.
7. **Zero Native Browser Dialogs:** Never use `alert()`, `confirm()`, `prompt()`, or native `title` tooltips. Use `ui-feedback.js/.css` (`UI.toast`, `UI.confirm`, `UI.prompt`) or the stack's accessible dialog/toast.
8. **Full Coverage & States:** Preserve every existing route, form field (`id`/`name`/`action`), handler, and permission check. Restyle auth, sub-pages, modals, tabs, settings, and 404 — plus loading, empty, error, hover, `:focus-visible`, and `375px` mobile layouts.
9. **Verify:** Run `nuansa-ui-ux-design/scripts/check_all.js` when Node/Playwright is available, or verify visually in browser preview at `375px` and `1280px` against the 10-point Self-Audit Gate in `SKILL.md`.
