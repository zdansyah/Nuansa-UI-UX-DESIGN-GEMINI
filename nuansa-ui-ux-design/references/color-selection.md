# Color Selection System — Deterministic Guide for Gemini

Most AI-generated UIs look generic because colors are picked ad-hoc (`#3b82f6` blue or `#8b5cf6` violet on everything). This file turns Nuansa's color rules into a **step-by-step deterministic formula** so every project gets a cohesive, accessible, brand-accurate palette.

## Contents
- 1. The 60-30-10 Budget (Non-Negotiable)
- 2. Step 1 — Pick the Canvas Temperature First
- 3. Step 2 — Pick the Accent Role (3 Proven Strategies)
- 4. Step 3 — Derive Every Brand Token Mathematically
- 5. Step 4 — Pick One of the 5 Palette Styles
- 6. Step 5 — Dark Mode Rules (Never Just Invert)
- 7. Ready-to-Use Benchmark Palettes (From Real Sites)
- 8. Color Mistakes to Ban

---

## 1. The 60-30-10 Budget (Non-Negotiable)

| Share | Role | Where it lives | Measured limit |
|---|---|---|---|
| **~60%** | Dominant neutral | Page background (`--color-bg`), large whitespace | Neutral (`S < 15%`) or ultra-light tint (`L > 94%`) |
| **~30%** | Secondary surface & text | Cards (`--color-surface`), muted blocks (`--color-surface-muted`), borders, body text | High contrast (`≥ 4.5:1`), never saturated |
| **~10%** | Accent | Primary CTA, active nav/tab, links, focus ring, 1 highlighted chart bar | **Max ≤ 25%** of first screen; **1 brand hue** (+ at most 1 secondary) |

> **Critical rule:** Semantic colors (`success` green, `warning` amber, `danger` red, `info` blue) are ONLY for status badges, alerts, and positive/negative deltas. Never use them as decorative card backgrounds.

---

## 2. Step 1 — Pick the Canvas Temperature First

Do NOT default to `#ffffff` or `#f8fafc` blindly. Match the canvas temperature to the product's personality:

| Brand Personality | Canvas Temperature | `--color-bg` | `--color-surface` | `--color-text` (Ink) | `--color-border` | Reference Example |
|---|---|---|---|---|---|---|
| **Warm / UMKM / Retail / Food / Craft** | Warm organic off-white | `#f5f6f2` or `#f6f0e6` | `#ffffff` or `#fffdf9` | `#1a1f1b` or `#2b211a` | `#e3e6df` or `#e7ddcf` | `sewaroeng.my.id` |
| **Editorial / Creator / Modern SaaS** | Crisp pure white | `#ffffff` | `#fafafa` | `#111111` | `#e5e5e5` | `senyawer.web.id` |
| **Swiss Stark / Developer API / Fintech** | High-contrast white + gray band | `#ffffff` (alt `#f4f4f4`) | `#f7f7f7` | `#000000` | `#dedede` / `#ececec` | `streadpay.com` |
| **Calm Admin / Analytics / Bento** | Cool neutral slate | `#eef1f5` or `#f2f3f5` | `#fbfcfd` or `#ffffff` | `#111318` | `transparent` or `#eceef1` | Nuansa Soft Bento |
| **Dark-First Tech / Media / DevTool** | Deep charcoal | `#0a0c0f` | `#11151a` | `#e7eaee` | `#222831` | Nuansa Tech Skin |

Notice:
- Warm canvases pair with **warm charcoal ink** (`#1a1f1b`, `#2b211a`), NOT sterile `#000000`.
- Cool canvases pair with **slate ink** (`#0f172a`, `#111318`), NOT pure `#000000`.
- Keep grays neutral or subtly aligned to the canvas temperature — NEVER tint every gray heavily with the brand hue.

---

## 3. Step 2 — Pick the Accent Role (3 Proven Strategies)

Choose **ONE** strategy for `--color-action` (primary buttons) vs `--color-primary` (brand accent):

1. **Direct Brand Action** (e.g., `sewaroeng.my.id` forest green `#367346`, `skins.css` terracotta `#b4532a`):
   - `--color-primary` = Brand color (`#367346`).
   - `--color-action` = `var(--color-primary)`.
   - Best when the brand color itself has strong contrast (`≥ 4.5:1` with white or black text) and feels trustworthy for CTAs.
2. **Ink Action + Micro-Brand Pop** (e.g., `senyawer.web.id` black CTA + `#fe2c55` crimson, or Mono + Lime `#d4ff3a`):
   - `--color-action` = `var(--color-ink)` (`#111111` light / `#ffffff` dark).
   - `--color-primary` = High-chroma brand highlight (`#fe2c55` or `#d4ff3a`) used ONLY for eyebrow labels, `LIVE` badges, active indicators, highlighter spans, or 1 hero stat card.
   - Best for modern landing pages, creator platforms, and Gen-Z/consumer apps.
3. **Swiss Monochrome** (e.g., `streadpay.com`):
   - `--color-action` = `#000000` (light) / `#ffffff` (dark).
   - `--color-primary` = `#000000` (light) / `#ffffff` (dark).
   - Color appears ONLY in semantic indicators (`#157a3f` ok, `#a35a00` warn, `#c2321f` error) and dark code panels.

---

## 4. Step 3 — Derive Every Brand Token Mathematically

Given any brand hex color **`P`** (from the user, a logo via `scripts/extract_colors.py`, or a chosen direction), ALWAYS derive these 6 tokens (never hardcode random hover/text shades):

1. **`--color-primary`**: `P`
2. **`--color-on-primary`** (text/icon inside a primary button):
   - Compare WCAG contrast of `P` vs `#ffffff` and `P` vs `#0a0a0a`.
   - Pick whichever has higher contrast!
   - **Rule of thumb:** If `P` is light/bright (lime `#d4ff3a`, yellow, cyan, mint), `--color-on-primary` MUST be dark (`#0a0a0a`), NEVER white.
3. **`--color-primary-hover`**:
   - Light accent (`luminance > 0.4`, e.g. lime): mix `P` 8% toward `#000000`.
   - Dark/medium accent: mix `P` 14% toward `#000000` (or `#ffffff` in dark mode).
4. **`--color-primary-soft`** (tinted backgrounds, active sidebar/table rows):
   - Light mode: mix `P` **88–92% toward `#ffffff`** (e.g., `#367346` → `#e8f2ea`).
   - Dark mode: **`rgb(R G B / 0.16)`** (transparent tint! Never use a solid light pastel in dark mode).
5. **`--color-primary-text`** (when the accent is used as **text or links on white/surface**):
   - Darken `P` toward `#000000` (light mode) or lighten toward `#ffffff` (dark mode) until contrast against `--color-surface` is **≥ 4.5:1**.
   - Example: Lime `#d4ff3a` has only ~1.2:1 contrast on white → `--color-primary-text` becomes `#4d6400` in light mode!
6. **`--ring`** (focus-visible outline):
   - `0 0 0 3px rgb(R G B / 0.35)` (if `P` is very light, mix 25% toward black first so the ring is visible).

---

## 5. Step 4 — Pick One of the 5 Palette Styles

Matches `assets/theme.js` (`Theme.apply({ primary, palette })`):

| Palette Mode | Primary CTA | Tints (`--tint-*` / category tiles) | Canvas & Borders | When to use |
|---|---|---|---|---|
| **`solid`** | `--color-primary` | 84–93% white mixes of `P` | Pure neutral (`#f8fafc` / `#fff`) | Default SaaS, e-commerce, corporate |
| **`pastel`** | Deepened `P` | Pastel hues (`S 45–75%`, **`L = 90%`** uniform!) | Very soft tint of `P` | Education, kids, lifestyle, booking |
| **`tonal`** *(senada)* | `--color-primary` | Shades of the **same hue** (varying lightness only) | Background (`94%` white), muted (`90%`), border (`84%`) | Food, hospitality, organic retail, wellness |
| **`duo`** | `--color-primary` | Alternates `P` and `secondary` (`hue + 150°` split-complement) | Neutral | Dashboards with 2 data series, campaigns |
| **`mono`** | `--color-ink` (`#111` / `#000`) | Neutral grays only (`#f1f1f2`, `#e9e9eb`) | `#ffffff` / `#fafafa` | Editorial, creator tools, fintech API, luxury |

> **Equal Lightness Rule for Multi-Category Colors:** If cards or badges represent categories (like Pastel Blocks), keep **every hue at the same lightness (`L ≈ 88–92%` in light mode, `16%` alpha in dark mode)** and saturation band. Mixing neon orange with baby blue looks broken.

---

## 6. Step 5 — Dark Mode Rules (Never Just Invert)

When adding dark mode (`[data-theme="dark"]`):
1. **Override semantic tokens only** — never write per-component `.dark .card` rules.
2. **Flip `--color-ink` and `--color-on-ink`**: `#111214` on light becomes `#f4f5f7` on dark (`--color-on-ink: #0c0d10`).
3. **Convert ALL `*-soft` and `--tint-*` tokens to low-opacity RGBA** (`14–18%` alpha): if you leave `#dcfce7` or `#ebe8ff` in dark mode, badges and stat cards glow like neon stickers!
4. **Replace shadows with hairline borders**: In dark mode, drop-shadows disappear. Use `1px solid var(--color-border)` (`#222831` or `#2b2b2b`) to separate cards from the canvas.
5. **Re-check `--color-primary-text`**: Dark accents (like `#367346` forest green or `#2563eb` blue) fail contrast on `#111827`; lighten them (e.g. `#5fe6ab`, `#93c5fd`) in `[data-theme="dark"]`.

---

## 7. Ready-to-Use Benchmark Palettes (From Real Sites)

Copy and adapt one of these directly instead of inventing generic blue/purple:

### A. Warm Organic Forest (from `sewaroeng.my.id`)
```css
:root {
  --color-bg: #f5f6f2;
  --color-surface: #ffffff;
  --color-surface-muted: #eef0ea;
  --color-border: #e3e6df;
  --color-border-strong: #c9cec4;
  --color-text: #1a1f1b;
  --color-text-muted: #5f665f;
  --color-ink: #1a1f1b;
  --color-on-ink: #ffffff;
  --color-primary: #367346;
  --color-primary-hover: #2d5f3a;
  --color-primary-soft: #e8f2ea;
  --color-primary-text: #2d5f3a;
  --color-on-primary: #ffffff;
  --color-action: var(--color-primary);
  --color-on-action: var(--color-on-primary);
}
```

### B. Monochrome Editorial + Crimson Micro-Pop (from `senyawer.web.id`)
```css
:root {
  --color-bg: #ffffff;
  --color-surface: #fafafa;
  --color-surface-muted: #f5f5f5;
  --color-border: #e5e5e5;
  --color-border-strong: #d4d4d4;
  --color-text: #111111;
  --color-text-muted: #555555;
  --color-text-subtle: #888888;
  --color-ink: #111111;
  --color-on-ink: #ffffff;
  --color-primary: #fe2c55;        /* micro-accent: kickers, LIVE badge, highlights only */
  --color-primary-hover: #e11d48;
  --color-primary-soft: #fff1f3;
  --color-primary-text: #be123c;   /* ≥ 4.5:1 on white */
  --color-on-primary: #ffffff;
  --color-action: var(--color-ink);
  --color-on-action: var(--color-on-ink);
}
:root[data-theme="dark"] {
  --color-bg: #000000;
  --color-surface: #141414;
  --color-surface-muted: #1a1a1a;
  --color-border: #222222;
  --color-border-strong: #333333;
  --color-text: #e8e8e8;
  --color-text-muted: #999999;
  --color-text-subtle: #666666;
  --color-ink: #ffffff;
  --color-on-ink: #000000;
  --color-primary-soft: rgb(254 44 85 / 0.16);
  --color-primary-text: #ff6b86;
}
```

### C. Swiss Stark Monochrome (from `streadpay.com`)
```css
:root {
  --color-bg: #ffffff;
  --color-bg-alt: #f4f4f4;
  --color-surface: #f7f7f7;
  --color-surface-muted: #efefef;
  --color-border: #dedede;
  --color-border-strong: #c4c4c4;
  --color-text: #000000;
  --color-text-muted: #555555;
  --color-text-subtle: #8a8a8a;
  --color-ink: #000000;
  --color-on-ink: #ffffff;
  --color-primary: #000000;
  --color-primary-hover: #262626;
  --color-primary-soft: #f0f0f0;
  --color-primary-text: #000000;
  --color-on-primary: #ffffff;
  --color-action: var(--color-ink);
  --color-on-action: var(--color-on-ink);
  --code-bg: #0b0b0b;
  --code-text: #e8e8e8;
}
:root[data-theme="dark"] {
  --color-bg: #000000;
  --color-bg-alt: #0b0b0b;
  --color-surface: #141414;
  --color-surface-muted: #1c1c1c;
  --color-border: #2b2b2b;
  --color-border-strong: #3d3d3d;
  --color-text: #f5f5f5;
  --color-text-muted: #a3a3a3;
  --color-text-subtle: #6e6e6e;
  --color-ink: #ffffff;
  --color-on-ink: #000000;
  --color-primary: #ffffff;
  --color-on-primary: #000000;
}
```

### D. Dark-First Electric Mint (from `assets/examples/skins.css`)
```css
:root {
  --color-bg: #0a0c0f;
  --color-surface: #11151a;
  --color-surface-muted: #171c22;
  --color-border: #222831;
  --color-border-strong: #2d3540;
  --color-text: #e7eaee;
  --color-text-muted: #9aa3b0;
  --color-ink: #e7eaee;
  --color-on-ink: #0a0c0f;
  --color-primary: #3ddc97;
  --color-primary-hover: #2fc485;
  --color-primary-soft: rgb(61 220 151 / 0.12);
  --color-primary-text: #5fe6ab;
  --color-on-primary: #03140c;
  --color-action: var(--color-primary);
  --color-on-action: var(--color-on-primary);
}
```

---

## 8. Color Mistakes to Ban

- **No purple/indigo-on-dark cliché** (`#0f172a` + `#8b5cf6` / `#6366f1`) unless explicitly requested by the brand.
- **No multi-hue gradients** on buttons, hero text, or every card background.
- **No white text on bright/light accents** (lime, yellow, cyan, soft pastel).
- **No competing accent hues**: max 1 brand primary (+ 1 optional secondary for `duo`).
- **No near-duplicate hexes** (`#3b82f6` vs `#3a7bd5` vs `#2563eb`): every color comes from `:root` tokens.
