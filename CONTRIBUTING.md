# Contributing

Start with a small example: input, current behavior, desired outcome and a situation where the proposed rule should not apply. Keep each change focused.

- Keep `skills/make-it-matter/` and `locales/id/make-it-matter/` aligned. Retain the same ID, the sixteen reference filenames, and the same headings and table rows per file. Update `docs/coverage.md` when a source rule is added, changed or dropped. Keep executable code outside both folders.
- Attribute borrowed material and preserve its license and notices. Avoid new dependencies for editing the guides.
- Preserve the original benchmark outputs and prompts. Add revisions as new trials. Use separate sessions, the same brief and the same criteria for both builds. Report ties and any regressions. Never use self-assessed aesthetic scores as measured usability.
- Run `python tools/check.py` from a clean copy. Inspect relative links, verify both languages and manually exercise changed interface paths. Record what you tested. Do not include machine paths, credentials, session IDs, private logs or unrelated archives.

See [security reporting](SECURITY.md) for sensitive issues.

## Build a local release

With Python 3.10 or newer, use `python tools/package.py` from a clean repository. This runs the offline checker and replaces `make-it-matter.zip`, `make-it-matter-en.skill` and `make-it-matter-id.skill` in the parent directory. The guide archives contain one folder named `make-it-matter/` each. Extract one edition only. Only paths explicitly listed in [release-files.txt](release-files.txt) are packaged. Review any new entries and check the extracted archive before sharing it. Files already on the list must still be reviewed for private content.
