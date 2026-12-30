# Sources and scope

Make It Matter combines seven skills into one guide. Overlapping rules were merged, rewritten and reorganized; conflicts were settled in favor of the user's task, accuracy, safety and access. This is an adaptation, not a bundle: the upstream projects remain the reference for their own tools.

| Source at the reviewed revision | License | Where it went |
|---|---|---|
| [Anti-AI-Slop Writing](https://github.com/jalaalrd/anti-ai-slop-writing/tree/63255f9bbb75a265dc5786a04535cd033f487756) | MIT, stated in its README; the archive has no separate license file | `writing.md`: word lists, rhythm, channel formats, voice |
| [Stop Slop](https://github.com/hardikpandya/stop-slop/tree/8da1f030185bdfe8471220585162991eaeb970e9) | MIT | `writing.md`: phrases, structures, five-part score, worked repairs |
| [Unslop UI](https://github.com/felipebasurto/unslop-ui/tree/073666a5afcfdf64d9ad890cbc4ed2d7681a3594) | MIT | `ui-tells.md`: tells with reasons to keep, charts, guardrails, report |
| [Unslop Anything](https://github.com/erkamyaman/unslop-anything/tree/af91cb5ddb1b68b40909aff86a1167b1db761c35) | MIT | `design.md`, `review.md`, `styles.md`, `platforms.md`, `performance.md` |
| [Impeccable](https://github.com/pbakaus/impeccable/tree/98b3a9d307d5e2477bac5fba66b557c8728bf3ad) | Apache 2.0 with NOTICE; changed and condensed here | `design.md`, `visual-craft.md`, `review.md`, `platforms.md`, `accessibility.md`, `frontend.md` |
| [Gamedev](https://github.com/Serion89/gamedev/tree/659f968849c692ffe05eb830baa7575e76785d64) | MIT | `games.md`, `games-graphics.md`, `games-recipes.md`, `games-optimization.md` |
| [Ponytail](https://github.com/DietrichGebert/ponytail/tree/c01848810e995f356b91dfcf5d1d24fa8c5dda67) | MIT | `engineering.md` |

**Second-hand credits.** Unslop Anything adapts its triage, direction and pass order from [Unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)); `design.md` rewrites and shortens that material. Unslop UI takes its writing rules from Lauren Tan's unslop skill in [pstack](https://github.com/cursor/plugins/tree/main/pstack) (MIT).

License texts and notices are in `licenses/`. The links identify sources; reading the guide needs no network.

## Settled conflicts

| Sources disagree | Here |
|---|---|
| Ban every em dash, or allow one in 500 words | Avoid; one in 500 only when the writer's own style uses them |
| Ban every passive and every adverb | Passive when the actor is unknown or should not be blamed; an adverb stays when it changes the fact |
| Plain word, or the less obvious word | Plain word |
| Preserve the existing look, or push for a distinctive one | Refinement preserves; redesign and open briefs get a new direction |
| Serif, dark mode or one accent as a tell, or as a style | A tell only when the brief left it open and nothing in the product explains it |
| Side stripe on alerts: always banned, or allowed | New alerts use a tint, full border or icon; a style the project already has stays |
| Severity P0 to P3, or three levels | Three levels plus "Ask first"; at most eight minor findings |
| Always ask before designing, or go ahead | Short briefs proceed on stated assumptions; a heavy case or a new identity agrees on a direction first |
| Fewest lines, or full states and access | Fewest lines after validation, recovery and access are covered |

## Left out on purpose

- Hooks, launchers, installers, bundled scanners, telemetry, accounts, background servers and asset downloaders. The skill is plain text; `ui-tells.md` has search patterns and `accessibility.md` a read-only snippet instead.
- Gamedev's capture, compare, crop, sound-check, bake and settings scripts. The references describe the method instead.
- Upstream command names, mode state files, random direction catalogues and live-edit protocols. Ask in plain words.
- Generated mockup rounds, plan review pages and scored Nielsen heuristics: replaced by written directions and six scored dimensions.
- An illustration in every empty state: it conflicts with the decoration rules.
- Small or dated advice listed at the end of the repository's coverage map.
- Lists of typical first words per AI model: they go stale and do not help the reader.
- Long code samples and vendor lists that go stale. The references name the API to look up.
- Upstream marketing numbers and benchmark claims. Values from game recipes keep the label of who tested them.
