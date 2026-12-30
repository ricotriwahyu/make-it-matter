# Karsa Fulfillment: comparing two working dashboards

> **Historical comparison.** Build B used an [earlier Indonesian edition of Make It Matter](original-guide.md), before the guide was split into modules. See [current trials](../../benchmarks/README.md).

[English](RESULTS.md) · [Bahasa Indonesia](RESULTS.id.md) · [Brief](BRIEF.md) · [Test procedure](TESTING.md)

![The same unconfirmed order in both mobile layouts](detail.png)

Two independent sessions received the [same Indonesian brief](BRIEF.id.md). Only B was given the Indonesian Make It Matter skill. Each session produced one prototype. Both had the same records, payment rules, test selectors, recovery scenarios and viewport targets. The English guide was translated afterward.

Download the repository and open `examples/karsa/index.html` for a local comparison. The surrounding page can switch languages. Inside the dashboards, all order labels remain in Indonesian. The controls operate on simulated data. No real orders, payments or refunds are processed.

| Build | Desktop | Tablet | Mobile | Specification (ID) | Evidence |
|---|---|---|---|---|---|
| A · Baseline | [Desktop](baseline/desktop.png) | [Tablet](baseline/tablet.png) | [Phone](baseline/mobile.png) | [Design A](baseline/desain.md) | [Checks](baseline/grading.json), [layout](baseline/layout.json) |
| B · Make It Matter | [Desktop](with-skill/desktop.png) | [Tablet](with-skill/tablet.png) | [Phone](with-skill/mobile.png) | [Design B](with-skill/desain.md) | [Checks](with-skill/grading.json), [layout](with-skill/layout.json) |

## Design trade-off

Both builds passed all 12 functional checks. A separates the store totals into an illustrated band and shows a product illustration in each order. B puts the totals in the masthead, groups the customer and products in one column and reserves the most prominent highlight for the payment hold.

At 390 × 844, both layouts show two detail buttons. The difference is what staff can read **before touching them**: in B, the second order's unconfirmed payment and hold are already visible. In A, those labels are below the fold. A provides stronger visual clues about product types. B is the better fit for the specific task of spotting payment holds. The full page measures 1,325 CSS px in B versus 1,703 in A on this viewport.

## How to read the numbers

The checks exercise behavior in Microsoft Edge using Playwright. The geometry check counts fully visible order-detail controls before scrolling. The hardware, user completion time, accessibility across assistive technologies and visual preference were not evaluated. More visible controls may reduce scrolling at the cost of visual space. One run per condition cannot establish a general advantage.

## Results
<!-- results -->

| Check | A · Baseline | B · Make It Matter |
|---|---:|---:|
| Records and store totals | Pass | Pass |
| Search, filter and count | Pass | Pass |
| Empty results and reset | Pass | Pass |
| Payment hold on KR-2047 | Pass | Pass |
| Escape, focus and filter retention | Pass | Pass |
| Three other orders are read-only | Pass | Pass |
| Cancel and Escape from confirmation | Pass | Pass |
| Repeat submission guard and final status | Pass | Pass |
| List failure recovery | Pass | Pass |
| Save failure recovery | Pass | Pass |
| List and detail page widths | Pass | Pass |
| External requests and JS errors | Pass | Pass |
| **Total** | **12/12** | **12/12** |

### Order detail controls visible before scrolling

| Viewport | A | B |
|---|---:|---:|
| 1366 × 768 | 5/5 | 5/5 |
| 768 × 1024 | 5/5 | 5/5 |
| 390 × 844 | 2/5 | 2/5 |
