# skills

Personal Agent Skills, stored once and shared across coding agents.

## Layout

- `skills/<name>/SKILL.md` — one skill per directory
- `docs/skill-anatomy.md` — how skills in this repo are written
- `scripts/validate.py` — validates skill frontmatter and names
- `AGENTS.md` — routing and repo invariants

## Catalog

| Skill | Purpose |
|---|---|
| `herdr` | Control Herdr panes, workspaces, and agents from inside a Herdr pane |

## Compatibility

The canonical location on a machine is `~/.agents/skills/<name>/`, which is read by OpenCode, Codex, Cursor, Copilot, Gemini CLI, and other Agent Skills clients. Claude Code uses `~/.claude/skills/<name>/` symlinks; Hermes can read the shared directory through `skills.external_dirs`.

## Vendored

- `vendor/oc-pstack/` — MIT OpenCode port of pstack, vendored from `nexxeln/oc-pstack@d7d33b7` to test its workflow before building `ceapot-mode`. See `vendor/oc-pstack/PROVENANCE.md`.
