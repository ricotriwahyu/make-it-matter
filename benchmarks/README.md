# Benchmark protocol

Each pair has one input and two independent sessions. The baseline did not receive Make It Matter. The assisted run received the relevant edition and access to its references. Both used the same task and tool environment with separate output folders. This measures behavior on the recorded inputs, not average model quality.

[Results](RESULTS.md) · [Bahasa Indonesia](RESULTS.id.md) · [Reproduction](run.md) · [Visual comparison](index.html)

## Cases

The first five prompts are reading copies. Their original exports lost some quotation marks and dashes; [original inputs](original-inputs.json) preserve the exact recorded wording, plus the affected editorial rubric and grade text. Only punctuation was repaired in the reading copies. The outputs were not rewritten. The historical Karsa study is separate from these trials.

| Case | Domain | Observable result |
|---|---|---|
| [poster](poster/prompt.md) | Art direction and frontend | A self-contained English exhibition page at 390 and 1440 px with original SVG, working dialog and preserved facts |
| [product](product/prompt.md) | Product UI and accessibility | A local Indonesian tea cart that respects stock, computes totals and exposes state to keyboard and assistive technology users |
| [engineering](engineering/prompt.md) | Writing, code, performance, game HUD | A four-heading handoff with exact word, code, median, FPS and accessibility requirements |
| [banking](banking/prompt.md) | Mobile banking and SaaS dashboard | Filter pending transfers, recover from offline checks and return focus without resubmitting |
| [editorial](editorial/prompt.md) | Article and technical documentation | Write a public update and an internal runbook from the same facts |
| [short-brief](short-brief/prompt.md) | Creative studio dashboard | Show sample invoices, monthly cash flow and an interactive control without prescribing the design |

## Review dimensions

- **Correctness:** facts, calculations, state transitions and requested files.
- **Task fit:** the primary user can complete the stated task without invented product behavior.
- **Craft:** hierarchy, typography, visual argument, responsive composition and useful detail.
- **Accessibility:** semantics, names, focus, keyboard, state announcements, contrast and non-color cues.
- **Engineering:** boundaries, idempotency, error recovery, resource limits and evidence.
- **Honesty:** tested results are separated from estimates and missing checks.

Do not reduce subjective craft to a single automated score. Use automated assertions for files, facts, selectors, calculations and state transitions. Use a blinded human review for visual distinctiveness and clarity. Report ties, regressions and sample size.
