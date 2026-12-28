"""Validate the repository's deliberately simple SKILL.md format and catalog."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")

def validate():
    errors = []
    paths = sorted((ROOT / "skills").rglob("SKILL.md"))
    names = {}
    for path in paths:
        rel = path.relative_to(ROOT)
        if len(rel.parts) != 4 or rel.parts[1] not in {"roles", "capabilities"}:
            errors.append(f"{rel}: expected skills/<roles|capabilities>/<name>/SKILL.md")
        text = path.read_text(encoding="utf-8")
        front = re.fullmatch(r"---\n(.*?)\n---\n(.*)", text, re.S)
        if not front:
            errors.append(f"{rel}: missing frontmatter")
            continue
        # Repository convention: two single-line plain-string fields.
        fields = {}
        for line in front[1].splitlines():
            key, sep, value = line.partition(": ")
            if not sep or key in fields or key not in {"name", "description"}:
                errors.append(f"{rel}: invalid frontmatter entry {line!r}")
            else:
                fields[key] = value
        name = fields.get("name", "")
        description = fields.get("description", "")
        if not NAME.fullmatch(name) or len(name) > 64 or name != path.parent.name:
            errors.append(f"{rel}: invalid or mismatched skill name")
        if name in names:
            errors.append(f"{rel}: duplicate skill name {name}")
        names[name] = path
        if not description.strip() or len(description) > 1024 or ": " in description or " #" in description or description[0:1] in ["[", "{", ">", "|", "'", '"', "#"]:
            errors.append(f"{rel}: expected a nonempty plain description of at most 1024 characters")
        if not front[2].strip():
            errors.append(f"{rel}: missing skill instructions")
        # Each topical reference must be reachable directly from its entry point.
        refs = set(re.findall(r"\]\((references/[^)#]+\.md)(?:#[^)]*)?\)", front[2]))
        reference_root = path.parent / "references"
        actual = {p.relative_to(path.parent).as_posix() for p in reference_root.rglob("*.md")}
        for missing in sorted(refs - actual):
            errors.append(f"{rel}: missing reference {missing}")
        for orphan in sorted(actual - refs):
            errors.append(f"{rel}: unlinked reference {orphan}")
    if not paths:
        errors.append("No skills found")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    catalog = set(re.findall(r"\]\((skills/[^)]+/SKILL\.md)\)", readme))
    found = {p.relative_to(ROOT).as_posix() for p in paths}
    for missing in sorted(found - catalog):
        errors.append(f"README missing {missing}")
    for stale in sorted(catalog - found):
        errors.append(f"README references nonexistent skill {stale}")
    for path in paths:
        if path.relative_to(ROOT).parts[1] == "roles":
            for ref in re.findall(r"`([a-z0-9]+(?:-[a-z0-9]+)+)`", path.read_text()):
                if not (ROOT / "skills" / "capabilities" / ref / "SKILL.md").is_file():
                    errors.append(f"{path.relative_to(ROOT)}: missing capability {ref}")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Validated {len(paths)} skills and catalog")
    return 0

if __name__ == "__main__":
    sys.exit(validate())
