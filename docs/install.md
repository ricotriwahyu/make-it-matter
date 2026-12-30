# Project installation

[Bahasa Indonesia](install.id.md) · [Home](../README.md)

Download and unpack the repository. Start in its top-level directory. Run `python tools/check.py` before installing. Pick **one** edition, English (`skills/make-it-matter/`) or Indonesian (`locales/id/make-it-matter/`). Both use the same ID. Copy the directory, including its references and notices. The final path ends in `make-it-matter/SKILL.md`, with no extra parent folder.

| Agent | Project destination | Verification scope |
|---|---|---|
| [OpenCode](https://opencode.ai/docs/skills) | `.opencode/skills/make-it-matter/` | Documented project path; local copy and optional [command templates](https://opencode.ai/docs/commands) checked |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/make-it-matter/` | Documented project path; local copy checked |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/make-it-matter/` | Documented project path; local copy checked |

Checks cover file layout, content and overwrite protection in temporary projects. They do not establish live discovery or automatic triggering in every agent version. If using another agent, supply the guide and needed references directly.

## Optional copy helper

Use Python 3.10+ with the standard library. Replace `../shop` with an existing project. Choose one of the commands:

```sh
python tools/install.py opencode --project "../shop" --commands
python tools/install.py claude --project "../shop"
python tools/install.py codex --project "../shop" --lang id
```

Append `--dry-run` to preview destinations. The helper copies files; it does not run an agent, install dependencies or change permissions. For OpenCode only, `--commands` adds `/make-it-matter` and `/mim` via two plain Markdown files in `.opencode/commands/`. For manual setup, copy [the templates](../integrations/opencode/commands/) there. They contain no shell blocks.

**Smoke test:** Ask the agent to load `make-it-matter`, name the reference it chose and review a small paragraph without editing files. In OpenCode you can mention `@make-it-matter`. If unavailable, check the active project, exact folder ID, permission settings and duplicate definitions. OpenCode can also discover compatibility paths; avoid installing duplicate editions in the same project.

**Update or remove:** Back up local edits. Move only the selected `make-it-matter/` directory out of the agent's skills directory. If installed, also move `mim.md` and `make-it-matter.md` out of `.opencode/commands/`. Reinstall for an update. A conflicting file stops installation before copying. A failed write can leave an empty directory; inspect it before retrying.
