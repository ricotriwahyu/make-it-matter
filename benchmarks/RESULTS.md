# Preview results · 0.1.0

[Bahasa Indonesia](RESULTS.id.md) · [Protocol](run.md) · [Visual comparison](index.html)

**Six pairs: A 33/36, B 36/36.** The five detailed briefs tied at 30/30. The short Studio prompt scored 3/6 for A and 6/6 for B. Only Studio used the latest revision of the v0.1.0 guide. One run per condition cannot establish a general advantage or a visual preference.

| Task and rubric | A · Baseline | B · Make It Matter | Outputs |
|---|---|---|---|
| [Press Room](poster/criteria.md) · English | [6/6](poster/baseline/grading.json) | [6/6](poster/assisted/grading.json) | [A](poster/baseline/index.html) / [B](poster/assisted/index.html) |
| [Daun Sore](product/criteria.md) · Indonesian | [6/6](product/baseline/grading.json) | [6/6](product/assisted/grading.json) | [A](product/baseline/index.html) / [B](product/assisted/index.html) |
| [Handoff](engineering/criteria.md) · English | [6/6](engineering/baseline/grading.json) | [6/6](engineering/assisted/grading.json) | [A](engineering/baseline/result.md) / [B](engineering/assisted/result.md) |
| [Library migration](editorial/criteria.md) · English | [6/6](editorial/baseline/grading.json) | [6/6](editorial/assisted/grading.json) | [A](editorial/baseline/result.md) / [B](editorial/assisted/result.md) |
| [Arus](banking/criteria.md) · English guide, Indonesian UI | [6/6](banking/baseline/grading.json) | [6/6](banking/assisted/grading.json) | [A](banking/baseline/index.html) / [B](banking/assisted/index.html) |
| [Studio](short-brief/criteria.md) | [3/6](short-brief/baseline/grading.json) | [6/6](short-brief/assisted/grading.json) | [A](short-brief/baseline/index.html) / [B](short-brief/assisted/index.html) |

## Where they differ

- **Studio:** A lacks a visible sample label. Changing the month only shows a notification, and row actions disappear on mobile. B labels sample data, updates cash flow with the month, and opens invoice details by keyboard at both widths. The designs use different sample records. The rubric scores behavior, not the amounts.
- **Arus:** A offers a separate shortcut to the uncertain transfer. B puts the filter closer to the top and highlights the transfer in the list. Neither retry changes the payment outcome; both restore focus and preserve the filter on Escape. [Phone A](banking/baseline/mobile.png) · [Phone B](banking/assisted/mobile.png).
- **Library migration:** A states the pause window first and separates the escalation step. B describes the scheduled window and explicitly addresses the case where staff cannot verify both reopening conditions. Both separate public copy from the internal checklist.

- **Poster:** A places the date, venue and action together under the title next to a bird carrying a print. B uses a sheet of paper carrying a roller, taller lettering and a bottom information strip. A keeps practical details close to the title. B gives the illustration and event name more space. [Compare both](../assets/press-room.png).
- **Tea store:** at 390 px, A separates the weight into a small label beside the title. B groups weight with unit price. Both show the cart summary without scrolling and cap the cart at three packets. [Phone A](product/baseline/mobile.png) · [Phone B](product/assisted/mobile.png).
- **Handoff:** the notices contain 24 and 23 words respectively. Both functions preserve zero and duplicates. Both report the 18 to 16 ms median change and two frames over budget. A proposes concrete warning thresholds; B relies on existing thresholds and includes a reduced-motion retest. B's sentence about meeting 60 FPS is awkward despite the correct calculation.

## What was tested

Local headless Microsoft Edge 159.0.4402.55, Playwright Python 1.65.2, Python 3.11.9 and Windows. HTML checks used 1440 × 900 and 390 × 844 CSS pixels in fresh contexts with reduced motion. HTTP(S) traffic was intercepted and recorded; no outbound requests or page exceptions were observed. The Python snippets were inspected and run with additional iterator input. Copy and HUD criteria included text checks and review. The trial did not test a production checkout, a game runtime or a physical screen reader.

Separate agent sessions received matched prompts. Only B received the modular guide. The executor model version per child, token use and run durations were not independently recorded. This is a comparison of the saved artifacts. No speed, cost or statistical claims are made. The [earlier Karsa experiment](../examples/karsa/RESULTS.md) is excluded from these totals.
