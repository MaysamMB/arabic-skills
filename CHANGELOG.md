# Changelog

## 0.1.0 (2026-12-13)

- New skill: `arabic-script-tashkeel`, review an Arabic narration script and add the tashkeel a TTS voice needs (passive verbs, homographs, shadda, case endings, pausal sukun).
- `scripts/check_letters.py`: verifies that tashkeel did not change any letters; warns about tatweel, Persian ya/kaf and invisible characters.
- `scripts/draft_tashkeel.py`: optional machine draft with the offline tool mishkal (suggestions only).
- Repo tooling: `tools/skilltool.py` (new / validate / build / sync), GitHub Actions for validation and releases, Claude Code plugin marketplace manifest.
