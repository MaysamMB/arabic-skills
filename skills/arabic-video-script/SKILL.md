---
name: arabic-video-script
description: Write Arabic video scripts (YouTube Shorts, Reels, TikTok, or long YouTube videos) in MSA or a dialect, with a strong hook, timed voiceover, on-screen text, shot list and publishing kit (titles, description, hashtags, thumbnail text). Use when someone asks for an Arabic video idea, script, storyboard or voiceover text.
---

# Arabic video scripts

Goal: a script a creator can record or send to TTS today, timed to the target length, that keeps viewers watching and says nothing false.

## 1. Brief (collect, or infer and state)

| Field | Default if not given |
|---|---|
| Topic and the one takeaway the viewer should leave with | Ask if the topic is vague; otherwise write the takeaway yourself and show it |
| Platform and format | Shorts/Reels/TikTok, vertical 9:16 |
| Length | 30–45 s for short form; 6–10 min for long form |
| Language register | MSA (فصحى مبسّطة). Dialect only when asked: Levantine, Egyptian, Gulf, Maghrebi; keep one dialect per video |
| Voice | TTS or the creator's own voice (affects pace, see §3) |
| Audience | General Arab audience on social media |
| Tone | Friendly, direct, no lecturing |
| Call to action | Follow / comment with a question / watch part 2 |

Never invent statistics, studies, quotes or names. If a fact matters, either use a source the user gave, look it up, or phrase it as general advice. List sources at the end when facts are used.

## 2. Pick a structure

Choose one format from [references/formats.md](references/formats.md) (myth vs fact, 3 tips, mini story, mistake → fix, before/after, comparison, explainer, POV, list, challenge). Default skeleton for short form:

| Beat | Share of time | Job |
|---|---|---|
| Hook | 0–3 s | Stop the scroll: tension, surprise, or a promise. No greetings, no "في هذا الفيديو". |
| Setup | ~15% | Why it matters to *this* viewer. |
| Value beats | ~60% | 2–4 beats, one idea each, each ending with a small open loop to the next. |
| Payoff | ~15% | The takeaway in one memorable line. |
| CTA | last 2–3 s | One action only. |

Write the hook after the body, when you know the payoff: use a pattern from [references/hooks.md](references/hooks.md), write three options, keep the strongest.

## 3. Time the words

Arabic pace (measured on real narration, pauses included):

| Voice | Words per second | 30 s | 45 s | 60 s |
|---|---|---|---|---|
| TTS (e.g. Edge TTS ar-SA voices) | 1.3–1.5 | 40–45 words | 60–65 | 80–90 |
| Calm human narration | 1.6–1.9 | 50–55 | 75–85 | 100–110 |
| Fast creator style | 2.0–2.4 | 60–70 | 90–105 | 120–140 |

Check the budget and per-line timing with the helper (it also builds the storyboard skeleton):

```bash
python3 scripts/script_timing.py script.txt --target 30 --voice tts
python3 scripts/script_timing.py script.txt --target 45 --voice human --csv storyboard.csv
```

`script.txt` has one voiceover line per row. Optional on-screen text after ` || `: `التسويف لا يدمّرك دفعةً واحدة || التسويف`.

If the script runs long, cut words; never ask the voice to speed up.

## 4. Write for the ear

- Short sentences: about 6–12 words. One idea per sentence.
- Concrete over abstract: «تؤجّل تمرينًا» beats «تؤجّل الأمور».
- Second person, present tense: talk to one viewer.
- Rhythm: vary sentence length; put the strongest word at the end of the sentence.
- Repetition is a tool once (a refrain), not filler.
- Avoid words that are hard to hear or easy to mishear in TTS; avoid long idafa chains (أكثر من 3 كلمات).
- MSA but natural: prefer «لكن، الآن، فقط» over rare or classical vocabulary.
- In dialect, spell consistently (e.g. Levantine «هلأ، كتير، بدّك») and do not mix with heavy MSA.

## 5. On-screen text and visuals

- On-screen text: **1–4 words**, only words that are also spoken (or a number), never a second sentence that competes with the voice.
- Each beat gets a visual action, not just a static picture: something appears, changes, or is crossed out on the spoken word.
- A visual change at least every 2–3 s in short form.
- Captions follow the voice in short semantic phrases (2–5 words).

## 6. Deliverables (in this order)

1. **Hook options** (3) and the chosen one.
2. **Script table**:

| # | الوقت | التعليق الصوتي | نص على الشاشة | المشهد / الحركة | مؤثر صوتي |
|---|---|---|---|---|---|
| 1 | 0.0–2.5 | التسويف لا يدمّرك دفعةً واحدة. | التسويف | شقّ صغير تحت قدمَي الشخصية يكبر | كسر خفيف |

3. **Clean voiceover text** (one paragraph, ready for TTS or recording). If it goes to TTS, run the `arabic-script-tashkeel` skill on it first.
4. **Publishing kit**: 3 titles (≤ 60 characters, the main keyword early), a 2–3 line description, 3–5 hashtags (Arabic with «_», plus 1–2 English if the topic is technical), thumbnail text (2–4 words), pinned-comment question.
5. **Sources** (only if facts were used).

## 7. Self-review before delivering

Score 1–5 on each; rewrite anything below 4:

- **Hook**: would I stop scrolling in the first 2 seconds?
- **One takeaway**: can the viewer say it in one sentence?
- **Timing**: words within budget for the target length (helper shows ✅).
- **Ear test**: read it aloud: no tongue-twisters, no ambiguous words.
- **Truth**: no invented numbers, quotes or studies; claims are hedged where needed.
- **Payoff**: the ending pays off the hook's promise.
- **Language**: passes `arabic-proofreading` (MSA) or is consistent dialect.

Sensitive topics (health, money, religion, politics): give general, careful information, avoid promises ("ستصبح غنيًا"), and suggest a specialist where appropriate. For religious content quoted from Qur'an or hadith, use the exact source text and cite it.
