# Changelog

## 0.2.1 (2026-12-13)

- Security: every push and pull request now runs [NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector) (static, pinned commit) on all skills and fails on any HIGH or CRITICAL finding; SARIF goes to GitHub code scanning.
- Fix: `arabic_lint.py` and `check_letters.py` stored the invisible characters they detect (ZWNJ, ZWJ, LRM, RLM, ALM, BOM) as raw hidden bytes in the source. They are now written as `\uXXXX` escapes, so no hidden characters remain in the code. SkillSpector had flagged this (YR4); all three skills now scan as SAFE.

## 0.2.0 (2026-12-13)

- New skill: `arabic-proofreading`, proofread and edit Arabic (MSA or dialect) for spelling, hamza, grammar, punctuation and style, with a change table that explains each fix.
  - `references/common-errors.md`: hamza, ة/ه, ى/ي, alef after waw al-jama'a, tanween, numbers 3–10, agreement, moods, kana/inna, the five nouns, common usage errors and English calques.
  - `references/punctuation.md`: Arabic punctuation and spacing.
  - `scripts/arabic_lint.py`: mechanical checks (Latin punctuation, spacing, repeated words, tatweel, Persian letters, invisible characters, mixed digits, frequent misspellings, hamzat al-wasl on 5/6-letter masdars, missing alef after waw al-jama'a).
- New skill: `arabic-video-script`, Arabic scripts for Shorts/Reels/TikTok and long YouTube videos: brief, structure, hooks, timing, on-screen text, shot list, publishing kit and self-review.
  - `references/hooks.md`: 12 hook patterns with MSA and dialect examples.
  - `references/formats.md`: 11 short-form formats plus a long-form skeleton.
  - `scripts/script_timing.py`: per-line timing, word budget, on-screen text checks and a storyboard CSV (pace calibrated on real ar-SA TTS narration).

## 0.1.0 (2026-12-13)

- New skill: `arabic-script-tashkeel`, review an Arabic narration script and add the tashkeel a TTS voice needs (passive verbs, homographs, shadda, case endings, pausal sukun).
- `scripts/check_letters.py`: verifies that tashkeel did not change any letters; warns about tatweel, Persian ya/kaf and invisible characters.
- `scripts/draft_tashkeel.py`: optional machine draft with the offline tool mishkal (suggestions only).
- Repo tooling: `tools/skilltool.py` (new / validate / build / sync), GitHub Actions for validation and releases, Claude Code plugin marketplace manifest.
