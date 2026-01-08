# AGENTS.md

This repository currently contains lightweight Git learning notes (Markdown) and a couple of small text files. There is no application code, build system, or automated test suite.

## Repository purpose

- Keep short Git “daily development operations” notes in `Git日常开发操作.md`.
- Keep a minimal placeholder `README.md`.

## What to change (and where)

- **Project overview**: update `README.md`.
- **Git command notes**: update `Git日常开发操作.md` (keep examples minimal and accurate).
- **Misc text**: `name.txt` is not referenced by any code; avoid expanding it unless requested.

## Editing conventions

- **Language**: Existing notes are in Chinese; keep the same language unless the user asks otherwise.
- **Markdown style**:
  - Prefer short headings and code fences for commands.
  - Keep command examples copy/paste friendly (no full-width punctuation).
  - Avoid trailing spaces and overly long lines where possible.
- **Safety**: Don’t add instructions that rewrite history or delete data (e.g., `git reset --hard`, `git push --force`) unless the user explicitly asks for them and the risk is explained in the doc.

## Validation / quality checks

There are no automated checks configured. For doc-only changes:

- Ensure Markdown renders (headings, code fences, no broken fences).
- Ensure Git commands are syntactically correct and include minimal context.

## Git / workflow guardrails for agents

- Prefer small, focused edits.
- Don’t introduce new dependencies or tooling (no package managers, no CI configs) unless requested.
- Don’t push or change repository configuration.

