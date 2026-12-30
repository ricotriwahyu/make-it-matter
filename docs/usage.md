# Using Make It Matter

[Bahasa Indonesia](usage.id.md) · [Install](install.md) · [Home](../README.md)

The [entry guide](../skills/make-it-matter/SKILL.md) tells the agent which reference to read. You can request a specific reference by name. The guide is a set of instructions, not an automatic post-processor. A prompt asking for it is not evidence that your agent actually loaded it.

## Check your setup

Ask in a fresh session in the target project:

> Load `make-it-matter` and identify the path and version you read. Open its design reference. Explain one situation where keeping an illustration helps a user. Do not edit files.

Look for a skill-load event or file-read trace for `make-it-matter/SKILL.md` and `references/design.md`. A correct answer alone does not prove activation. If the tool cannot load the skill, supply those files as context. For OpenCode's optional commands, see [installation](install.md).

## Five prompts to adapt

| Job | Prompt |
|---|---|
| Edit copy | Use Make It Matter to rewrite this payment notice in 35 words. Keep the ID, amount and uncertainty. Return only the notice. |
| Design a product | Use Make It Matter to build a small studio invoicing dashboard. Use sample data. Make the overdue client easy to spot on a phone. Test the detail view with a keyboard. |
| Review before editing | Use Make It Matter to inspect this diff. Trace callers and the error path. Give a location, trigger, impact and regression check per finding. Do not edit. |
| Tune a game | Use Make It Matter to compare this level at 30 and 120 FPS. Keep the camera and route fixed. Distinguish calculated travel from measured frame time. |
| Compare variants | Use Make It Matter to compare these two mobile flows on the same failed payment. Identify which action is safe, how to recover, and what you could not verify. Allow a tie. |

## Read a result critically

For a review, look for findings and evidence before proposals. For an implementation, check that the most important interaction works, including one failure. For a short brief, look for clearly marked sample data. If a choice affects real funds, permissions or data loss, provide the missing constraint before proceeding. Compare screenshots at the same viewport and report differences separately from user preferences.
