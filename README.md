# Make It Matter

**v0.2.0 · Public preview**　 [Bahasa Indonesia](README.id.md) · [Quick start](#quick-start) · [Gallery](#gallery) · [Test results](benchmarks/RESULTS.md) · [Sources](skills/make-it-matter/SOURCES.md)

**[Open live demos ↗](https://ricotriwahyu.github.io/make-it-matter/)** · [Compare A/B](https://ricotriwahyu.github.io/make-it-matter/benchmarks/) · [Download v0.2.0](https://github.com/ricotriwahyu/make-it-matter/releases/tag/v0.2.0)

![Make It Matter. Every word, pixel and line of code earns its place.](assets/banner.svg)

**One agent skill for writing, interface design, games and code review.** Before cutting a detail, ask what someone would lose. On a poster, the illustration may be the reason people remember the event. On a transfer screen, the most important detail may be the sentence that stops someone sending money twice.

The [English](skills/make-it-matter/SKILL.md) and [Indonesian](locales/id/make-it-matter/SKILL.md) editions share one ID and sixteen references; the agent opens only the ones a task needs. The guide is plain text. Demo pages and optional Python utilities live outside the installable folders.

**Try it:** `Use make-it-matter to review this screen on a phone. Keep the strongest brand detail, find one risky interaction and show how to test the fix.`

## Gallery

Try a prototype in your browser: [Press Room](https://ricotriwahyu.github.io/make-it-matter/benchmarks/poster/assisted/) · [Daun Sore](https://ricotriwahyu.github.io/make-it-matter/benchmarks/product/assisted/) · [Arus](https://ricotriwahyu.github.io/make-it-matter/benchmarks/banking/assisted/) · [Studio Sela](https://ricotriwahyu.github.io/make-it-matter/benchmarks/short-brief/assisted/) · [Karsa](https://ricotriwahyu.github.io/make-it-matter/examples/karsa/)

**These are browser screenshots of working prototypes.** Each screen in this opening gallery comes from a session given Make It Matter. The paired comparisons below include both conditions. Click any image to inspect it at full size.

| Press Room · event | Daun Sore · shop | Arus · transfers |
|:---:|:---:|:---:|
| [![Print fair with custom lettering, an illustrated sheet carrying a roller, date and visit action](benchmarks/poster/assisted/mobile.png)](benchmarks/poster/assisted/mobile.png) | [![Jasmine tea product with package, unit price, quantity and cart](benchmarks/product/assisted/mobile.png)](benchmarks/product/assisted/mobile.png) | [![Three outgoing transfers with an unconfirmed payment highlighted](benchmarks/banking/assisted/mobile.png)](benchmarks/banking/assisted/mobile.png) |
| [Desktop](benchmarks/poster/assisted/desktop.png) · [Brief](benchmarks/poster/prompt.md) | [Desktop](benchmarks/product/assisted/desktop.png) · [Brief](benchmarks/product/prompt.md) | [Desktop](benchmarks/banking/assisted/desktop.png) · [Brief](benchmarks/banking/prompt.md) |

### After the first tap

| Visit schedule | Stock limit | Offline status check |
|:---:|:---:|:---:|
| [![Visit dialog with the opening hours and 14:00 workshop](assets/gallery/schedule.png)](assets/gallery/schedule.png) | [![Three packets in the cart at Rp144.000; adding more is disabled](assets/gallery/cart-full.png)](assets/gallery/cart-full.png) | [![Offline error for TR-61 with a retry button that only checks status](assets/gallery/offline.png)](assets/gallery/offline.png) |
| Press Escape to return to the visit button. | [Two packets](assets/gallery/cart-two.png) cost Rp96.000. Three use up the stock. | [After retry](assets/gallery/recovery.png), the check succeeds but the transfer is still pending. |

<details><summary><b>Explore the complete flows · screenshots, source and checks</b></summary>

| Prototype | Desktop | Phone | What to try in the local demo |
|---|---|---|---|
| [Press Room](benchmarks/poster/assisted/index.html) | [A](benchmarks/poster/baseline/desktop.png) / [B](benchmarks/poster/assisted/desktop.png) | [A](benchmarks/poster/baseline/mobile.png) / [B](benchmarks/poster/assisted/mobile.png) | Open the schedule with Enter. Close it with Escape and check where focus returns. |
| [Daun Sore](benchmarks/product/assisted/index.html) | [A](benchmarks/product/baseline/desktop.png) / [B](benchmarks/product/assisted/desktop.png) | [A](benchmarks/product/baseline/mobile.png) / [B](benchmarks/product/assisted/mobile.png) | Add two packets and then one more. Clear the cart and try adding again. |
| [Arus](benchmarks/banking/assisted/index.html) | [A](benchmarks/banking/baseline/desktop.png) / [B](benchmarks/banking/assisted/desktop.png) | [A](benchmarks/banking/baseline/mobile.png) / [B](benchmarks/banking/assisted/mobile.png) | Filter pending transfers, open TR-61 and check its status twice. |

**A** = baseline. **B** = guide supplied. All amounts and transfer outcomes are simulated.

</details>

### A short request, a complete dashboard

> Buat dashboard keuangan studio kreatif kecil yang bagus dan khas, buat cek tagihan klien dan arus kas bulan ini. Bahasa Indonesia, data contoh, nyaman di laptop dan HP. Buat satu index.html interaktif yang bisa dibuka offline tanpa dependensi.

The brief asks for an offline finance dashboard for a small studio. It specifies the task and devices, leaving the visual direction open. This pair used the revised short-brief workflow. **A passed 3/6 checks; B passed 6/6.** In B, changing the month updates cash flow and the invoice controls work on a phone. The five earlier, more detailed prompts tied at 30/30 each.

[![Assisted desktop view of the studio's invoices and monthly cash flow](benchmarks/short-brief/assisted/desktop.png)](benchmarks/short-brief/assisted/desktop.png)

[Baseline desktop](benchmarks/short-brief/baseline/desktop.png) · [Baseline phone](benchmarks/short-brief/baseline/mobile.png) · [Assisted phone](benchmarks/short-brief/assisted/mobile.png) · [Checks](benchmarks/short-brief/criteria.md)

## Quick start

1. Download the repository and choose **one** language. Copy the entire `skills/make-it-matter/` or `locales/id/make-it-matter/` folder into your project's skill directory. Keep its references and licenses together.
2. Alternatively, from the repository root, run the optional helper with Python 3.10+. Replace `../shop` with an existing project. Append `--dry-run` to preview the destination.

```sh
python tools/install.py opencode --project "../shop" --commands
```

3. Try `/mim Review this checkout for double-payment risks. Do not edit yet.` The optional OpenCode commands `/mim` and `/make-it-matter` use the same guide. Check the agent's tool history for a skill load or file read. A good answer alone does not verify activation.

| Agent | Project path | What was checked |
|---|---|---|
| OpenCode | `.opencode/skills/make-it-matter/` | File copy, command templates and collision handling |
| Claude Code | `.claude/skills/make-it-matter/` | File copy and overwrite protection |
| Codex | `.agents/skills/make-it-matter/` | File copy and overwrite protection |

These were temporary installation tests, not live activation tests. [Installation, updates and removal](docs/install.md) · [Usage and activation check](docs/usage.md)

## Compare the same brief

![Press Room desktop designs. A uses a bird carrying a print. B uses a running sheet with an ink roller.](assets/press-room.png)

**A** did not receive Make It Matter. **B** was explicitly given the guide. Both runs received the same task within a pair. A groups the date, venue and button under the title; B gives more space to the illustration and puts the practical details in a bottom strip. Which one makes a visit easier to plan?

Open `benchmarks/index.html` locally. Select **Hide labels** before showing the pair to a reviewer. The viewer randomizes the sides, and **Reveal labels** preserves the order. Use the [review card](docs/review-card.md) to record a choice or a tie. On GitHub, links to HTML files show source; open the downloaded files in a browser to interact with them.

[Measured results and limitations](benchmarks/RESULTS.md) · [Reproduction](benchmarks/run.md) · [Recorded inputs](benchmarks/original-inputs.json)

## Beyond screens

| Work | What to inspect | Evidence |
|---|---|---|
| Customer notice | “We don’t know whether any data was lost.” The edit retains uncertainty and both timestamps. | [Notice and code](benchmarks/engineering/assisted/result.md) |
| Code review | `if x is not None` preserves zero and duplicates; a truthiness filter drops zero. | [Test cases](benchmarks/engineering/assisted/grading.json) |
| Game performance | Median frame time improved from 18 to 16 ms, yet two frames still missed the 60 FPS budget. | [Frame analysis and HUD](benchmarks/engineering/assisted/result.md) |
| Editorial | Library patrons need the pause window. Staff need the record count and a rule for reopening. | [Article and runbook](benchmarks/editorial/assisted/result.md) |

<details><summary><b>Earlier experiment · Karsa Fulfillment</b></summary>

![Historical mobile comparison of the Karsa operator dashboard](examples/karsa/mobile.png)

The earlier Indonesian guide was used for B, before the modular edition. Both dashboards passed 12 checks. Only B showed the second order's payment hold before scrolling at 390 × 844. [Read the study](examples/karsa/RESULTS.md) · [English translation](examples/karsa/english.png). Karsa is excluded from current totals.

</details>

## Inside the skill

| Task | References |
|---|---|
| Choose a distinctive direction without hiding the main action | [Design](skills/make-it-matter/references/design.md) · [Visual craft](skills/make-it-matter/references/visual-craft.md) · [Styles](skills/make-it-matter/references/styles.md) |
| Clean up a generic screen, or review and score it | [UI tells](skills/make-it-matter/references/ui-tells.md) · [Review](skills/make-it-matter/references/review.md) |
| Fit iOS, Android, the web or a right-to-left language | [Platforms](skills/make-it-matter/references/platforms.md) |
| Edit prose and interface copy, in English or Indonesian | [Writing](skills/make-it-matter/references/writing.md) |
| Implement forms, states, keyboard access and recovery | [Frontend](skills/make-it-matter/references/frontend.md) · [Accessibility](skills/make-it-matter/references/accessibility.md) |
| Improve feel, looks and frame pacing of a game | [Games](skills/make-it-matter/references/games.md) · [Graphics](skills/make-it-matter/references/games-graphics.md) · [Recipes](skills/make-it-matter/references/games-recipes.md) · [Optimization](skills/make-it-matter/references/games-optimization.md) |
| Find why a page or app is slow | [Performance](skills/make-it-matter/references/performance.md) |
| Trace regressions and compare alternatives | [Engineering](skills/make-it-matter/references/engineering.md) · [Verification](skills/make-it-matter/references/verification.md) |

The [coverage map](docs/coverage.md) lists what came from each of the seven source skills, what was changed and what was left out. The benchmark above tested v0.1.0; v0.2.0 has not been rerun on it.

## Project

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changelog](CHANGELOG.md) · [MIT for original contributions](LICENSE) · [Third-party terms](NOTICE.md)
