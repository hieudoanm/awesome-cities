# Awesome Cities skills

This directory contains skills for agents working in this repository. Each skill
is a self-contained directory with a `SKILL.md` playbook (YAML frontmatter with
`name` and `description`, then numbered sections), plus optional `references/`,
`scripts/` and `assets/` the playbook points at.

## Skills

- [pixel-arts](pixel-arts/SKILL.md) — create, edit, clean up and review pixel
  art sprites, icons, tiles and short animations. Covers canvas and palette
  discipline, the silhouette-first workflow, text-row `.sprite` sources rendered
  with Pillow (`scripts/render.py`), automated checks (`scripts/check.py`),
  palette references and animation guidance, with worked examples in
  `assets/examples/`.

## How this relates to the art pipeline

The corpus art in `packages/assets/arts` is generated procedurally — Python draw
functions render scenes and landmark sprites directly to PNG, and that pipeline
is the source of truth for shipped assets. The `pixel-arts` skill is the craft
reference for hand-authored or hand-fixed pixel work: use it when drawing or
reviewing individual sprites, then integrate the result through the generator
modules rather than checking in loose PNGs.

## Adding a skill

Keep the shape: `name`/`description` frontmatter, numbered sections, bolded
rules, scripts that run standalone. Reference material an agent reads on demand
belongs in `references/`; only the core workflow belongs in `SKILL.md`.
