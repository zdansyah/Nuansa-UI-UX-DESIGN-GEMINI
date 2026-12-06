---
name: nuansa-ui-ux-design
description: Universal UI/UX design system and redesign skill for ANY website, web app, SaaS landing page, admin dashboard, e-commerce store, utility tool, portfolio, auth flow, or mobile/PWA/APK webview UI in any language or stack (HTML/CSS/JS, Tailwind, React, Next.js, Vue, Laravel, Bootstrap). Trigger on "build UI", "create web/app/tool", "redesign", "rapikan tampilan", "perbaiki UI", "biar tidak jadul", "modern", "minimalist", "responsive", "ganti alert jadi modal", "dark mode / theme", or any frontend task. Optimized for Gemini with deterministic 60-30-10 color math, anti-cliché bans, few-shot starter reuse, and full-route verification.
---

# Nuansa UI/UX Design (Gemini Global Edition)

Universal design system for **any website, web app, SaaS, admin panel, single-function tool, or mobile/PWA/APK UI** in any language. Makes every screen **calm, crisp, low-text, modern, responsive, accessible, and themeable** — while keeping **100% of existing routes, form fields, handlers, and permissions working**.

> **The One-Line Test:** *Is it clean, tidy, and light on text?* ("bersih, rapi, tidak kebanyakan teks").
> **Execution Rule:** Always apply this skill regardless of domain (SaaS, e-commerce, company profile, utility tool, dashboard, mobile/APK webview). Lock a concrete **Design Direction** first, reuse the bundled **starter mechanics + example anchors**, and **never** fall back to generic AI defaults.

---

## 1. Forbidden AI Clichés (NEVER Ship These)

UNLESS the user explicitly asks for them, **NEVER** generate:
1. **Default AI Palette:** `Inter` + `#3b82f6` blue or `#6366f1`/`#8b5cf6` purple-violet gradients on dark backgrounds.
2. **Purple-on-Dark Glow:** Dark slate (`#0f172a`) with glowing purple/pink borders or neon mesh blobs.
3. **Gradient Buttons / Gradient Headline Text:** Keep buttons solid (`--color-action`) and headlines crisp 1-tone or 2-tone (`--color-text` + `--color-text-muted`).
4. **Heavy Shadows Everywhere:** Prefer `1px solid var(--color-border)` hairlines or clean background contrast over stacked `box-shadow`s.
5. **Emoji as UI Icons:** Never put `🚀`, `✨`, `🔥`, `⚙️` inside buttons, nav items, or KPI headers. Use **ONE** SVG icon set (`lucide` or clean inline `<svg>`), at `16px / 20px / 24px`, single stroke (`1.5–1.75`), `stroke="currentColor"`.
6. **Text Walls & Filler Copy:** Never write "Selamat datang di…", 3-sentence card paragraphs, or redundant subtitles repeating the title.
7. **Native Browser Popups / OS Controls:** Never leave `alert()`, `confirm()`, `prompt()`, browser validation bubbles, or `title="..."` tooltips. Replace with `assets/ui-feedback.js/.css` + `assets/ui-controls.css` (or the stack's equivalent dialog/toast).
8. **Partial Redesigns:** Never restyle only the home/dashboard page while leaving login, register, settings, modals, tabs, or 404 in the old look.
9. **Nuansa House Skin by Default:** Never ship `assets/starter/nuansa.css`'s default violet (`#6d5efc`) unchanged — always derive the project's own identity.

---

## 2. Scope Router (Pick Scope Before Acting)

| Scope | What to do | What to skip |
|---|---|---|
| **Quick Fix** ("rapikan tombol ini", 1 bug) | Fix in the shared token/component file (`--color-*`, `.btn`, `.card`), never a page-level `!important` hack. | Discovery questions, full checklist |
| **Single Page / New Landing** | Lock Direction (Step 1) → Define `:root` tokens (Step 2) → Build/restyle page + states (Step 3) → Verify (Step 4). | Multi-page scanner |
| **Full Redesign** (existing multi-page app) | Run `scripts/find_pages.py <root> --out REDESIGN-CHECKLIST.md` + `find_native_dialogs.py` + `style_audit.py` → Direction → Tokens & Core Components FIRST → Pages in batches of 3–5 → `check_all.js`. | — |
| **New Multi-Page Site** | Lock Direction → Write `REDESIGN-CHECKLIST.md` page list → Tokens & Components → Pages → Verify. | Feature-regression steps |

---

## 3. Mandatory Workflow (4 Steps)

### Step 1 — Understand & Lock Design Direction (Before Writing CSS/HTML)

**If redesigning an existing project:**
1. Detect the stack (`package.json`, `composer.json`, HTML `<link>` tags) — theme the existing library (Tailwind `@theme`, Bootstrap Sass/`--bs-*`, shadcn, MUI, Filament) at its **source of truth** (`references/frameworks-and-libraries.md`). Never load a second CSS framework.
2. Inventory features before touching markup: preserve every `id`, `name`, `action`, `method`, `data-*`, CSRF token, permission check (`@can`, `v-if`), and JS event hook.
3. For multi-page apps, generate `REDESIGN-CHECKLIST.md` with `python <skill>/scripts/find_pages.py <root> --out REDESIGN-CHECKLIST.md` and scan `find_native_dialogs.py <root>`.

**If taste/references are open on a new site or large redesign:**
- If the user already gave a reference URL/image, brand color, or said *"langsung saja / terserah"*: **DO NOT ask questions — infer & proceed immediately.**
- Otherwise, ask at most **1 compact message** (3–4 multiple-choice items using `ask_question` if available, always offering *"Lewati — pakai rekomendasi"*). See `references/discovery-questions.md`.
- If reference images exist (`design-references/`), run `python <skill>/scripts/analyze_references.py`. If a reference URL is given, inspect it (`scripts/extract_design.js` or browser inspection) and apply **Borrow the feel (1 accent, shape, type mood, 1 signature detail) · Leave behind the noise (extra colors, long text, clutter)**.

**MANDATORY DIRECTION LOCK:** Before writing CSS/HTML/JSX, decide and state (internally or briefly in your plan) this exact 6-line spec, ensuring **at least 3 dimensions differ** from generic defaults:
```text
Design Direction — <Project>
- Personality: <3 words, e.g. hangat · praktis · jujur>
- Archetype & Color Strategy: <pick from Section 4 below, 60-30-10 hexes>
- Typography: <1–2 families + display tracking + scale>
- Shape & Surfaces: <card radius, control radius, border vs shadow>
- Signature Detail: <ONE memorable visual or interactive element>
- Sameness Check: Not Inter+blue? ✔ | Not purple-on-dark? ✔ | 1 primary CTA? ✔
```

---

### Step 2 — Deterministic Color & Typography Selection

#### A. Color 60-30-10 Formula (Pick ONE Archetype, Never Mix Randomly)
Read `references/color-selection.md` for full math & dark mode tokens. Start from one of these proven systems:

| Archetype | Best For | ~60% Canvas (`--color-bg`) | ~30% Surface & Ink | ~10% Accent (`--color-primary` / `--color-action`) | Shape & Vibe |
|---|---|---|---|---|---|
| **1. Warm Organic** *(ref: `sewaroeng.my.id`)* | UMKM, retail, food, bakery, hospitality | `#f5f6f2` (sage off-white) or `#f6f0e6` (cream) | `#ffffff` cards, `1px solid #e3e6df`, ink `#1a1f1b`, muted `#5f665f` | `#367346` forest green or `#b4532a` terracotta (both `--color-primary` & CTA) | Cards `20px`, pills `999px`, `Manrope` or `Fraunces + Nunito` |
| **2. Monochrome + Micro-Pop** *(ref: `senyawer.web.id`)* | Creator SaaS, modern landing, consumer apps | `#ffffff` (dark: `#000000`) | `#fafafa` cards (`#141414`), `1px solid #e5e5e5`, ink `#111111` (`#ffffff`) | CTA = `#111111` ink; **1 micro-accent** (`#fe2c55` crimson or `#d4ff3a` lime) ONLY on kickers/badges/1 highlight | Cards `12–16px`, hero CTA `999px`, `Plus Jakarta Sans` |
| **3. Swiss Stark Editorial** *(ref: `streadpay.com`)* | Fintech API, dev tools, B2B, legal/docs | `#ffffff` + `#f4f4f4` band (dark: `#000`/`#0b0b0b`) | `#f7f7f7` (`#141414`), `1px solid #dedede`, ink `#000000` (`#ffffff`) | CTA = `#000000` (inverted `#fff` in dark); color ONLY in semantic status & dark `#0b0b0b` code blocks | **Crisp `10px` rect buttons** (not pill), `Schibsted Grotesk` + `IBM Plex Mono` |
| **4. Soft Bento** *(ref: Preset 2)* | Admin panels, analytics dashboards | `#eef1f5` cool gray | `#fbfcfd` borderless cards, ink `#111318`, muted `#6b7280` | Ink `#111318` for active nav/CTA; 1 brand accent for active chart bar/links; uniform-lightness soft tints | Cards `24px`, controls `9999px` or `10px`, `Plus Jakarta Sans` |
| **5. Dark-First Tech** *(ref: `skins.css`)* | Dev tools, infra, monitoring, media | `#0a0c0f` near-black | `#11151a` cards, `1px solid #222831`, text `#e7eaee`, muted `#9aa3b0` | `#3ddc97` electric mint or `#38bdf8` cyan (NEVER purple!) | Sharp `6–8px` radius, uppercase mono labels (`11px`) |
| **6. Pastel Blocks** *(ref: Preset 7)* | Education, kids, wellness, booking | `#f4f5f9` | `#ffffff` + category pastel fills (`L ≈ 90%`: `#a5b4fc`, `#fdba74`, `#86efac`) | Ink `#111111` pill CTAs & active chips | Round `24px` cards, `9999px` pills, `Urbanist` or `Outfit` |

#### B. Mandatory Color Derivation Rules (When Using a Brand Hex `P`)
Never hardcode random hover/soft/text shades. Always compute or define these semantic tokens in `:root`:
- `--color-primary`: `P` (keep total saturated accent ≤ 10–15% of viewport; > 25% is a fail).
- `--color-on-primary`: `#ffffff` if `contrast(P, #fff) >= contrast(P, #000)`, else `#0a0a0a` (critical for lime/yellow/cyan!).
- `--color-primary-hover`: mix `P` 8–14% toward black (light accents need black mix).
- `--color-primary-soft`: mix `P` 90% toward white (light mode) or `rgb(R G B / 0.16)` (dark mode).
- `--color-primary-text`: darken `P` until contrast on `--color-surface` is **≥ 4.5:1** (e.g., lime `#d4ff3a` → `#4d6400` text on white!).
- **Dark mode rule:** Override neutral/surface/soft tokens under `:root[data-theme="dark"]`, flip `--color-ink` to near-white, and convert all `*-soft` / `--tint-*` tokens to `rgb(... / 0.16)` so badges never glow bright white.
- **Runtime theming:** When users/admins need live color switching, copy `assets/theme.js` + `assets/theme.css` (auto-computes all contrast-safe tokens and supports `solid | pastel | tonal | duo | mono`).

#### C. Typography & Spacing Invariants (Exact Numbers)
- **Font Families:** Max **1–2 families** (`--font-sans`, optional `--font-display` or `--font-mono` for code/numbers). Force `button, input, select, textarea { font: inherit; color: inherit; }`.
- **Type Scale (6–8 steps max):** `12, 14, 16, 18, 20, 24, 30, 36–72px` (`clamp()` for display). Never invent `13, 15, 17, 19px` one-offs. Body: `16px` public (`14–15px` dense admin).
- **Display Hierarchy:** `h1` uses weight `700–800`, tight tracking (`-0.025em` to `-0.045em`), `line-height: 0.98–1.15`; `h1 > h2 > h3`.
- **Weights:** **2–3 weights max** (`400`, `500/600`, `700/800`).
- **4/8px Spacing Scale ONLY:** `4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 96, 128px` (`6/10/14px` ONLY inside small badges/pills). Never `5, 7, 11, 13, 15px`.
- **Container & Alignment:** One centered container (`1120–1240px` marketing, `760px` single-task tool, up to `1440px` admin) shared by **navbar, sections, and footer** so left/right edges align cleanly.

---

### Step 3 — Build Like Claude Opus (Reuse Mechanics & Examples, Never Improvise)

**CRITICAL RULE — Why Gemini drifts when coding from scratch:** Reading abstract design rules and writing CSS from zero produces flatter, generic layouts. **ALWAYS anchor to the bundled starter mechanics and example files first:**

| Project Type | Mandatory Base Mechanics | Reference Quality Anchor (Read First!) |
|---|---|---|
| **Admin / Dashboard / CRUD App** | Copy `assets/starter/nuansa.css` + `ui-controls.css` + `ui-feedback.js/.css` + `theme.js/.css` (+ `charts.js`) | `assets/examples/admin-produk.html`, `admin-statistik.html`, `skins.css` |
| **Landing / SaaS / Company Profile** | Copy `assets/starter/landing.css` + `ui-controls.css` + `ui-feedback.js/.css` | `assets/examples/landing-showcase.html` (`?skin=organic\|editorial\|swiss`) |
| **Utility Tool / Calculator / Converter** | Narrow centered container (`760px`), tool output as hero (`landing.css` / `nuansa.css`), copy toast via `ui-feedback.js` | `references/landing-page.md` ("Single-task tool pages"), `references/site-types.md` |
| **Mobile Web / PWA / APK WebView** | Use `nuansa.css` mobile-first tokens + bottom nav (`env(safe-area-inset-bottom)`), `44px` touch targets, bottom sheets | `references/mobile-app.md`, `references/site-types.md` |
| **E-Commerce / Booking / Auth / Blog** | Reuse `nuansa.css` or `landing.css` tokens + 1-1-1 product/offer cards, `.prose` for long-form reading | `references/site-types.md` |
| **Tailwind / React / Vue / Laravel / Bootstrap** | Port the **exact token values, spacing, radii, and component anatomy** from `nuansa.css` / `landing.css` into `@theme` / Sass / `--bs-*` (`references/frameworks-and-libraries.md`) | Same examples above |

**How to apply:** Reuse the **mechanics** (grid, responsive stack tables, container-query action pairs, mobile drawer, focus rings, hatched progress, dark mode overrides) and **replace ONLY the skin tokens** (`:root` + `:root[data-theme="dark"]`) to match your locked Design Direction.

**Non-Negotiable Polish Details (Must Include):**
1. **One Inline SVG `<symbol>` Sprite:** Define crisp `viewBox="0 0 24 24"` `<symbol>` icons (`stroke="currentColor"`, `fill="none"`, `stroke-width="1.75"`, `16/20/24px`). Never mix icon packs or use emojis.
2. **One Primary Action Per View:** At most 1 filled primary CTA per screen/hero/card (`--color-action`); others are secondary (`1px solid var(--color-border-strong)`), ghost, or text links. Side-by-side buttons MUST share height (`40px` default, `32px` sm, `44–48px` hero), radius, and font size (`white-space: nowrap`).
3. **Strict Anti-Bloat Copywriting (Hard Word Caps — Cut 50% Before Shipping):**
   - **Never add unrequested filler sections** (no *"About Us"*, *"Why Choose Us"*, fake testimonials, or newsletter walls unless asked).
   - **Hard limits** (match user's language):
     - Hero (headline + subtext + CTA): **≤ 30 words** (`<h1>` ≤ 8 words with `.hl-muted`/`.hl-mark`, subtext ≤ 15 words / 1–2 lines).
     - Page intro under `<h1>` (admin/tools): **0 words** (title + primary action only).
     - Card (`1-1-1`): **1 title (≤ 4 words) + 1 line (≤ 12–15 words) + 0/1 action (≤ 3 words)**. Total ≤ 25 words per card.
     - Any UI `<p>` outside `<article>`/`.prose`: **≤ 20 words**.
     - Button / nav / chip / label: **1–3 words** (verb + object: *"Save product"*, *"Open Dashboard"*, *"Simpan produk"*; NEVER *"OK"*, *"Submit"*, *"Click here"*).
   - **BANNED AI Fluff Phrases (Zero Tolerance):** NEVER write *"Selamat datang di…"*, *"Solusi terbaik/terlengkap/terpercaya"*, *"Dirancang khusus untuk…"*, *"Dengan teknologi canggih/AI"*, *"Memudahkan Anda dalam…"*, *"Anda dapat dengan mudah…"*, *"Welcome to the future…"*, *"Next-gen / cutting-edge / revolutionary / supercharge / empower / effortlessly"*.
   - **Replace Prose With UI:** Turn sentences into numbers, badges, chips, progress bars, and `Intl.NumberFormat` tabular figures (`120<small>pcs</small>`, `$1,680`, `Rp68,8 jt`).
4. **Product-as-Hero + Interactive Mini-Demos:** Landing heroes use a live interactive HTML/CSS product preview or working tool (not stock art). Bento feature cards include real HTML/CSS mini-demos (clickable chips, live status row, bar preview, hatched progress).
5. **Every State & Zero Native Dialogs:** Implement loading skeletons, empty states (icon + message + 1st action), inline form validation (`aria-invalid="true"` + `.field__error`), error + retry, `hover` / `:focus-visible` / `active` / `disabled`, `table--stack` at `375px`, and anti-flash `<head>` theme boot script. Never use `alert/confirm/prompt` — use `assets/ui-feedback.js/.css` (`UI.toast`, `await UI.confirm`, `await UI.prompt`, `data-confirm="…"`).

---

### Step 4 — Mandatory Verification Loop (Never Stop at Draft 1)

Do NOT declare done after writing code once. Run verification and fix every finding:

1. **Always run the zero-dependency Python checks:**
   - `python3 <skill>/scripts/find_native_dialogs.py <root>` → **must be 0** native `alert/confirm/prompt`.
   - `python3 <skill>/scripts/copy_audit.py <root> --strict` → **must be 0** bloated cards, >20-word UI paragraphs, >8-word headings, >3-word buttons, or banned AI fluff.
   - `python3 <skill>/scripts/style_audit.py <root>` → verify zero off-grid `px` chaos, zero `!important` hacks, single icon library, and consolidated tokens.
   - Multi-page apps: `python3 <skill>/scripts/find_pages.py <root> --verify REDESIGN-CHECKLIST.md` → **100% ticked, 0 missed pages**.
2. **Visual & Layout Check (Playwright OR Headless Chrome / Browser Preview):**
   - If Playwright is installed: run `node <skill>/scripts/check_all.js --root <root> [--url <base>]` until it prints `ALL CHECKS PASS`.
   - Otherwise: open in browser preview or run `/usr/bin/google-chrome --headless --screenshot` at **`375px` (mobile)** and **`1280px` (desktop)**, **inspect the actual screenshots yourself**, and fix any overflow, overlap, clipped text, weak contrast, or uneven buttons.

**Mandatory 10-Point Self-Audit (Always Verify Before Finishing):**
- [ ] Direction locked & no AI clichés (no unrequested Inter+blue, purple-on-dark, gradients, or emoji icons)
- [ ] All colors/spacing/radii come from `:root` / `@theme` tokens (60-30-10 respected, accent ≤ 15–25%)
- [ ] Max 1–2 font families, 2–3 weights, scale steps only, `font: inherit` on form controls/buttons
- [ ] Spacing strictly on 4/8px grid; header, sections, and footer share one container width
- [ ] 1 primary action per view; side-by-side buttons equal height & never wrap/cramp
- [ ] Text diet met (cards ≤ 15 words, buttons ≤ 3 words, headings ≤ 8 words, no filler intro)
- [ ] Zero `alert()` / `confirm()` / `prompt()` or native validation bubbles
- [ ] All states present (hover, focus-visible, loading, empty, error, inline validation)
- [ ] Responsive at `375px`, `768px`, `1280px` with zero horizontal overflow
- [ ] All original routes, form fields, handlers, and permissions preserved (all checklist pages ticked)

---

## 4. On-Demand References (Read Only What Matches Your Task)

Do NOT read all 25 files upfront. Open only the specific reference needed for the task:

| When building / fixing… | Read |
|---|---|
| **Choosing colors, dark mode, brand math** | `references/color-selection.md` · `references/theming.md` |
| **Landing page / SaaS / Indonesian product site** | `references/landing-page.md` · `references/reference-benchmarks.md` (`sewaroeng`, `senyawer`, `streadpay`) |
| **Design direction & presets** | `references/design-direction.md` · `references/style-presets.md` |
| **Admin panel, sidebar, tables, KPI dashboards** | `references/admin-panel.md` · `references/data-dashboards.md` |
| **E-commerce, auth, company profile, blog, tool, PWA** | `references/site-types.md` · `references/mobile-app.md` |
| **Bootstrap, AdminLTE, Stisla, Tailwind, shadcn, Filament** | `references/frameworks-and-libraries.md` |
| **Components (buttons, forms, modals, tables, chips)** | `references/components.md` · `references/native-ui.md` |
| **Layout grids, split headers, alignment** | `references/layout-system.md` · `references/visual-fundamentals.md` · `references/standards.md` |
| **UX flows, copywriting, states, a11y, performance** | `references/ux-flows.md` · `references/content-clarity.md` · `references/states-and-edge-cases.md` · `references/accessibility.md` · `references/performance.md` |
| **Reference screenshots or URLs** | `references/reference-images.md` · `references/discovery-questions.md` |
| **Audit checklists & Nielsen heuristics** | `references/audit-checklist.md` · `references/heuristics.md` |

**Bundled Assets (`assets/`):** `starter/nuansa.css` (admin/app mechanics) · `starter/landing.css` (landing mechanics + `organic`/`editorial`/`swiss` skins) · `examples/skins.css` · `examples/admin-produk.html`, `admin-statistik.html`, `landing-showcase.html`, `styleguide.html` (quality anchors) · `theme.js/.css` (runtime theming + picker) · `ui-feedback.js/.css` (toast, confirm, prompt, inline validation, tooltips) · `ui-controls.css` (styled native inputs) · `ui-scroll.js` · `charts.js`.

**Bundled Scripts (`scripts/`):** `check_all.js`, `responsive_check.js`, `state_check.js`, `find_pages.py`, `find_native_dialogs.py`, `copy_audit.py`, `style_audit.py`, `extract_colors.py`, `analyze_references.py`, `extract_design.js`, `before_after.js`, `make_styleguide.py`, `login_state.js`.
