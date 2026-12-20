# AGENTS.md

Skills live in `skills/<name>/SKILL.md`. Read `docs/skill-anatomy.md` before adding or editing a skill.

## Invariants

- One skill per directory; `name` in frontmatter matches the directory name.
- Frontmatter has only `name` and a one-line `description` that says when to use the skill.
- No history, background, or copied rules in a skill; point to the source of truth.
- Keep skills short. Delete text that does not change a decision.
- Update `README.md` when adding, renaming, or removing a skill.

## Routing

- Herdr panes, workspaces, tabs, agents, worktrees, and CLI control: `skills/herdr/SKILL.md` (only when the user mentions Herdr or asks to use Herdr).
