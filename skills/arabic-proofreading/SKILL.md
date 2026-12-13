---
name: arabic-proofreading
description: Proofread and edit Arabic text (MSA or dialect) for spelling, hamza, grammar, punctuation and style, returning corrected text plus a change table that explains each fix. Use for articles, posts, captions, scripts, CVs, academic or work documents written in Arabic.
---

# Arabic proofreading and editing

Goal: text that is correct, clear and still sounds like its author. Every change must be justified by a rule or a clear readability gain, and listed so the author can accept or reject it.

## 0. Set the scope before editing

Decide (from the request, or ask once if it really matters):

| Question | Default |
|---|---|
| Register: Modern Standard Arabic (فصحى) or a dialect? | Keep whatever the text uses. Never "correct" dialect into MSA unless asked. In dialect text, fix only spelling consistency, punctuation and typos. |
| Depth: light proofread, full edit, or rewrite? | **Proofread**: errors only. **Edit** (only if asked): also style and clarity. **Rewrite**: only on explicit request. |
| Audience and purpose | Infer from the text (academic, marketing, social post, narration). |
| Tashkeel | Do not add diacritics, except where a word is ambiguous and the meaning depends on it. For voiceover scripts, hand off to `arabic-script-tashkeel`. |

Religious text (Qur'an, hadith, adhkar quoted verbatim) is out of scope: never alter it. Flag suspected misquotations instead and point to the source.

## 1. Mechanical pass (run the linter first)

```bash
python3 scripts/arabic_lint.py input.txt            # Markdown report
python3 scripts/arabic_lint.py input.txt --json     # machine-readable
python3 scripts/arabic_lint.py --text "النص هنا"
```

It flags, with line and column: Latin punctuation inside Arabic (`,` `;` `?`), spaces before punctuation and missing spaces after it, repeated words, tatweel, Persian ya/kaf, invisible control characters, mixed Arabic/Hindi digits, hamzat al-wasl written as qat' on common derived forms (إستخدام ← استخدام), and a dictionary of frequent misspellings (إنشاء الله، لاكن، شيئ…).

The linter is a helper, not the editor: it has false positives (names, quotations, deliberate style). Confirm each hit by reading the sentence.

## 2. Linguistic passes (in this order)

Work through these in order, because later passes depend on earlier ones. Full rules and examples are in [references/common-errors.md](references/common-errors.md).

1. **Spelling (الإملاء):** hamza (initial wasl/qat', medial, final), ة/ه, ى/ي, alef after waw al-jama'a, tanween al-fath and the alef, لكن/ذلك/هذا, words joined or split wrongly (إن شاء الله، لِمَ، كي لا).
2. **Grammar (النحو):** subject–verb agreement, adjective agreement, numbers 3–10 (gender polarity) and the counted noun, كان وأخواتها / إنّ وأخواتها, the five nouns, dual and sound plurals (ـون/ـين، ـان/ـين), لم/لن/لا with the right verb mood, relative pronouns (الذي/التي/الذين/اللواتي), the vocative.
3. **Word choice and common errors (الأخطاء الشائعة):** calques from English, misused prepositions (يتكون من، يعتمد على، يحتاج إلى), «تم + مصدر» overuse, «قام بـ» padding, «كلما… كلما», «بينما» as "while" contrast, «سوف لن».
4. **Punctuation (الترقيم):** Arabic comma، semicolon؛ question mark؟, sentence length, quotes «», spacing. See [references/punctuation.md](references/punctuation.md).
5. **Style and clarity (only in edit mode):** split long sentences, remove redundancy (حيث، الذي هو، بشكل كبير), prefer active voice, keep terms consistent, keep the author's tone.
6. **Consistency:** the same spelling of names and terms throughout, one digit system, one quote style, consistent heading style.

## 3. Rules for making changes

- **Minimal edit.** Change the smallest span that fixes the problem. Do not swap words for synonyms you happen to prefer.
- **Meaning first.** If a fix could change meaning, do not apply it: ask, or mark it as a query.
- **Accepted variants are not errors.** Both forms are acceptable for: مسؤول/مسئول, شؤون/شئون, يقرؤون/يقرأون, the position of tanween al-fath (دائمًا/دائماً), Arabic vs Hindi digits (but be consistent). Note them only if the text mixes both.
- **Names, brands, code, URLs and quotes** stay as written.
- **Confidence.** Label each change: `خطأ` (rule-based error), `تحسين` (style improvement), `استفسار` (needs the author's decision).

## 4. Output format

1. **Corrected text** in full, ready to copy. In edit mode, mention that style changes are included.
2. **Change table**:

| # | الأصل | التصحيح | النوع | القاعدة / السبب |
|---|---|---|---|---|
| 1 | إستخدام | استخدام | إملاء | همزة وصل في مصدر الفعل السداسي |
| 2 | ثلاث طلاب | ثلاثة طلاب | نحو | العدد 3–10 يخالف المعدود في التذكير والتأنيث |

3. **Queries** (if any): sentences where the intended meaning is unclear.
4. **Summary line**: counts by type, e.g. «٧ إملاء، ٣ نحو، ٤ ترقيم، ٢ أسلوب».

For long documents (more than ~1500 words), show the change table grouped by section and offer the corrected file as a document.

## 5. Final checks before delivering

- [ ] Re-read the corrected text once from start to finish: no new errors introduced, nothing dropped.
- [ ] Every row in the change table matches an actual change, and every change has a row.
- [ ] Dialect stayed dialect; quotes, names and religious text untouched.
- [ ] Run `scripts/arabic_lint.py` on the corrected text: remaining hits are either fixed or explained.
