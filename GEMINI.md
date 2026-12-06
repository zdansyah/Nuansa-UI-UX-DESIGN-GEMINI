# GEMINI.md — Nuansa UI/UX Design Rules (Universal)

When building, redesigning, or polishing **ANY** website, web app, SaaS, admin dashboard, e-commerce store, single-function tool, or mobile/PWA/APK webview UI in any language, follow the **`nuansa-ui-ux-design`** skill (`nuansa-ui-ux-design/SKILL.md`) strictly.

## Non-Negotiable Rules (Always Enforce)

1. **Lock Design Direction First:** Before writing CSS/HTML/JSX, commit to a 6-line Design Direction (`Personality`, `Archetype & 60-30-10 Palette`, `Typography`, `Shape & Surfaces`, `Signature Detail`, `Sameness Check`).
2. **Reuse Bundled Mechanics & Examples (Never Improvise From Zero):**
   - Admin / Dashboard / CRUD App: copy `assets/starter/nuansa.css`, `ui-controls.css`, `ui-feedback.js/.css`, `theme.js/.css`, and follow `assets/examples/admin-produk.html` / `admin-statistik.html`; customize ONLY the `:root` skin tokens.
   - Landing / SaaS / Company Profile: copy `assets/starter/landing.css` (+ `ui-feedback.js/.css`), follow `assets/examples/landing-showcase.html`, and pick/adapt `organic`, `editorial`, or `swiss` skin tokens.
   - Utility Tool / Mobile Web / PWA / APK WebView: reuse `nuansa.css` or `landing.css` tokens with narrow `760px` container (tools) or `44px` touch targets + bottom nav + safe-area insets (`references/mobile-app.md`, `references/site-types.md`).
   - Framework (Tailwind/React/Vue/Bootstrap/Laravel): port the exact token values, SVG `<symbol>` sprite, and component anatomy from those starters.
3. **Ban AI Clichés:** NEVER ship `Inter` + `#3b82f6`/`#8b5cf6` defaults, purple-on-dark glow, gradient buttons, gradient headline text, heavy drop shadows on every card, or emoji (`🚀`, `✨`, `🔥`) as UI icons.
4. **Color 60-30-10 Discipline:**
   - ~60% dominant neutral canvas (`#f5f6f2` warm, `#ffffff` crisp, `#eef1f5` cool, or `#0a0c0f` dark).
   - ~30% surface (`--color-surface`), muted (`--color-surface-muted`), `1px` hairline borders, ink text.
   - ~10% accent (`--color-primary` / `--color-action`); NEVER exceed 25% of first screen.
   - Compute `--color-on-primary` (contrast check vs white/black) and `--color-primary-text` (≥ 4.5:1 on surface).
   - Dark mode overrides semantic tokens under `:root[data-theme="dark"]` and uses `rgb(... / 0.16)` for soft tints.
5. **Tokens Before Pages:** Define `:root` / `@theme` semantic variables FIRST. Zero raw one-off hexes or inline styles inside page components.
6. **Typography, Icons & 4/8px Scale:** Max 1–2 font families, 2–3 weights, 6–8 scale sizes (`font: inherit` on inputs/buttons), tabular numbers (`tabular-nums`). One inline SVG `<symbol>` sprite (`16/20/24px`, `stroke-width: 1.75`). Spacing strictly on `4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 96, 128px`. Header, sections, and footer share one centered container.
7. **Anti-Bloat Copywriting & 1-1-1 Cards (Cut 50% of Text):**
   - Hero ≤ 30 words (`<h1>` ≤ 8 words); card description ≤ 15 words (total card ≤ 25 words); any UI `<p>` ≤ 20 words; button ≤ 3 words (verb + object); **0-word** intro under admin/tool titles.
   - **BANNED Fluff:** Never write *"Selamat datang di…"*, *"Solusi terbaik/terlengkap"*, *"Dirancang khusus untuk…"*, *"Dengan teknologi canggih/AI"*, *"Memudahkan Anda"*, *"Welcome to…"*, *"Next-gen / cutting-edge / supercharge / effortlessly"*, and never invent unrequested sections (*About Us*, *Why Choose Us*, fake testimonials).
   - Replace prose with numbers, badges, hatched progress bars, and interactive HTML/CSS mini-demos.
8. **Zero Native Browser Dialogs:** Never use `alert()`, `confirm()`, `prompt()`, or native `title` tooltips. Use `ui-feedback.js/.css` (`UI.toast`, `UI.confirm`, `UI.prompt`) or the stack's accessible dialog/toast.
9. **Full Coverage & Mandatory Verification Loop:** Preserve every route, form field (`id`/`name`/`action`), handler, and permission check. Restyle auth, sub-pages, modals, tabs, settings, and 404. Always run `find_native_dialogs.py` + `copy_audit.py --strict` + `style_audit.py` + `check_all.js` (or inspect `375px` & `1280px` screenshots in browser/Chrome) and fix issues before reporting done.
