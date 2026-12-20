# Skill anatomy

Each skill is `skills/<name>/SKILL.md`, where `<name>` matches the frontmatter `name`.

```markdown
---
name: example
description: One line saying when to use this skill.
---

# Example

One line saying what it does and which files to read first.

1. Ordered steps for the workflow.
2. Point at the source of truth instead of copying it.

- Short constraint bullets.
```

Rules:

- Frontmatter fields: `name` and `description` only.
- Use numbered steps for ordered work; bullets for constraints.
- Tell the agent what to do; omit background and history.
- Explain a rule only when it is confusing without an explanation.
- Keep one rule in one place; link to its source.
- Prefer enforcing a rule with a check or template over more prose.
- Add or extend a skill only after the same failure has happened twice.
- Edit a skill in its own change, not in the middle of unrelated work.
