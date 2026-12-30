# Coverage map, v0.2.0

What Make It Matter took from its seven sources, what it changed and what it left out. Sources and licenses are in [SOURCES.md](../skills/make-it-matter/SOURCES.md).

## How it was counted

Four independent reviewers, each a separate AI agent, listed the concrete rules in the source files and looked for each one in the English edition. They did this three times: before the revision was finished, after the first fixes and after the second. The table shows the third count. The open items they listed as worth adding were added afterwards, and **nobody has counted a fourth time**.

| Source | Rules listed | Covered in the last count | Left out with a reason | Partly or missing then |
|---|---|---|---|---|
| Stop Slop | 35 | 35 | 0 | 0 |
| Anti-AI-Slop Writing | 46 | 45 | 0 | 1 |
| Ponytail | 88 | 87 | 0 | 1 |
| Unslop UI | 66 | 62 | 3 | 1 |
| Unslop Anything | 344 | 339 | 2 | 3 |
| Gamedev | 538 | 500 (93%) | 10 | 28 |
| Impeccable | about 803 | about 704 (88%) | about 10 | 89 |

Stop Slop, Anti-AI-Slop Writing and Ponytail were counted twice, not three times; their row is the second count.

**Read these numbers with care.** They are hand counts. Another reader would split the rules differently: the reviewers put the Gamedev range at 88 to 95% and Impeccable at 83 to 91%. Text was revised towards the reviewers' own lists, which favours the score. A covered rule shows that the text says it, not that an agent will follow it.

## Blind comparison with the original skills

One agent worked with the original skills and another with this guide, on the same task. Two judges per task, who did not know which was which, scored both against criteria written beforehand. Each condition ran once, so these are examples, not rates. The outputs are not stored in this repository.

| Task | Original skills | This guide | Both judges preferred |
|---|---|---|---|
| Indonesian email and English post | 5.5 and 5.5 of 6 | 6 and 6 of 6 | This guide, slightly |
| Code review with planted faults | 7.5 and 7.5 of 8 | 7.5 and 7.5 of 8 | This guide, slightly |
| Clinic front desk screen | 8 and 7.5 of 8 | 7.5 and 7.5 of 8 | Originals, slightly |
| Godot cabin plan | 8 and 8 of 8 | 7.5 and 8 of 8 | Originals, slightly |
| Phone stock count, after revision | 7.5 and 7.5 of 8 | 8 and 8 of 8 | Originals, slightly |
| Unity platformer plan, after revision | 7.5 and 7.5 of 8 | 7.5 and 7.5 of 8 | Originals, slightly |

The guide was edited after each round to answer the judges' findings. The last edits have not been tried.

## Where each group went

| Source group | Reference |
|---|---|
| Phrases, words, structures, rhythm, channel formats, voice, scoring | [Writing](../skills/make-it-matter/references/writing.md) |
| Smallest change, depth levels, review, audit, debt, task to pull request | [Engineering](../skills/make-it-matter/references/engineering.md) |
| Brief, direction, surfaces, passes, onboarding, design document | [Design](../skills/make-it-matter/references/design.md) |
| Type, colour, layout, motion, bolder, quieter, distil, delight, effects | [Visual craft](../skills/make-it-matter/references/visual-craft.md) |
| Tells with a reason to keep, charts, search patterns, guardrails | [UI tells](../skills/make-it-matter/references/ui-tells.md) |
| Monochrome, editorial, iOS native, Material You | [Styles](../skills/make-it-matter/references/styles.md) |
| Audit, critique, severity, scores, personas, follow-up | [Review](../skills/make-it-matter/references/review.md) |
| iOS, Android, stacks, web, adapting, right to left, languages, capture commands | [Platforms](../skills/make-it-matter/references/platforms.md) |
| States, mutations, gestures, resilience | [Frontend](../skills/make-it-matter/references/frontend.md) |
| Names, keyboard, status, floors, measuring snippet | [Accessibility](../skills/make-it-matter/references/accessibility.md) |
| Web and app speed, profilers | [Performance](../skills/make-it-matter/references/performance.md) |
| Loop, guidance, feel, animation, combat, levels, story, HUD, sound | [Games](../skills/make-it-matter/references/games.md) |
| Light, bakes, materials, objects, 2D, worlds, quality levels, visual faults | [Game graphics](../skills/make-it-matter/references/games-graphics.md) |
| Starting values by complaint | [Game recipes](../skills/make-it-matter/references/games-recipes.md) |
| Frame time, memory, upscaling, Unity, Godot, Unreal | [Game optimization](../skills/make-it-matter/references/games-optimization.md) |

## Left out

The main reasons are in [SOURCES.md](../skills/make-it-matter/SOURCES.md): programs and downloads, commands and mode files, and rules that conflict with another source. These smaller items are also absent, because each has little effect or goes out of date quickly:

- **Type and colour:** underline offset, `size-adjust`, tinting neutrals.
- **Motion:** spring libraries, SVG filters, chart morphs, interruptible animation APIs.
- **Web performance:** HTTP/2 and sprites, service workers, bundle analysers, connection-aware loading.
- **Adapting:** TV and watch, email links into the app, printed page headers.
- **Onboarding:** skip rates, checking that practice succeeded.
- **Review:** the 24px circle test, recents and favourites, one closing offer.
- **Stacks:** per-framework component tables beyond the main building blocks, shader-jank and bundle readings per route.
- **Games:** upscaler lists per engine plugin, audio middleware names, curve names, named colour harmonies, further reload details.

## If you change a rule

Update the English and Indonesian references together, then this page. `python tools/check.py` compares headings and table rows of both editions; it cannot compare meaning.
