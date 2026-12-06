# Nuansa UI/UX Design — Gemini Global Skill

Adaptasi khusus **Gemini** (Gemini CLI, Antigravity, Gemini Agents) dari skill [nuansa-ui-ux-design](https://github.com/zdansyah/nuansa-ui-ux-design-Skill-Agent) yang sebelumnya dioptimalkan untuk Claude Code / Claude.ai.

Skill ini bersifat **universal / global**: berlaku untuk **website apa pun, web app, SaaS, admin dashboard, toko online, single-function tools, portfolio, halaman auth, hingga mobile web / PWA / APK WebView** dalam bahasa dan framework apa saja (HTML/CSS/JS, Tailwind, React, Next.js, Vue, Laravel, Bootstrap) — **tanpa merusak fitur yang sudah ada**.

### Contoh Perbedaan Output di Gemini (Tanpa Skill vs Nuansa Gemini Skill)

![Perbedaan Output Gemini Tanpa Skill vs Nuansa Gemini Skill](docs/screenshots/gemini-before-after.jpg)

### Satu Skill Universal: Web, SaaS, Admin Dashboard, Dark Tech & Mobile/APK

![Satu Skill Universal Nuansa Gemini](docs/screenshots/nuansa-global-showcase.jpg)

---

## Kenapa Gemini Sebelumnya Kurang Mengikuti Versi Claude?

Saat dipakai di Gemini, versi Claude sering terasa "tidak diikuti" atau balik ke tampilan AI generik karena 5 perbedaan arsitektur:

1. **Terlalu banyak file referensi yang harus dibaca dulu (23 file):** Versi Claude memisah aturan inti ke 23 file di `references/` (~200 KB). Gemini cenderung langsung mengeksekusi kode sebelum membaca 23 file tersebut sehingga kehilangan aturan warna, tipografi, dan text budget.
2. **Aturan warna tersebar & tidak deterministik:** Rumus 60-30-10, pemilihan suhu kanvas, kalkulasi kontras `--color-on-primary` / `--color-primary-text`, dan dark mode terpecah di 5 file.
3. **Tidak ada larangan eksplisit terhadap "AI Cliché" Gemini:** Tanpa ban eksplisit (`Inter` + biru/ungu, purple-on-dark, gradient button, emoji sebagai ikon), Gemini kembali ke prior default-nya.
4. **Asumsi tools khusus Claude:** Memanggil `AskUserQuestion`, `~/.claude/skills/`, dan menganggap `check_all.js` (Playwright + axe-core) wajib selalu tersedia padahal di banyak environment Gemini Playwright tidak terpasang.
5. **Gate 5 fase yang birokratis:** Alih-alih langsung mengunci arah desain lalu mengeksekusi, alur 5 fase sering membuat Gemini berhenti di tengah jalan atau langsung melompat ke kode tanpa token.

### Yang Diubah di Versi Gemini Ini

- **`SKILL.md` Self-Contained:** Semua aturan inti (anti-cliché, 4-step workflow, 6-line Design Direction Lock, rumus 60-30-10, 6 arketipe warna siap pakai, batas jumlah kata, skala 4/8px) ada langsung di `SKILL.md`.
- **Few-Shot Asset Anchoring (Penutup Gap vs Claude Opus):** Alih-alih membiarkan Gemini mengarang CSS dari nol berdasarkan aturan abstrak, Gemini diwajibkan memakai starter mekanik & contoh HTML nyata sebelum mengkustomisasi token:
  - **Admin / Dashboard:** `assets/starter/nuansa.css` + `assets/examples/admin-produk.html` / `admin-statistik.html` + `assets/examples/skins.css`.
  - **Landing / SaaS:** **`assets/starter/landing.css`** *(baru)* + **`assets/examples/landing-showcase.html`** *(baru, mendukung `?skin=organic|editorial|swiss` & dark mode)*.
- **`references/color-selection.md`:** Panduan matematis & deterministik pemilihan warna (suhu kanvas → strategi aksen → turunan token otomatis → 5 mode palet `solid/pastel/tonal/duo/mono` → aturan dark mode).
- **`references/reference-benchmarks.md`:** Bedah nyata 3 web referensi Indonesia (`sewaroeng.my.id`, `senyawer.web.id`, `streadpay.com`) sebagai arketipe konkret:

| Benchmark | Karakter & Suhu Kanvas | Palet 60-30-10 | Tipografi & Sudut | Ciri Khas |
|---|---|---|---|---|
| **Sewaroeng** (`sewaroeng.my.id`) | Hangat, UMKM, organik | Sage off-white `#f5f6f2`, kartu `#ffffff`, tinta `#1a1f1b`, aksen hijau `#367346` | `Manrope` + mono struk · kartu `20px`, tombol pill `999px` | Mockup HP kasir interaktif + struk thermal bergerigi + mini-demo bento |
| **SeNyawer** (`senyawer.web.id`) | Editorial modern, creator SaaS | Putih `#ffffff` / `#fafafa` (dark `#000`/`#141414`), CTA `#111111`, **micro-aksen `#fe2c55`** (< 3%) | `Plus Jakarta Sans` (`-0.045em` display) · kartu `12–16px`, hero CTA pill | Mockup iPhone overlay live + stats strip 3 kolom + bento 7+5 / 5+7 |
| **StreadPay** (`streadpay.com`) | Swiss stark, fintech API | Putih `#ffffff` + band `#f4f4f4` (dark `#000`/`#0b0b0b`), CTA `#000000`, garis `#dedede` | `Schibsted Grotesk` + `IBM Plex Mono` · **tombol kotak `10px`** (bukan pill) | Bot QRIS animasi + kalkulator biaya interaktif + CTA band `#000` |

- **Anti-Bloat Copywriting Gate + [`copy_audit.py`](nuansa-ui-ux-design/scripts/copy_audit.py) *(baru)*:** Mencegah Gemini menulis teks panjang/basa-basi ("Selamat datang di...", "Solusi terbaik...", kartu penuh paragraf, section tambahan yang tidak diminta):
  - Batas keras jumlah kata: `<h1>` ≤ 8 kata, `<p>` UI ≤ 20 kata, deskripsi kartu ≤ 15 kata (total kartu ≤ 25 kata), tombol ≤ 3 kata, intro judul admin = 0 kata.
  - Daftar frasa AI fluff Indonesia & Inggris yang diblokir otomatis oleh `copy_audit.py --strict` (tanpa dependency eksternal, langsung jalan via Python bawaan).
- **Mandatory Verification Loop:** Wajib menjalankan `find_native_dialogs.py` + `copy_audit.py --strict` + `style_audit.py` + `check_all.js` (atau screenshot Chrome `375px` & `1280px`) dan inspeksi visual sebelum selesai — tidak berhenti di draft pertama.
- **`GEMINI.md` siap pakai:** File instruksi ringkas di root repo untuk ditempel langsung ke project Gemini CLI / Antigravity.

---

## Cara Pakai di Gemini

### 1. Gemini CLI (`~/.gemini/skills/` atau `.gemini/skills/`)
Salin folder `nuansa-ui-ux-design/` ke direktori skill Gemini CLI Anda:
```bash
# Global (untuk semua project)
cp -r nuansa-ui-ux-design ~/.gemini/skills/nuansa-ui-ux-design

# Atau per-project
cp -r nuansa-ui-ux-design /path/to/project/.gemini/skills/nuansa-ui-ux-design
```

### 2. Antigravity (`.agent/skills/` atau `~/.gemini/jetski/skills/`)
Salin folder `nuansa-ui-ux-design/` ke `.agent/skills/` di project atau `~/.gemini/jetski/skills/`.

### 3. Drop-in `GEMINI.md` (Paling Kuat untuk Gemini CLI / Project Rules)
Salin `GEMINI.md` ke root project Anda agar Gemini selalu mengunci *Design Direction*, token warna 60-30-10, dan larangan AI cliché di setiap sesi:
```bash
cp GEMINI.md /path/to/project/GEMINI.md
```

### 4. Contoh Prompt (Universal untuk Semua Jenis Produk)
> Rapikan tampilan admin panel ini biar modern dan minimalis, responsive, ganti semua alert() jadi modal, dan pastikan warnanya bisa diganti dari satu tempat.
>
> Buatkan UI aplikasi web / PWA / tools kalkulator / SaaS dashboard yang bersih, low-text, support light & dark mode, dan lolos cek 375px & 1280px.

---

## Struktur Repository

```text
├── GEMINI.md                        # Drop-in rules ringkas untuk root project Gemini CLI / Antigravity
├── README.md                        # Dokumentasi versi Gemini + analisis & cara pakai
├── dist/
│   └── nuansa-ui-ux-design.skill    # Archive paket skill siap distribusi
├── docs/
│   └── screenshots/
│       ├── gemini-before-after.jpg      # Perbandingan Gemini tanpa skill vs Nuansa Gemini Skill
│       └── nuansa-global-showcase.jpg   # Showcase nyata: Landing, Analytics Dashboard, Dark Tech, Swiss & Mobile/APK 375px
└── nuansa-ui-ux-design/
    ├── SKILL.md                     # Inti skill (self-contained untuk Gemini: anti-slop, 4-step, warna, token, verifikasi)
    ├── references/
    │   ├── color-selection.md       # [BARU] Rumus deterministik 60-30-10, suhu kanvas, turunan token & dark mode
    │   ├── reference-benchmarks.md  # [BARU] Bedah desain sewaroeng.my.id, senyawer.web.id, streadpay.com
    │   ├── design-direction.md      # Menentukan identitas visual unik per project + sameness check
    │   ├── style-presets.md         # 7 gaya preset + cara ekstrak gaya dari URL/gambar
    │   ├── design-tokens.md         # Template CSS vars / Tailwind / Bootstrap + dark mode
    │   ├── theming.md               # Runtime theming (Theme.apply, Theme.mountPicker)
    │   ├── visual-fundamentals.md   # 5 hukum dasar: 4/8px grid, whitespace, hierarki, 60-30-10, 1–2 font
    │   ├── standards.md             # Nilai default terukur semua elemen
    │   ├── layout-system.md         # Grid 12 kolom, alignment, split header, anatomi kartu
    │   ├── landing-page.md          # Formula landing page, hero mockup, bento mini-demo, copywriting ID
    │   ├── admin-panel.md           # Sidebar, topbar, filter, tabel responsif
    │   ├── data-dashboards.md       # KPI card, warna delta sesuai makna, grafik, format angka ID
    │   ├── components.md            # Button, action pair, form, modal, toast, chips, scroller
    │   ├── native-ui.md             # Pengganti alert/confirm/prompt, balon validasi, tooltip, input OS
    │   ├── content-clarity.md       # Diet teks & aturan 1-1-1 card
    │   ├── ux-flows.md              # Alur tugas utama, hitung langkah, sitemap
    │   ├── site-types.md            # Panduan per jenis website
    │   ├── mobile-app.md            # Bottom nav, sheet, safe area, thumb zone
    │   ├── frameworks-and-libraries.md # Tailwind, Bootstrap, AdminLTE, Stisla, Mazer, shadcn, MUI, Filament
    │   ├── states-and-edge-cases.md # Loading, empty, error, konten ekstrem
    │   ├── accessibility.md         # WCAG 2.2 AA
    │   ├── performance.md           # Core Web Vitals
    │   ├── discovery-questions.md   # Pertanyaan selera ringkas (opsional, skippable)
    │   ├── reference-images.md      # Borrow vs leave behind untuk screenshot referensi
    │   ├── heuristics.md            # Evaluasi 10 heuristik Nielsen
    │   └── audit-checklist.md       # Checklist audit halaman & QA akhir
    ├── assets/                      # starter/nuansa.css, starter/landing.css, examples/ (admin-produk, admin-statistik, landing-showcase), theme.js/.css, ui-feedback.js/.css, ui-controls.css, ui-scroll.js, charts.js
    ├── scripts/                     # check_all.js, responsive_check.js, state_check.js, find_pages.py, find_native_dialogs.py, copy_audit.py, style_audit.py, extract_colors.py, analyze_references.py, extract_design.js, before_after.js, make_styleguide.py, login_state.js
    └── evals/                       # Suite evaluasi kasus uji
```

---

## Uji Cepat Script

```bash
python nuansa-ui-ux-design/scripts/find_native_dialogs.py path/ke/project
python nuansa-ui-ux-design/scripts/copy_audit.py path/ke/project --strict
python nuansa-ui-ux-design/scripts/style_audit.py path/ke/project
node   nuansa-ui-ux-design/scripts/check_all.js --root path/ke/project
python nuansa-ui-ux-design/scripts/extract_colors.py logo.png
```
