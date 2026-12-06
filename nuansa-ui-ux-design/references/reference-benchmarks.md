# Reference Benchmarks — Real Indonesian SaaS & Product Patterns

These three live Indonesian product sites demonstrate how the **Nuansa UI/UX invariants** (clean structure, low text, 60-30-10 color, 1–2 fonts, hairline borders, product-as-hero) produce **three completely distinct visual identities** instead of one generic template.

Use them as calibrated archetypes when designing landing pages, product sites, or SaaS apps. Never copy their brand names, logos, or copy — borrow their **system** (palette discipline, type scale, radii, section rhythm, and live interactive mini-demos).

---

## 1. `sewaroeng.my.id` — Warm Organic Utility (UMKM / Retail / Food / Local SaaS)

**Feel:** Hangat, praktis, jujur, membumi (*warung & struk thermal*).

| Dimension | Measured Specification |
|---|---|
| **Color 60-30-10** | Canvas `#f5f6f2` (warm sage off-white) · Surface `#ffffff` / muted `#eef0ea` · Border `1px solid #e3e6df` · Ink `#1a1f1b` · Muted `#5f665f` · Brand Primary `#367346` (hover `#2d5f3a`, soft `#e8f2ea`) |
| **Typography** | **1 font family** (`Manrope`, weights 200–800) + `ui-monospace` ONLY for the thermal receipt preview. `h1` `clamp(36px, 8.5vw, 56px)` weight `800`, `-0.02em` tracking, two-tone (`#1a1f1b` + `.muted` `#5f665f` at `0.78em`). Body `16px` / `1.6`. |
| **Shape & Depth** | Cards `20px`, controls `12px`, buttons `999px` pill (`48px` min-height). Cards use `1px solid #e3e6df` border + subtle lift on hover (`translateY(-3px)`). |
| **Container & Layout** | `1120px` max-width · Sticky frosted navbar (`64px`, `blur(12px)`, `1px` bottom border) · 2-col split hero (`1.05fr 1fr`) · 4-col proof strip · 3-col Bento grid (`.wide` = span 2) · 3-col numbered steps · `760px` FAQ accordion · Full-bleed `#367346` footer. |
| **Signature Details** | 1) Live interactive POS Android phone mockup in the hero + floating serrated thermal receipt (`conic-gradient` teeth mask). 2) Bento cards with **real interactive HTML/CSS mini-demos** (animated barcode laser, clickable `pcs/renceng/dus` unit chips, hourly revenue bars). |
| **Why it feels clean** | Soft sage-tinted background lets pure `#ffffff` cards stand out without heavy drop shadows; green `#367346` is reserved strictly for primary CTAs, active chips, and the footer band. |

---

## 2. `senyawer.web.id` — Monochrome Editorial + Micro-Brand Pop (Creator / Modern SaaS)

**Feel:** Cepat, modern, presisi, berani (*Vercel/Linear-inspired dengan aksen TikTok LIVE*).

| Dimension | Measured Specification |
|---|---|
| **Color 60-30-10** | Light: bg `#ffffff`, surface `#fafafa`, muted `#f5f5f5`, border `#e5e5e5`, ink/CTA `#111111`, text-2 `#555555` · Dark (`[data-theme="dark"]`): bg `#000000`, surface `#141414`, border `#222222`, ink/CTA `#ffffff` · **Micro-Accent:** `#fe2c55` (used ONLY on uppercase `.section-label` kickers, `LIVE` badge, and donor highlight — < 3% of screen!) |
| **Typography** | **1 font family** (`Plus Jakarta Sans`, weights 400–800) + `SF Mono` for code/numbers. `h1` `clamp(2.75rem, 5.6vw, 4.5rem)`, weight `800`, `line-height: 1.02`, **`letter-spacing: -0.045em`**, two-tone (`--text` + `--text-2`). Kickers `12–13px` uppercase, `+0.08em` tracking. |
| **Shape & Depth** | Crisp soft radius (`8px` / `12px` / `16px` / `20px`) + `999px` pill for hero CTA & badges. Hairline `1px solid var(--border)` on every card and stat cell; hover lift `translateY(-3px)`. |
| **Container & Layout** | `1120px` max-width · Sticky frosted navbar (`56px`) with 3-way theme segmented toggle (`Terang / Sistem / Gelap`) + `Dashboard` CTA · 2-col split hero (`1.2fr 0.8fr`) with compact 3-cell `.stats` strip (`< 3 dtk`, `0%`, `5 menit`) · 3-col step cards joined by dashed horizontal connectors (`40px`) + watermark `01–03` · Asymmetric 12-col Bento (`7+5`, `5+7`) · 3-col footer (`2fr 1fr 1fr`). |
| **Signature Details** | 1) CSS-only iPhone Pro Max mockup (`cqw` responsive sizing) running synchronized live donation alert + floating heart animations. 2) Bento mini-demos built with real UI components: live toast preview (`2,8 dtk`), quick nominal chips (`☕ 1rb`, `🍜 10rb`, `💎 100rb`), and struck-through moderation filter chips. |
| **Why it feels clean** | Primary buttons are pure `#111111` (not neon red!), keeping `#fe2c55` strictly as a micro-spotlight so the page looks high-fashion and calm in both light and dark modes. |

---

## 3. `streadpay.com` — Swiss Stark Editorial (Fintech / Developer API / B2B Tool)

**Feel:** Tegas, teknis, transparan, tanpa basa-basi (*Swiss typography + developer documentation*).

| Dimension | Measured Specification |
|---|---|
| **Color 60-30-10** | Light: `#ffffff` + `--bg-alt: #f4f4f4`, surface `#f7f7f7`, text & primary CTA `#000000`, borders `#dedede` / `#ececec` · Dark: `#000000` + `#0b0b0b`, surface `#141414`, CTA `#ffffff` on `#000000` · Code blocks always dark (`#0b0b0b` bg, `#e8e8e8` text) · Zero chromatic accent outside semantic statuses (`#157a3f`, `#a35a00`, `#c2321f`). |
| **Typography** | **2 paired families:** `"Schibsted Grotesk"` (weights 400–800) for UI/headings + `"IBM Plex Mono"` for bot commands (`/beli 100 diamond`), API snippets, and tabular figures. `.hero-title` `clamp(2.5rem, 5.6vw, 4.25rem)`, weight `800`, `line-height: 0.98`, `letter-spacing: -0.04em`. |
| **Shape & Depth** | **Crisp rectangular-rounded (`10px`) buttons and inputs** (`--r: 10px`, `--r-lg: 16px`) — NOT pill buttons! Only the segmented calculator toggle uses `999px`. Flat structural hairline borders (`1px solid #dedede`); shadows disabled in dark mode. |
| **Container & Layout** | `1160px` max-width · Sticky `68px` navbar · 2-col hero (`1.15fr 0.85fr`, `gap: 64px`) with oversized `6%` opacity watermark brand mark · Payment method logo/text strip (`BCA`, `Mandiri`, `BRI`, `BNI`, `GoPay`, `OVO`, `DANA`, `ShopeePay`) · 4-col editorial numbered steps (`1px solid #dedede` top border + `40px` bold `1–4` tick) · `#f4f4f4` split pricing section (`0.8fr 1.2fr`) with live interactive fee calculator · Full-bleed `#000000` CTA band with inverted white button. |
| **Signature Details** | 1) Continuous 5-stage animated Telegram-style bot checkout inside a CSS iPhone Pro mockup. 2) Interactive pricing transparency card: toggling `Pembeli` vs `Penjual` dynamically reorders calculation rows (`order: 1..4`) and proves exact `Rp` payout before signing up. |
| **Why it feels clean** | Proves you don't need pills, pastels, or bright accents to look premium: crisp `10px` corners, stark `#000`/`#fff` contrast, generous `96–112px` section breathing room, and `1px` structural hairlines create immediate developer trust. |

---

## Quick Comparison Matrix (How to Avoid "Same-Looking" Sites)

| Feature | Sewaroeng | SeNyawer | StreadPay |
|---|---|---|---|
| **Palette Mood** | Warm sage `#f5f6f2` + Forest `#367346` | Pure `#fff`/`#000` + Crimson `#fe2c55` pop | Pure `#fff`/`#000` Swiss Monochrome |
| **Primary Button** | `#367346` pill (`999px`) | `#111111` pill (`999px`) | `#000000` crisp rect (`10px`) |
| **Display Font** | `Manrope` (warm geometric) | `Plus Jakarta Sans` (modern neutral) | `Schibsted Grotesk` + `IBM Plex Mono` |
| **Hero Visual** | Interactive POS phone + thermal receipt | Animated stream overlay phone | 5-stage Telegram QRIS bot phone |
| **Proof / Steps** | 4-col strip + 3-col cards | 3-stat box + 3-col dashed steps | Bank/e-wallet strip + 4-col top-ruled steps |
| **Interactive Demo** | Live add-to-cart POS + unit chips | Live alert/filter mini-demos in Bento | Live interactive QRIS fee calculator |
