#!/usr/bin/env python3
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise ValueError("missing frontmatter")
    parts = text.split("---\n", 2)
    if len(parts) != 3:
        raise ValueError("unterminated frontmatter")
    fields: dict[str, str] = {}
    for line in parts[1].splitlines():
        if not line.strip():
            continue
        match = re.match(r"^([a-z_]+):\s*(.+)$", line)
        if not match:
            raise ValueError(f"invalid frontmatter line: {line!r}")
        key, value = match.groups()
        fields[key] = value.strip().strip("\"'")
    return fields, parts[2].strip()


def main() -> int:
    skill_files = sorted((ROOT / "skills").glob("*/SKILL.md"))
    if not skill_files:
        print("no skills found")
        return 1

    errors: list[str] = []
    for path in skill_files:
        directory = path.parent.name
        try:
            fields, body = parse_frontmatter(path.read_text())
        except ValueError as exc:
            errors.append(f"{path}: {exc}")
            continue
        if set(fields) != {"name", "description"}:
            errors.append(f"{path}: frontmatter must contain only name and description")
        if fields.get("name") != directory:
            errors.append(f"{path}: name does not match directory {directory!r}")
        if not fields.get("description"):
            errors.append(f"{path}: empty description")
        if not body:
            errors.append(f"{path}: empty body")

    for error in errors:
        print(error)
    if errors:
        return 1
    print(f"validated {len(skill_files)} skill(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
