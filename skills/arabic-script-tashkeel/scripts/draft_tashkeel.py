#!/usr/bin/env python3
"""Machine draft of tashkeel with the offline rule-based tool mishkal.

The output is a SUGGESTION ONLY: mishkal makes real mistakes (passive verbs,
homographs, verb vs noun). Review every word before using it.

Usage:
  pip install mishkal
  python3 draft_tashkeel.py script.txt            # one sentence per line
  python3 draft_tashkeel.py --text "جملة عربية"
"""
import argparse
import sys
import warnings

warnings.filterwarnings("ignore")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("--text", action="store_true", help="treat input as text, not a file path")
    a = ap.parse_args()
    try:
        import mishkal.tashkeel as tk
    except ImportError:
        print("mishkal is not installed: pip install mishkal", file=sys.stderr)
        return 2
    lines = [a.input] if a.text else open(a.input, encoding="utf-8").read().splitlines()
    v = tk.TashkeelClass()
    for line in lines:
        print(v.tashkeel(line).strip() if line.strip() else "")
    print("\n[draft only: verify every word, mishkal is often wrong on passive verbs and homographs]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
