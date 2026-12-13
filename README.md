<div dir="rtl">

# مهارات عربية لـ Claude · Arabic Skills

مجموعة مهارات (Skills) مفتوحة المصدر تساعد Claude على التعامل مع النص العربي بدقة: التدقيق اللغوي، وكتابة سكريبتات الفيديو، وتشكيل الكلمات لتُنطق صحيحًا في التعليق الصوتي. المجموعة قابلة للتوسّع: كل مهارة في مجلد مستقل داخل `skills/`.


[![skills](https://github.com/MaysamMB/arabic-skills/actions/workflows/skills.yml/badge.svg)](https://github.com/MaysamMB/arabic-skills/actions/workflows/skills.yml)
[![Release](https://img.shields.io/github/v/release/MaysamMB/arabic-skills?label=release)](https://github.com/MaysamMB/arabic-skills/releases)
[![Scanned by SkillSpector](https://img.shields.io/badge/scanned%20by-NVIDIA%20SkillSpector-76B900)](https://github.com/NVIDIA/SkillSpector)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Claude Skills](https://img.shields.io/badge/Claude-Skills-D97757)](https://github.com/MaysamMB/arabic-skills/tree/main/skills)
![Arabic](https://img.shields.io/badge/lang-العربية-2E4057)

</div>

An open collection of Claude skills for Arabic text: proofreading, video scripts, and tashkeel (diacritics) for correct TTS pronunciation. Each skill lives in its own folder under `skills/`.

## المهارات · Skills

<!-- skills:start -->
| Skill | What it does |
|---|---|
| [`arabic-proofreading`](skills/arabic-proofreading/SKILL.md) | Proofread and edit Arabic text (MSA or dialect) for spelling, hamza, grammar, punctuation and style, returning corrected text plus a change table that explains each fix. Use for articles, posts, captions, scripts, CVs, academic or work documents written in Arabic. |
| [`arabic-script-tashkeel`](skills/arabic-script-tashkeel/SKILL.md) | Review an Arabic narration or video script and add the tashkeel needed for correct TTS pronunciation; use before generating Arabic voiceover (Edge TTS, ElevenLabs) or when a word is mispronounced. |
| [`arabic-video-script`](skills/arabic-video-script/SKILL.md) | Write Arabic video scripts (YouTube Shorts, Reels, TikTok, or long YouTube videos) in MSA or a dialect, with a strong hook, timed voiceover, on-screen text, shot list and publishing kit (titles, description, hashtags, thumbnail text). Use when someone asks for an Arabic video idea, script, storyboard or voiceover text. |
<!-- skills:end -->

## سير العمل المقترح · Suggested workflow

```
arabic-video-script  →  arabic-proofreading  →  arabic-script-tashkeel  →  TTS / recording
   (write + time)          (correct the text)       (mark ambiguous words)
```

## مثال · Example

<div dir="rtl">

سكريبت فيديو قصير عن التسويف، قُرئ بصوت `ar-SA-HamedNeural` من Edge TTS. الكلمات التي أخطأ الصوت في نطقها قبل التشكيل:

</div>

| قبل · Before | بعد · After | السبب · Why |
|---|---|---|
| بينما غيرك تقدّم | بينما غَيْرَكَ تقدّم | قُرئت «غيّرك» (فعل) بدل «غيرَك» (اسم) · homograph |
| من رصيد مستقبلك | من رصيد مُسْتَقْبَلِكْ | ضبط نهاية الكلمة ووقف بالسكون · case ending + pausal sukun |
| لكنه يسحب بهدوء | لكنه يُسْحَبُ بهدوء | المبني للمجهول يُقرأ معلومًا بدون ضمة · passive verb |

## التثبيت · Install

### Claude.ai (Free / Pro / Max)

<div dir="rtl">

1. نزّلي ملف المهارة `.skill` من صفحة [Releases](https://github.com/MaysamMB/arabic-skills/releases) (أو اضغطي المجلد بنفسك).
2. في claude.ai افتحي **Customize ← Skills** وارفعي الملف.
3. فعّلي المهارة. يتطلب ذلك تفعيل تنفيذ الكود (Code execution).

</div>

Download the `.skill` file from [Releases](https://github.com/MaysamMB/arabic-skills/releases), then upload it in **Customize → Skills** on claude.ai.

### Claude Code

```bash
# skills CLI
npx skills add MaysamMB/arabic-skills                              # all skills
npx skills add MaysamMB/arabic-skills --skill arabic-proofreading   # one skill

# or as a plugin marketplace (inside Claude Code)
/plugin marketplace add MaysamMB/arabic-skills
/plugin install arabic-skills@arabic-skills
```

## المساهمة والتطوير · Contributing

<div dir="rtl">

المستودع مصمَّم ليكبر: أضيفي مهارة جديدة بأمر واحد، وتحقّقي منها، ثم ابني ملفات `.skill`. التفاصيل في [CONTRIBUTING.md](CONTRIBUTING.md).

</div>

```bash
python3 tools/skilltool.py new arabic-proofreading "Proofread Arabic text for grammar and spelling ..."
python3 tools/skilltool.py sync       # refresh the skills table above
python3 tools/skilltool.py validate   # name, description, size and file-count checks
python3 tools/skilltool.py build      # dist/<name>.skill for claude.ai upload
```

Every push and pull request runs `validate` and an [NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector) security scan in GitHub Actions; any HIGH or CRITICAL finding fails the build. Pushing a tag like `v0.2.0` builds all skills and attaches the `.skill` files to a GitHub Release.

## الترخيص · License

MIT © 2026 Maysam Baradiya
