#!/usr/bin/env python3
"""Estimate the timing of an Arabic voiceover script and build a storyboard skeleton.

Input: a text file with one voiceover line per row. Optional on-screen text after " || ".
    التسويف لا يدمّرك دفعةً واحدة. || التسويف
    يبدأ بجملة صغيرة: سأبدأ غدًا. || سأبدأ غدًا

Usage:
  python3 script_timing.py script.txt --target 30 --voice tts
  python3 script_timing.py script.txt --target 45 --voice human --csv storyboard.csv
  python3 script_timing.py script.txt --wps 1.6          # custom words per second

Voices (words per second, pauses included): tts 1.4, human 1.75, fast 2.2.
Pause after a sentence end (. ؟ !): +0.45 s; after a comma or colon (، : ؛ …): +0.2 s.
Exit code 0 if within target (±10%), 1 if over or far under.
"""
import argparse
import csv
import re
import sys

VOICES = {"tts": 1.4, "human": 1.75, "fast": 2.2}
WORD = re.compile(r"[ء-ي٠-٩۰-۹A-Za-z0-9]+")
HARAKAT = re.compile(r"[ً-ْٰـ]")


def words(s):
    return WORD.findall(HARAKAT.sub("", s))


def line_seconds(text, wps):
    n = len(words(text))
    t = n / wps
    t += 0.45 * len(re.findall(r"[.؟?!]", text))
    t += 0.2 * len(re.findall(r"[،,:؛…]", text))
    return n, t


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("script")
    ap.add_argument("--target", type=float, default=30, help="target length in seconds")
    ap.add_argument("--voice", choices=VOICES, default="tts")
    ap.add_argument("--wps", type=float, help="override words per second")
    ap.add_argument("--csv", help="write a storyboard skeleton CSV here")
    a = ap.parse_args()
    wps = a.wps or VOICES[a.voice]
    # speech-only rate: the table rates include pauses, so remove the average pause share
    speech_wps = wps * 1.18  # calibrated on a 47-word ar-SA TTS script: 33.6 s measured

    rows, t = [], 0.0
    for raw in open(a.script, encoding="utf-8").read().splitlines():
        if not raw.strip():
            continue
        vo, _, ost = raw.partition("||")
        vo, ost = vo.strip(), ost.strip()
        n, dur = line_seconds(vo, speech_wps)
        warn = []
        if n > 14:
            warn.append("جملة طويلة (>14 كلمة)")
        if ost and len(words(ost)) > 4:
            warn.append("نص الشاشة أطول من 4 كلمات")
        if ost:
            vw = words(vo)
            missing = [w for w in words(ost) if not w.isdigit() and not any(v == w or (v.endswith(w) and len(v) - len(w) <= 2) for v in vw)]
            if missing:
                warn.append("نص الشاشة فيه كلمات لا تُقال: " + " ".join(missing))
        rows.append(dict(n=len(rows) + 1, start=t, end=t + dur, words=n, vo=vo, ost=ost, warn="؛ ".join(warn)))
        t += dur

    total_words = sum(r["words"] for r in rows)
    budget = int(a.target * wps)
    print(f"| # | الوقت | كلمات | التعليق الصوتي | نص على الشاشة | ملاحظات |\n|---|---|---|---|---|---|")
    for r in rows:
        print(f"| {r['n']} | {r['start']:.1f}–{r['end']:.1f} | {r['words']} | {r['vo']} | {r['ost']} | {r['warn']} |")
    if rows and rows[0]["end"] > 3.5:
        print("\n⚠️ الافتتاحية (السطر الأول) أطول من 3.5 ثانية: اختصرها.")
    ratio = t / a.target if a.target else 1
    status = "✅ ضمن الهدف" if 0.9 <= ratio <= 1.1 else ("⚠️ أطول من الهدف" if ratio > 1.1 else "⚠️ أقصر بكثير من الهدف")
    print(f"\nالمدة المقدّرة: {t:.1f} ث | الهدف: {a.target:.0f} ث | الكلمات: {total_words} (الميزانية ≈ {budget}) | {status}")
    if ratio > 1.1:
        print(f"احذف نحو {max(1, total_words - budget)} كلمة، ولا تسرّع الصوت.")
    print("التقدير تقريبي: قِس المدة الحقيقية بعد التسجيل أو TTS.")

    if a.csv:
        with open(a.csv, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["#", "start", "end", "voiceover", "on_screen_text", "visual_action", "sfx", "notes"])
            for r in rows:
                w.writerow([r["n"], f"{r['start']:.1f}", f"{r['end']:.1f}", r["vo"], r["ost"], "", "", r["warn"]])
        print(f"storyboard → {a.csv}")
    return 0 if 0.9 <= ratio <= 1.1 else 1


if __name__ == "__main__":
    sys.exit(main())
