# Running a case

## Check the existing snapshots

From the repository root, `python tools/check.py` checks links, installer behavior and consistency of recorded grades. To exercise the four interactive pairs again, use `python tools/browser_checks.py` with Playwright for Python and Microsoft Edge already installed. This optional check opens the saved files in fresh browser contexts, blocks HTTP(S) and checks core interactions at 1440 × 900 and 390 × 844. For Studio A it verifies that recorded limitations can still be reproduced, not that A met the brief. It does not grade visual quality, execute the Python excerpts, change the evidence files or call a model. Review the articles and code manually against their `criteria.md` files.

## Generate a new pair

Create two fresh sessions for each `prompt.md`. Give one the English `skills/make-it-matter/SKILL.md` for poster, banking, editorial, short-brief and engineering, or `locales/id/make-it-matter/SKILL.md` for product, including its references. Give the other no Make It Matter guide. Save the requested artifacts separately (`baseline/` and `assisted/`) outside the published evidence. Do not let one session read the other output. Set the checks in `criteria.md` before reviewing outputs.

The original five trials predate the short-brief revision within v0.1.0. For their exact prompts see [the original export](original-inputs.json). The Studio prompt was recorded directly as UTF-8. Fingerprints in [evidence.json](evidence.json) bind recorded grades to the files reviewed. If a trial changes, inspect and retest the affected files before updating their SHA-256 entries. A hash match is a consistency check, not a fresh evaluation.

For HTML cases, run the result from a local file server or `file://` as appropriate. Test both requested viewports, keyboard navigation, dialog close, error recovery, and outbound network requests. For the engineering case, run the asserts and calculate medians from the supplied lists. Record tool, browser, OS, model, run count and unverified areas in the report.

When a reviewer sees the outputs, hide the condition labels. Ask which result better serves the brief and why. A reviewer must be able to pick a tie. Publish raw outputs, criteria and notes alongside any aggregate.

Open `index.html` locally and select **Hide labels** before showing the page to a reviewer. This randomly sets the order. Ask the reviewer to name the first thing they notice, find the main action, then choose option 1, option 2 or a tie. **Reveal labels** keeps the order so their comments still correspond to the right build. The links and filenames disclose the original condition; use screenshots only if that matters. The page does not record preferences.
