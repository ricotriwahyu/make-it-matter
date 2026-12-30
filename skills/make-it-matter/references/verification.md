# Comparisons that can be checked

Use matched inputs and criteria. If the original output is unavailable, label the comparison as illustrative. Mark evidence as **observed**, **calculated**, **estimated** or **untested**. Never invent improvements, timings, costs, token counts or frame rates.

| Area | Useful measures | Preserve | Compare by |
|---|---|---|---|
| Writing | Word count, facts retained, score of five dimensions | Meaning, attribution, voice, conditions | The checked list of names, numbers and negations |
| UI | Steps to completion, actions retained, states handled | Accessibility, recovery, links and handlers | Same viewport, theme and content, side by side |
| Games | Frame time, response, simulation outcome | Rules, platform, comparable visual quality | Fixed camera, route, seed and build type |
| Code | Passing cases, branches, dependencies, change sites | Contracts, validation, data integrity | Same input through old and new code |
| Speed | Median and tail, absolute difference | Quality, memory, access | Several runs in changing order |

## Run a fair comparison

1. Write the criteria and the task before looking at either result.
2. Compare two unchanged runs first. That difference is the noise; a change inside it is a tie.
3. Change one thing. If two things changed, say that the cause is not isolated.
4. Check the control: compare against the obvious alternative as well as against nothing. Beating "no guidance" does not show that one guide beats another.
5. Hide labels when people or agents judge appearance, and vary the order.
6. State the sample size. One run per condition is an example, not a rate.
7. Have a fresh reviewer grade when possible. Give it the artifacts and criteria, not your conclusion. A self-assigned score is an opinion; call it one.

## Claims that need care

- "Accessible", "fast", "secure" and "fully optimized" need the test, scope and device behind them. Otherwise name what was inspected.
- A clean scan proves that the scan found nothing.
- A simulator, headless browser or debug build supports layout and logic, not speed or feel.
- Lines saved against code that was never written cannot be measured.

## Report

Show **before**, **after**, **evidence**, and **costs or limitations**. Call out ties and regressions. Attach images when looks changed and numbers when speed changed. For ordinary tasks return the requested artifact and only the limits that affect its use.
