#!/usr/bin/env python3
"""Audit UI copy bloat: flags wordy headings, long paragraphs, bloated cards,
multi-word buttons, and generic AI marketing fluff in HTML/JSX/Vue/Blade/PHP.

Zero external dependencies (Python stdlib only). Works alongside
find_native_dialogs.py and style_audit.py.

Usage:
    python copy_audit.py <project-root> [--strict] [--json]
"""
import argparse
import html.parser
import json
import os
import re
import sys

EXTS = {
    ".html", ".htm", ".php", ".blade.php", ".twig", ".jinja", ".jinja2", ".j2",
    ".njk", ".hbs", ".erb", ".ejs", ".vue", ".svelte", ".astro", ".jsx", ".tsx",
}
SKIP_DIRS = {
    "node_modules", "vendor", "bower_components", "dist", "build", "out", ".next",
    ".nuxt", ".svelte-kit", ".output", "coverage", ".git", "storage", "__pycache__",
    ".venv", "venv", ".cache", "evals",
}

FLUFF_PATTERNS = [
    # Indonesian AI / dated filler
    (r"\bselamat datang di\b", "hapus intro 'Selamat datang di...'"),
    (r"\bsolusi (?:terbaik|terlengkap|terpercaya|digital modern|inovatif)\b", "ganti klaim 'solusi terbaik/terlengkap' dengan fakta spesifik"),
    (r"\bdirancang khusus untuk\b", "langsung sebut manfaatnya tanpa 'dirancang khusus untuk'"),
    (r"\bdengan teknologi (?:canggih|terkini|modern|ai)\b", "hapus buzzword 'teknologi canggih/modern'"),
    (r"\bmemudahkan anda dalam\b", "pakai kalimat aktif langsung tanpa 'memudahkan Anda dalam'"),
    (r"\banda dapat dengan mudah\b", "hapus basa-basi 'Anda dapat dengan mudah'"),
    (r"\bklik di sini\b", "ganti 'Klik di sini' dengan kata kerja + objek"),
    (r"\btingkatkan produktivitas\b", "ganti klaim umum dengan angka/hasil nyata"),
    (r"\bjangan ragu untuk\b", "hapus filler 'jangan ragu untuk'"),
    (r"\bhalaman ini berisi\b", "hapus deskripsi berulang 'halaman ini berisi...'"),
    # English AI / marketing filler
    (r"\bwelcome to (?:the future|our|your)\b", "remove 'Welcome to...' filler"),
    (r"\b(?:next-gen|cutting-edge|revolutionary|game-changing|all-in-one solution)\b", "replace hype buzzword with concrete capability"),
    (r"\b(?:supercharge|empower|unlock the power of|streamline your workflow)\b", "replace AI cliché verb with plain action"),
    (r"\beffortlessly\b", "remove adverb fluff 'effortlessly'"),
    (r"\bclick here\b", "use verb + object button label"),
]
FLUFF_RE = [(re.compile(p, re.I), hint) for p, hint in FLUFF_PATTERNS]

WORD_RE = re.compile(r"[\w'’%-]+", re.UNICODE)


def words(text):
    # Strip template expressions like {{ ... }} or { ... } before counting words
    cleaned = re.sub(r"\{\{.*?\}\}|\{[^}]*\}", " ", text)
    return WORD_RE.findall(cleaned)


class CopyParser(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.items = []
        self.card_stack = []

    def _exempt(self):
        for tag, attrs in self.stack:
            cls = attrs.get("class", "")
            if tag in ("script", "style", "noscript", "svg", "pre", "code", "table", "article", "template"):
                return True
            if "prose" in cls.split() or "data-long-text" in attrs or "data-no-text-check" in attrs:
                return True
            if attrs.get("aria-hidden") == "true":
                return True
        return False

    def handle_starttag(self, tag, attrs_list):
        attrs = dict(attrs_list)
        if not attrs.get("class") and attrs.get("className"):
            attrs["class"] = attrs["className"]
        line = self.getpos()[0]
        self.stack.append((tag, attrs))
        cls_tokens = set(re.split(r"\s+", attrs.get("class", "")))
        is_card = bool(cls_tokens & {"card", "bento-card", "step-card", "stat"})
        if is_card and not self._exempt():
            self.card_stack.append({"line": line, "words": 0, "tag": tag, "cls": attrs.get("class", "")})
        if tag in ("h1", "h2", "h3", "p", "button", "a", "li") and not self._exempt():
            self.items.append({"tag": tag, "attrs": attrs, "line": line, "buf": [], "depth": len(self.stack)})

    def handle_data(self, data):
        if self._exempt():
            return
        w_count = len(words(data))
        if self.card_stack:
            self.card_stack[-1]["words"] += w_count
        for it in self.items:
            if len(self.stack) >= it["depth"]:
                it["buf"].append(data)

    def handle_endtag(self, tag):
        if not self.stack:
            return
        depth = len(self.stack)
        # Flush any item at this depth
        still_open = []
        for it in self.items:
            if it["depth"] == depth and it["tag"] == tag:
                txt = " ".join(" ".join(it["buf"]).split())
                if txt:
                    it["text"] = txt
                    self._check_item(it)
            else:
                still_open.append(it)
        self.items = still_open

        top_tag, top_attrs = self.stack.pop()
        cls_tokens = set(re.split(r"\s+", top_attrs.get("class", "")))
        if (cls_tokens & {"card", "bento-card", "step-card", "stat"}) and self.card_stack:
            c = self.card_stack.pop()
            if c["words"] > 25:
                self.findings.append({
                    "line": c["line"], "kind": "bloated-card",
                    "detail": f"card has {c['words']} words (limit ≤ 25; 1-1-1 rule)",
                })

    def __init_findings__(self):
        self.findings = []

    def _check_item(self, it):
        tag = it["tag"]
        txt = it["text"]
        cls = it["attrs"].get("class", "")
        cls_tokens = set(re.split(r"\s+", cls))
        wc = len(words(txt))
        line = it["line"]

        for rx, hint in FLUFF_RE:
            if rx.search(txt):
                self.findings.append({"line": line, "kind": "fluff", "detail": f'"{txt[:55]}" -> {hint}'})
                break

        if tag in ("h1", "h2", "h3") and wc > 8:
            self.findings.append({"line": line, "kind": "long-heading", "detail": f"<{tag}> {wc} words (limit ≤ 8): \"{txt[:60]}\""})
        elif tag == "p":
            limit = 15 if self.card_stack else 20
            if wc > limit:
                self.findings.append({"line": line, "kind": "long-paragraph", "detail": f"<p> {wc} words (limit ≤ {limit}): \"{txt[:60]}\""})
        elif (tag == "button" or (tag == "a" and ("btn" in cls or "cta" in cls))) and not (cls_tokens & {"card", "bento-card", "step-card", "stat"}):
            # Count alphabetic words (ignore numbers/prices like Rp14.000)
            alpha_words = [w for w in words(txt) if re.search(r"[^\W\d_]", w, re.U) and not re.match(r"^Rp\d", w)]
            if len(alpha_words) > 3:
                self.findings.append({"line": line, "kind": "long-button", "detail": f"button {len(alpha_words)} words (limit ≤ 3): \"{txt[:45]}\""})


def audit_file(path):
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            src = f.read()
    except OSError:
        return []
    p = CopyParser()
    p.__init_findings__()
    try:
        p.feed(src)
        p.close()
    except Exception:
        return []
    # Deduplicate by (line, kind)
    seen = set()
    out = []
    for item in p.findings:
        k = (item["line"], item["kind"])
        if k not in seen:
            seen.add(k)
            out.append(item)
    return out


def walk_files(target):
    if os.path.isfile(target):
        yield target
        return
    for dp, dns, fns in os.walk(target):
        dns[:] = [d for d in dns if d not in SKIP_DIRS and not d.startswith(".")]
        for fn in sorted(fns):
            low = fn.lower()
            if any(low.endswith(ext) for ext in EXTS):
                yield os.path.join(dp, fn)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target", nargs="?", default=".")
    ap.add_argument("--strict", action="store_true", help="exit 1 if any copy bloat or fluff is found")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    results = []
    files_scanned = 0
    for fp in walk_files(a.target):
        files_scanned += 1
        fs = audit_file(fp)
        if fs:
            results.append({"file": os.path.relpath(fp, a.target) if os.path.isdir(a.target) else fp, "findings": fs})

    total = sum(len(r["findings"]) for r in results)
    if a.json:
        print(json.dumps({"files_scanned": files_scanned, "total_findings": total, "results": results}, indent=2))
        sys.exit(1 if a.strict and total else 0)

    print(f"Copy audit — {files_scanned} file(s) scanned, {total} issue(s) found")
    for r in results:
        print(f"\n  {r['file']}:")
        for f in r["findings"]:
            print(f"    L{f['line']} [{f['kind']}] {f['detail']}")
    if not total:
        print("  Clean copy: concise headings, short cards, ≤3-word buttons, zero AI fluff.")
    sys.exit(1 if a.strict and total else 0)


if __name__ == "__main__":
    main()
