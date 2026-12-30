"""List the skills installed for Claude Code, including those only the owner can start.

Read only: it opens skill files and settings, prints text, and changes nothing.

  python list_skills.py                     every skill, one line each, then possible backbones
  python list_skills.py --owner             only the skills that the owner must start
  python list_skills.py --detail NAME ...   full description, links to other skills, files named
  --project DIR                             the job's folder (default: the current folder)
  --dir DIR                                 one more skills folder; repeat for several

Skill links and file names are found by pattern, so read a skill before you rely on them.
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path


def read(path):
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def read_json(path):
    try:
        return json.loads(read(path) or "{}")
    except ValueError:
        print(f"warning: could not read {path}", file=sys.stderr)
        return {}


def split_frontmatter(text):
    match = re.match(r"\ufeff?---\s*\n(.*?)\n---\s*(?:\n|$)", text, re.S)
    return (match.group(1), text[match.end():]) if match else ("", text)


def field(frontmatter, key):
    """One top level value. Joins folded, literal and indented lines."""
    match = re.search(rf"^{re.escape(key)}:[ \t]*(.*(?:\n[ \t]+.*|\n(?=\n))*)", frontmatter, re.M)
    if not match:
        return ""
    value = re.sub(r"^[>|][+-]?\s*", "", match.group(1).strip())
    value = re.sub(r"\s+", " ", value).strip()
    if len(value) > 1 and value[0] == value[-1] and value[0] in "\"'":
        value = value[1:-1].replace('\\"', '"')
    return value


def skill_files(root):
    """Every SKILL.md under root. Follows linked folders, and stops at each skill's own folder."""
    seen = set()
    for folder, subfolders, files in os.walk(root, followlinks=True):
        real = os.path.realpath(folder)
        if real in seen:
            subfolders.clear()
            continue
        seen.add(real)
        if "SKILL.md" in files:
            subfolders.clear()
            yield Path(folder) / "SKILL.md"
        else:
            subfolders[:] = sorted(d for d in subfolders if d not in ("node_modules", ".git"))


def sources(home, project, extra):
    config = home / ".claude"
    yield "personal", "", config / "skills"
    if project != home:
        yield "project", "", project / ".claude" / "skills"
    enabled = {}
    for settings in (config / "settings.json",
                     project / ".claude" / "settings.json",
                     project / ".claude" / "settings.local.json"):
        enabled.update(read_json(settings).get("enabledPlugins") or {})
    installed = read_json(config / "plugins" / "installed_plugins.json").get("plugins") or {}
    for key, entries in installed.items():
        if not enabled.get(key):
            continue
        plugin = key.split("@")[0]
        for path in sorted({e.get("installPath") for e in entries if e.get("installPath")}):
            yield "plugin", f"{plugin}:", Path(path) / "skills"
    for folder in extra:
        yield "extra", "", folder


def load(home, project, extra):
    skills = {}
    for source, prefix, root in sources(home, project, extra):
        if not root.is_dir():
            continue
        for path in skill_files(root):
            frontmatter, body = split_frontmatter(read(path))
            blocked = field(frontmatter, "disable-model-invocation").lower() == "true"
            name = prefix + (field(frontmatter, "name") or path.parent.name)
            # The same skill can be installed in several folders. Keep the first copy.
            skills.setdefault((name, field(frontmatter, "description")), {
                "name": name,
                "start": "owner" if blocked else "agent",
                "source": source,
                "path": path,
                "about": field(frontmatter, "description"),
                "body": body,
            })
    return list(skills.values())


def link(skills):
    """Fill 'links' with the other installed skills that each skill names."""
    names = {s["name"] for s in skills}
    pattern = re.compile(
        r"`/?([a-z0-9][\w:-]*)`"                      # `name` or `/name`
        r"|(?<![\w./`-])/([a-z0-9][\w:-]*)(?![\w/.-])")  # /name
    for skill in skills:
        prefix = skill["name"].split(":")[0] + ":" if ":" in skill["name"] else ""
        links = []
        words = [a or b for a, b in pattern.findall(skill["body"])]
        for line in skill["body"].splitlines():
            if "skill tool" in line.lower():
                words += re.findall(r'"([\w:-]+)"', line)
        for word in words:
            target = prefix + word if prefix + word in names else word
            if target in names and target != skill["name"] and target not in links:
                links.append(target)
        skill["links"] = links


def files_named(body):
    tokens = re.findall(r"`([^`\s]+)`", body)
    wanted = [t for t in tokens if re.search(r"\.(md|html|json|ya?ml|csv|txt)$", t) or re.match(r"[\w.<>-]+/.*/$", t)]
    return list(dict.fromkeys(wanted))


def clip(text, size):
    return text if len(text) <= size else text[:size - 3].rstrip() + "..."


def show_list(skills, owner_only):
    shown = [s for s in skills if s["start"] == "owner"] if owner_only else skills
    for skill in sorted(shown, key=lambda s: (s["start"] != "owner", s["name"])):
        print(f"{skill['start']} | {skill['name']} | {skill['source']} | {clip(skill['about'], 110)}")
    owners = sum(s["start"] == "owner" for s in skills)
    print(f"\n{len(skills)} skills: {owners} only the owner can start, {len(skills) - owners} the agent can start.")

    hubs = sorted((s for s in skills if len(s["links"]) >= 3), key=lambda s: -len(s["links"]))
    print("\nPossible backbones and routers (they name three or more other skills):")
    for skill in hubs[:12]:
        print(f"  {skill['name']} ({len(skill['links'])}, {skill['start']}): {clip(', '.join(skill['links']), 140)}")

    print("\nLook alikes (compare them before you pick one):")
    names, abouts = {}, {}
    for skill in skills:
        names.setdefault(skill["name"].split(":")[-1], []).append(skill["name"])
        abouts.setdefault(skill["about"] or skill["name"], []).append(skill["name"])
    for kind, groups in (("same name", names), ("same description", abouts)):
        for group in groups.values():
            if len(group) > 1:
                print(f"  {kind}: {', '.join(group)}")


def show_detail(skills, wanted):
    missing = False
    for name in wanted:
        matches = [s for s in skills if s["name"] == name or s["name"].split(":")[-1] == name]
        if not matches:
            print(f"{name}: not installed\n")
            missing = True
        for skill in matches:
            used_by = [s["name"] for s in skills if skill["name"] in s["links"]]
            print(f"## {skill['name']}\n"
                  f"started by: {skill['start']}\n"
                  f"file: {skill['path']}\n"
                  f"about: {skill['about'] or 'none'}\n"
                  f"names these skills: {', '.join(skill['links']) or 'none'}\n"
                  f"named by: {', '.join(used_by) or 'none'}\n"
                  f"names these files: {', '.join(files_named(skill['body'])[:15]) or 'none'}\n")
    return 1 if missing else 0


def main():
    parser = argparse.ArgumentParser(description="List the skills installed for Claude Code.")
    parser.add_argument("--owner", action="store_true", help="only skills the owner must start")
    parser.add_argument("--detail", nargs="+", metavar="NAME", help="show these skills in full")
    parser.add_argument("--project", type=Path, default=Path.cwd(), help="the job's folder")
    parser.add_argument("--dir", type=Path, action="append", default=[], help="one more skills folder")
    args = parser.parse_args()

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    skills = load(Path.home(), args.project.resolve(), args.dir)
    if not skills:
        print("No skills found. Every need uses its fallback.")
        return 0
    link(skills)
    if args.detail:
        return show_detail(skills, args.detail)
    show_list(skills, args.owner)
    return 0


if __name__ == "__main__":
    sys.exit(main())
