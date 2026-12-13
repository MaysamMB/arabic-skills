#!/usr/bin/env python3
"""Maintenance tool for the arabic-skills repo.

  python3 tools/skilltool.py new <skill-name> "<description>"   # scaffold a new skill
  python3 tools/skilltool.py validate                            # check every skill
  python3 tools/skilltool.py build                               # write dist/<name>.skill for claude.ai upload
  python3 tools/skilltool.py sync                                # update plugin.json / marketplace.json versions + skill list in README

Limits checked against claude.ai uploads: <= 200 files and <= 30 MB per skill.
"""
import json
import os
import re
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
DIST = os.path.join(ROOT, "dist")
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_FILES, MAX_BYTES = 200, 30 * 1024 * 1024
IGNORE = {"__pycache__", ".DS_Store"}


def frontmatter(path):
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, text
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta, text[m.end():]


def skill_files(d):
    for base, dirs, files in os.walk(d):
        dirs[:] = [x for x in dirs if x not in IGNORE]
        for f in files:
            if f not in IGNORE and not f.endswith(".pyc"):
                yield os.path.join(base, f)


def skill_dirs():
    return sorted(d for d in os.listdir(SKILLS) if os.path.isdir(os.path.join(SKILLS, d)))


def validate():
    errors = []
    names = skill_dirs()
    if not names:
        errors.append("no skills found in skills/")
    for name in names:
        d = os.path.join(SKILLS, name)
        md = os.path.join(d, "SKILL.md")
        if not os.path.exists(md):
            errors.append(f"{name}: missing SKILL.md"); continue
        meta, body = frontmatter(md)
        if meta is None:
            errors.append(f"{name}: SKILL.md has no --- frontmatter ---"); continue
        if meta.get("name") != name:
            errors.append(f"{name}: frontmatter name '{meta.get('name')}' must equal folder name")
        if not NAME_RE.match(name) or len(name) > 64:
            errors.append(f"{name}: name must be kebab-case, <= 64 chars")
        if "claude" in name or "anthropic" in name:
            errors.append(f"{name}: name must not contain 'claude' or 'anthropic'")
        desc = meta.get("description", "")
        if not desc:
            errors.append(f"{name}: missing description")
        elif len(desc) > 1024 or "<" in desc or ">" in desc:
            errors.append(f"{name}: description must be <= 1024 chars with no angle brackets")
        if len(body.strip()) < 50:
            errors.append(f"{name}: SKILL.md body is almost empty")
        files = list(skill_files(d))
        size = sum(os.path.getsize(f) for f in files)
        if len(files) > MAX_FILES:
            errors.append(f"{name}: {len(files)} files (max {MAX_FILES})")
        if size > MAX_BYTES:
            errors.append(f"{name}: {size / 1e6:.1f} MB (max 30 MB)")
        # every scripts/... path mentioned in SKILL.md must exist
        for ref in set(re.findall(r"scripts/[\w./-]+\.(?:py|sh|mjs|js)", body)):
            if not os.path.exists(os.path.join(d, ref)):
                errors.append(f"{name}: SKILL.md mentions {ref} but the file is missing")
        print(f"  {name}: {len(files)} files, {size / 1024:.0f} KB")
    for e in errors:
        print("ERROR", e)
    print("OK" if not errors else f"{len(errors)} error(s)")
    return 0 if not errors else 1


def build():
    if validate():
        return 1
    os.makedirs(DIST, exist_ok=True)
    for name in skill_dirs():
        d = os.path.join(SKILLS, name)
        out = os.path.join(DIST, f"{name}.skill")
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(skill_files(d)):
                z.write(f, os.path.join(name, os.path.relpath(f, d)))
            lic = os.path.join(ROOT, "LICENSE")
            if os.path.exists(lic) and not os.path.exists(os.path.join(d, "LICENSE.txt")):
                z.write(lic, os.path.join(name, "LICENSE.txt"))
        print(f"built dist/{name}.skill")
    return 0


TEMPLATE = """---
name: {name}
description: {description}
---

# {title}

Describe the goal in one or two sentences.

## When to use

- ...

## Steps

1. ...

## Checks before delivering

- ...
"""


def new(name, description):
    if not NAME_RE.match(name):
        print("name must be kebab-case, e.g. arabic-proofreading"); return 1
    d = os.path.join(SKILLS, name)
    if os.path.exists(d):
        print(f"skills/{name} already exists"); return 1
    os.makedirs(os.path.join(d, "scripts"))
    title = name.replace("-", " ").capitalize()
    open(os.path.join(d, "SKILL.md"), "w", encoding="utf-8").write(TEMPLATE.format(name=name, description=description, title=title))
    open(os.path.join(d, "scripts", ".gitkeep"), "w").close()
    print(f"created skills/{name}/SKILL.md; edit it, then run: python3 tools/skilltool.py sync && python3 tools/skilltool.py validate")
    return 0


def sync():
    names = skill_dirs()
    rows = []
    for n in names:
        meta, _ = frontmatter(os.path.join(SKILLS, n, "SKILL.md"))
        rows.append(f"| [`{n}`](skills/{n}/SKILL.md) | {meta.get('description', '')} |")
    table = "| Skill | What it does |\n|---|---|\n" + "\n".join(rows)
    readme = os.path.join(ROOT, "README.md")
    s = open(readme, encoding="utf-8").read()
    s = re.sub(r"(<!-- skills:start -->\n).*?(\n<!-- skills:end -->)", lambda m: m.group(1) + table + m.group(2), s, flags=re.S)
    open(readme, "w", encoding="utf-8").write(s)
    print(f"README skill table updated ({len(names)} skills)")
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "validate"
    if cmd == "validate":
        sys.exit(validate())
    if cmd == "build":
        sys.exit(build())
    if cmd == "sync":
        sys.exit(sync())
    if cmd == "new" and len(sys.argv) == 4:
        sys.exit(new(sys.argv[2], sys.argv[3]))
    print(__doc__); sys.exit(2)
