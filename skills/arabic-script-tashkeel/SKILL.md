---
name: arabic-script-tashkeel
description: "Review an Arabic narration or video script and add the tashkeel needed for correct TTS pronunciation; use before generating Arabic voiceover (Edge TTS, ElevenLabs) or when a word is mispronounced."
---

# Arabic script review and tashkeel for TTS

Goal: a script that reads correctly aloud in Modern Standard Arabic, with diacritics only where the TTS voice would otherwise guess wrong. Full tashkeel on every letter is not the goal; it makes captions heavy and TTS engines sometimes stumble on it.

## 1. Review the text first (before any tashkeel)

- Grammar and agreement: verb/subject gender, number, case after prepositions (مِن/في/إلى + genitive), idafa.
- Clarity for listening: short sentences, one idea each, no word that only works on screen.
- Spelling traps: hamza placement (أ/إ/ء/ئ/ؤ), ة vs ه, ى vs ي, no tatweel, no Persian ی/ک, no invisible control characters.
- Keep the user's wording; propose changes, do not silently rewrite.

## 2. Mark the words a TTS voice is likely to misread

Add tashkeel to these, and only these, by default:

| Case | Example | Why |
|---|---|---|
| Passive verbs | يُسْحَب، يُؤْخَذ | Engines default to the active form (يَسْحَب). |
| Homographs | غَيْرَكَ vs غَيَّرَكَ، عِلْم/عَلَم، تَقَدَّمَ/تَقَدُّم | The bare letters allow several words. |
| Shadda that changes meaning | دَرَّسَ vs دَرَسَ | Missing shadda changes the verb form. |
| Case/pronoun endings that the listener hears | مُسْتَقْبَلِكْ، حَيَاتِكَ | Wrong vowel on the possessive changes gender or grammar. |
| End of sentence or pause | ...الْيَوْمْ | Use sukun (pausal form) so the voice does not add a vowel. |
| Names and loanwords | Proper nouns, brand names | No dictionary entry; spell the sound you want. |

User preference overrides the rule: if the user asks for a specific pronunciation, write exactly that, even if a different form is also correct. If the requested marks are not pronounceable (for example tanween before a suffix pronoun), say so in one line and offer the closest correct options.

## 3. Optional machine draft, always verified

The offline rule-based tool `mishkal` can give a first draft:

```bash
pip install mishkal
python3 scripts/draft_tashkeel.py script.txt
```

It makes real mistakes (observed: يَسْحَبُ instead of يُسْحَبُ, غَيْرِكَ instead of غَيْرَكَ, تَقَدُّمَ instead of تَقَدَّمَ). Treat its output as suggestions only. Check every word yourself and keep only the marks from step 2.

## 4. Safety check: letters must not change

After adding tashkeel, strip diacritics (U+064B to U+0652, U+0670) from the new text and compare with the original bare text. They must be identical except for changes the user approved. Report any difference.

```bash
python3 scripts/check_letters.py original.txt diacritized.txt
# or: python3 scripts/check_letters.py --text "النص" "النَّصُّ"
```

It also warns about tatweel, Persian ya/kaf and invisible control characters.

## 5. Deliver

- Show the script with the marked words, plus a short list: word, chosen reading, reason.
- Keep two copies if captions are burned in: the voiced copy (with tashkeel) and a caption copy. By default captions keep the same tashkeel on the marked words, since it also helps viewers; drop it only if the user prefers clean captions.
- For religious text (Qur'an, hadith), do not add or change any marks yourself; use the source text exactly.
- After TTS, if timing data is available, list where each marked word is spoken (seconds) so the user can listen and confirm.