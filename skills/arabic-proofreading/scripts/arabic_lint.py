#!/usr/bin/env python3
"""Mechanical checks for Arabic text, as a first pass before human/Claude proofreading.

Usage:
  python3 arabic_lint.py input.txt [--json]
  python3 arabic_lint.py --text "النص هنا" [--json]

Every finding is a SUGGESTION: names, quotations and deliberate style can be false positives.
Exit code: 0 = no findings, 1 = findings, 2 = usage error.
"""
import argparse
import json
import re
import sys
import unicodedata

AR = "؀-ۿ"
HARAKAT = "ً-ْٰ"

# Frequent misspellings: wrong -> right. Whole-word matches only (diacritics ignored).
MISSPELLINGS = {
    "إنشاء الله": "إن شاء الله", "انشاء الله": "إن شاء الله", "انشالله": "إن شاء الله", "إنشالله": "إن شاء الله",
    "ان شاء الله": "إن شاء الله",
    "لاكن": "لكن", "لاكنه": "لكنه", "هاذا": "هذا", "هاذه": "هذه", "هاذي": "هذه", "ذالك": "ذلك", "هاؤلاء": "هؤلاء",
    "هائولاء": "هؤلاء", "اللذي": "الذي", "اللتي": "التي", "الذى": "الذي", "التى": "التي", "فى": "في",
    "شيئ": "شيء", "جزئ": "جزء", "هدوئ": "هدوء", "بطئ": "بطء", "ضوئ": "ضوء", "شاطيء": "شاطئ", "مسئلة": "مسألة",
    "ابتداءا": "ابتداءً", "ابتداءاً": "ابتداءً", "انتهاءا": "انتهاءً", "انتهاءاً": "انتهاءً", "سواءا": "سواءً", "سواءاً": "سواءً",
    "إبن": "ابن", "إبنة": "ابنة", "إسم": "اسم", "إثنان": "اثنان", "إثنين": "اثنين", "إمرأة": "امرأة",
    "الى": "إلى", "انت": "أنت", "انتم": "أنتم", "انا": "أنا", "اذا": "إذا", "او": "أو", "ايضا": "أيضًا", "اكثر": "أكثر",
    "اول": "أول", "الان": "الآن", "امام": "أمام",
    "مهندسوا": "مهندسو", "معلموا": "معلمو", "سوف لن": "لن", "لاسيما": "لا سيّما",
}
# Hamzat al-wasl written as qat' on masdars of 5/6-letter verbs (after optional و/ف/ب/ك/ل and ال).
# Patterns are kept narrow on purpose, so 4-letter masdars (إنتاج، إنشاء، إنسان) are NOT flagged.
L = "\u0621-\u064A"
WASL_PATTERNS = [
    re.compile(f"^إست[{L}]{{3,}}"),            # استفعال / استفعل: استخدام، استقبال
    re.compile(f"^إ[{L}]ت[{L}]ا[{L}]"),         # افتعال: اجتماع، احترام، انتظار، امتحان
    re.compile(f"^إن[{L}][{L}]ا[{L}]"),         # انفعال: انطلاق، انسحاب
]
PREFIX = re.compile(f"^(?:و|ف)?(?:ب|ك|ل)?(?:ال)?")
# Particles/pronouns that need hamzat al-qat'. Flag the bare-alef spelling only.
QAT_WORDS = {"الى": "إلى", "انت": "أنت", "انتم": "أنتم", "انا": "أنا", "اذا": "إذا", "او": "أو"}
INVISIBLE = {"\u200C": "ZWNJ", "\u200D": "ZWJ", "\u200E": "LRM", "\u200F": "RLM", "\u061C": "ALM", "\uFEFF": "BOM"}
LATIN_PUNCT = {",": "،", ";": "؛", "?": "؟"}


def strip_h(s):
    return re.sub(f"[{HARAKAT}]", "", s)


def findings(text):
    out = []

    def add(line, col, kind, found, suggest, note=""):
        out.append(dict(line=line, col=col, type=kind, found=found, suggestion=suggest, note=note))

    for ln, raw in enumerate(text.splitlines(), 1):
        line = unicodedata.normalize("NFC", raw)
        bare = strip_h(line)
        # map bare-index -> original column (approximate: count non-harakat chars)
        idx_map = [i for i, ch in enumerate(line) if not re.match(f"[{HARAKAT}]", ch)]
        col = lambda i: (idx_map[i] if i < len(idx_map) else len(line)) + 1

        # Latin punctuation adjacent to Arabic letters
        for m in re.finditer(r"[,;?]", line):
            i = m.start()
            ctx = line[max(0, i - 3):i + 3]
            if re.search(f"[{AR}]", ctx) and not re.match(r"\d,\d", line[max(0, i - 1):i + 2]):
                add(ln, i + 1, "ترقيم", m.group(), LATIN_PUNCT[m.group()], "علامة لاتينية داخل نص عربي")
        # space before punctuation
        for m in re.finditer(r"(?<=\S) +([،؛؟!.:,;?])", line):
            add(ln, m.start() + 1, "ترقيم", m.group(), m.group(1), "مسافة قبل علامة الترقيم")
        # missing space after punctuation (Arabic letter right after)
        for m in re.finditer(f"([،؛؟!:])(?=[{AR}])", line):
            add(ln, m.start() + 1, "ترقيم", m.group(1), m.group(1) + " ", "لا توجد مسافة بعد علامة الترقيم")
        for m in re.finditer(f"(?<=[{AR}])\\.(?=[{AR}])", line):
            add(ln, m.start() + 1, "ترقيم", ".", ". ", "لا توجد مسافة بعد النقطة")
        # double spaces
        for m in re.finditer(r"(?<=\S)  +(?=\S)", line):
            add(ln, m.start() + 1, "تنسيق", "مسافتان", "مسافة واحدة")
        # repeated word
        for m in re.finditer(f"(?<![{AR}])([{AR}]{{2,}})\\s+\\1(?![{AR}])", bare):
            add(ln, col(m.start()), "تكرار", m.group(), m.group(1), "كلمة مكررة")
        # tatweel, Persian letters, invisible chars
        for m in re.finditer("ـ+", line):
            add(ln, m.start() + 1, "حروف", "ـ", "", "تطويل (كشيدة)")
        for m in re.finditer("[یک]", line):
            add(ln, m.start() + 1, "حروف", m.group(), {"ی": "ي", "ک": "ك"}[m.group()], "حرف فارسي بدل العربي")
        for ch, name in INVISIBLE.items():
            for m in re.finditer(ch, line):
                add(ln, m.start() + 1, "حروف", name, "", "رمز غير مرئي")
        # mixed digits
        if re.search(r"[0-9]", line) and re.search(r"[\u0660-\u0669\u06F0-\u06F9]", line):
            add(ln, 1, "تنسيق", "0-9 + ٠-٩", "نظام أرقام واحد", "خلط بين الأرقام العربية والهندية في السطر")
        # misspellings dictionary (longest first so multi-word phrases win)
        for wrong in sorted(MISSPELLINGS, key=len, reverse=True):
            for m in re.finditer(f"(?<![{AR}])(و|ف|ب|ل|ك)?{re.escape(wrong)}(?![{AR}])", bare):
                if wrong in QAT_WORDS and m.group(1):
                    pass  # still an error with a prefix (والى → وإلى)
                add(ln, col(m.start()), "إملاء", m.group(), (m.group(1) or "") + MISSPELLINGS[wrong], "خطأ إملائي شائع")
        # missing alef after waw al-jama'a following لم / لن / أن / كي / لكي / حتى
        for m in re.finditer(f"(?<![{L}])(لم|لن|أن|ان|كي|لكي|حتى)\\s+([{L}]{{2,}}و)(?![{L}])", bare):
            add(ln, col(m.start(2)), "إملاء", m.group(2), m.group(2) + "ا", "ألف الجماعة بعد واو الجماعة (تحقق أنه فعل جمع)")
        # hamzat al-wasl written as qat'
        for m in re.finditer(f"[{L}]+", bare):
            w = m.group(); p = PREFIX.match(w).group(); body = w[len(p):]
            if body.startswith("إ") and any(r.match(body) for r in WASL_PATTERNS):
                add(ln, col(m.start()), "إملاء", w, p + "ا" + body[1:], "همزة وصل في مصدر الفعل الخماسي أو السداسي")
    # dedupe (same line/col/type/found)
    seen, uniq = set(), []
    for f in out:
        k = (f["line"], f["col"], f["type"], f["found"])
        if k not in seen:
            seen.add(k); uniq.append(f)
    return sorted(uniq, key=lambda f: (f["line"], f["col"]))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input", help="file path, or text with --text")
    ap.add_argument("--text", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    text = a.input if a.text else open(a.input, encoding="utf-8").read()
    res = findings(text)
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        if not res:
            print("لا توجد ملاحظات آلية. (No mechanical findings.)")
        else:
            print("| السطر:العمود | النوع | الموجود | المقترح | ملاحظة |\n|---|---|---|---|---|")
            for f in res:
                print(f"| {f['line']}:{f['col']} | {f['type']} | {f['found']} | {f['suggestion']} | {f['note']} |")
            print(f"\n{len(res)} ملاحظة آلية: تحقّق من كل واحدة في سياقها.")
    return 1 if res else 0


if __name__ == "__main__":
    sys.exit(main())
