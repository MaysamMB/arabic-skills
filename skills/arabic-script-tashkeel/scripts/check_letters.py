#!/usr/bin/env python3
"""Check that adding tashkeel did not change any letters.

Usage:
  python3 check_letters.py original.txt diacritized.txt
  python3 check_letters.py --text "النص الأصلي" "النَّصُّ الأَصْلِيُّ"

Exit code 0 when the bare letters match, 1 otherwise (differences are printed).
Also warns about tatweel, Persian ya/kaf and invisible control characters.
"""
import argparse
import difflib
import re
import sys
import unicodedata

HARAKAT = re.compile(r"[ً-ْٰ]")
TATWEEL = "ـ"
SUSPICIOUS = {
    "ی": "Persian ya (U+06CC), use ي (U+064A)",
    "ک": "Persian kaf (U+06A9), use ك (U+0643)",
    "ـ": "tatweel (U+0640)",
    "\u200C": "zero-width non-joiner (U+200C)",
    "\u200D": "zero-width joiner (U+200D)",
    "\u200E": "left-to-right mark (U+200E)",
    "\u200F": "right-to-left mark (U+200F)",
    "\u061C": "Arabic letter mark (U+061C)",
    "\uFEFF": "byte order mark (U+FEFF)",
}


def bare(s: str) -> str:
    s = unicodedata.normalize("NFC", s)
    return HARAKAT.sub("", s).replace(TATWEEL, "")


def warnings(label: str, s: str) -> list[str]:
    out = []
    for ch, why in SUSPICIOUS.items():
        n = s.count(ch)
        if n:
            out.append(f"{label}: {n} x {why}")
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("original")
    ap.add_argument("diacritized")
    ap.add_argument("--text", action="store_true", help="treat the two arguments as text, not file paths")
    a = ap.parse_args()
    if a.text:
        old, new = a.original, a.diacritized
    else:
        old = open(a.original, encoding="utf-8").read()
        new = open(a.diacritized, encoding="utf-8").read()

    for w in warnings("original", old) + warnings("diacritized", new):
        print("WARNING", w)

    bo, bn = bare(old).split(), bare(new).split()
    if bo == bn:
        print(f"OK: letters identical ({len(bo)} words)")
        return 0
    print("CHANGED: the bare letters differ")
    for line in difflib.unified_diff(bo, bn, "original", "diacritized", lineterm="", n=1):
        print(line)
    return 1


if __name__ == "__main__":
    sys.exit(main())
