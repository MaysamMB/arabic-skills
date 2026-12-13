# Contributing · المساهمة

Thanks for helping Arabic work better in Claude. شكرًا لمساهمتك!

## Add a new skill

1. Scaffold it:
   ```bash
   python3 tools/skilltool.py new <skill-name> "<one-sentence description: what it does and when to use it>"
   ```
   Names are kebab-case (`arabic-proofreading`), at most 64 characters, and must not contain `claude` or `anthropic`.
2. Write `skills/<skill-name>/SKILL.md`. Put helper code in `skills/<skill-name>/scripts/` and mention it in SKILL.md as `scripts/<file>`.
3. Refresh the README table and check everything:
   ```bash
   python3 tools/skilltool.py sync
   python3 tools/skilltool.py validate
   ```
4. Add a line to `CHANGELOG.md` and open a pull request.

## What makes a good skill here

- **A clear trigger.** The `description` decides when Claude loads the skill: say what it does and when to use it, in one sentence (no angle brackets, max 1024 characters).
- **Tested on real Arabic.** Include at least one real before/after example in SKILL.md or the README.
- **Honest about tools.** If a script or library is used, say where it is wrong or limited.
- **Safe with religious text.** Never let a skill re-vocalise or rewrite Qur'an or hadith text; use the source exactly.
- **Small.** claude.ai accepts at most 200 files and 30 MB per skill; `validate` checks both.

## Update an existing skill

Edit its folder, run `validate`, and add a CHANGELOG line. Bump the version in `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` for a release.

## Releases

Tag the commit (`git tag v0.2.0 && git push --tags`). GitHub Actions builds every skill into `dist/*.skill` and attaches them to the release, so claude.ai users can download and upload them.
