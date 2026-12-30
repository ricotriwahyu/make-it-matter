# Code, audits and agent workflows

Contents: smallest complete change, depth, reply, debugging, review and audit, finding format, debt, tests, task to PR.

## The smallest complete change

Read the task and the code it touches. List every place the change must reach: callers, tests, fixtures, configuration, exports. Then ask what it could break: data it would destroy or expose, callers that stop working. That is the scope. Extra features are not.

Take the first option that fully works:

1. **Does it need to exist?** Skip options and flexibility nobody asked for and name them in one line. A vague "build me X" gets the smallest version that does the core job.
2. **Already in this codebase?** Use the helper, component or pattern the way its neighbours do.
3. **Standard library or platform feature?** Use it, unless the project has its own. A house component beats a native widget.
4. **Installed dependency?** Use it. Do not add one for a few lines.
5. **One line a reader gets at a glance?** Write one line.
6. **Otherwise** write the minimum code that works.

- Be economical about the solution, never about finishing. Update the callers, tests and fixtures the change breaks.
- No wrapper, factory, type conversion, configuration or "for later" code without a present need. Keep the layers and conventions the project already has. Deleting beats adding.
- The shortest diff wins only after you know everything it must touch. A one-liner that needs decoding is not short.
- Between options of equal size, take the one that is right on edge cases.
- Code you move or merge keeps its validation and error handling.
- Comment the why the code cannot show, in one line. Mark a deliberate limit as `shortcut: <the limit>, <when to upgrade>`.

**Never cut:** validation at trust boundaries, authorization, error handling that prevents data loss, security, accessibility, hardware calibration, anything the user asked for.

## Depth

| Level | Behaviour |
|---|---|
| **Light** | Build what was asked. Name a smaller option in one line and let the user pick |
| **Full** (default) | Apply the rules above and take the smallest option that fully works |
| **Strict** | Before building, also question any part the need does not justify |

Every level updates the callers it breaks. Depth does not widen edit permissions. End an implementation reply with one or two lines: what was skipped or unchecked, and any risk the user must know.

## Debugging

Reproduce the symptom or write the case that shows the old behaviour. Search every caller of the function before editing it. Fix the root cause once, in the shared code, rather than patching the caller that happened to report it. Show old and new behaviour on the same input.

## Review a change, or audit a repository

**Change review:** what the user named; otherwise uncommitted changes, otherwise the last commit. Read the diff, trace where the changed data comes in, is stored and goes out, then read the callers, callees, tests and README. A change can break code it does not touch, so check every caller when a signature, return value or behaviour changes.

**Repository audit:** what the user names, otherwise the whole repository. Map first: README, deploy and build configuration, dependencies, entry points, tests. Trace the main flows from input to storage to output. Go deep where a mistake costs the most (user input, money, authentication, data writes, jobs, anything shared between processes) and list the parts you did not read.

Find the expected load in the README and deployment configuration and state it: one person running a script, or many users and processes at once. Then look for, in this order:

1. **Bug:** wrong result, crash, empty, zero, last item, rounding, time zones, one caller fixed while the shared function stays broken. At each limit try the value just below and just above, against the rule the code follows and not only the examples in the ticket. Look for callers that disagree with what a function returns, and one rule applied differently in two places.
2. **Risk:** injection, weak randomness, secrets in code, missing input or permission checks, swallowed errors, writes in the wrong order, no transaction.
3. **Scale:** check-then-write races, the same work done by every process, memory or lists that only grow, one query per item, quadratic work on large input, per-process state that must be shared. For a cache ask four things: who clears it, what bounds it, does it also remember misses, and can an old copy be written back over a newer value. For a removed lock name each record it protected.
4. **Missing test:** a branch, parser, money, security, data write or bug fix with nothing that fails when it breaks. Ask for one good test, not coverage.
5. **Speed:** a large slowdown is a problem; a small win in a hot loop is a suggestion, unless the software counts milliseconds.
6. **Lean:** *delete* dead code and unused options; *reuse* the helper that exists (name its path); *native* where the platform already does it; *merge* near-copies that must change together; *split* a function doing unrelated jobs, by job and never just to shorten it; remove an abstraction with one implementation or a dependency a few lines could replace.

Before reporting: every finding needs a concrete case, "this input leads to this wrong result". Re-read the cited lines and confirm the case can happen. No case, no finding; put a suspicion you could not settle under **Not checked**. Propose the smallest fix, preferably one that deletes code, without a layer or option the problem does not need. The fix must work as written: name the imports, callers and data it also needs. Search the whole tree, including configuration and string references, before calling code unused. A `shortcut:` comment that names its limit is a decision, unless the assumed load already crosses it. Leave out style taste and vague worries. Keep secrets out of the report.

## Finding format

Use short sentences and everyday words; explain a technical term at first use. Open with **What this change does** in two or three sentences; an audit opens with **What this repository does** and the assumed load. Give every finding the four parts below, one or two sentences each, and skip empty groups. Put the most important first. Number findings across the groups so the user can say "fix 2 and 5". Limit an audit to 20 and say how many smaller ones were left out.

- **Must fix:** bug, security, data loss, breaks at the assumed load.
- **Should fix:** risky code without a test, real slowness, duplication, a function that mixes jobs, code that should not exist.
- **Nice to have:** small speed-ups and shorter forms.

> 2. **Orders land on the wrong day** (`billing/close_day.py:40`)
>    - **What this is:** at midnight this job closes the day and bills its orders.
>    - **Problem:** "today" comes from the server clock in UTC, so an order placed at 00:30 in Jakarta is billed on the day before.
>    - **Fix:** compute the day once in the shop's time zone. One line.
>    - **If we skip it:** late orders show the wrong date and accounting corrects them by hand.

Close with a verdict ("Ship" or "Fix 1 and 3 first"; for an audit, "Healthy" or what to fix first), the lines or dependencies that could go when there are lean findings, and **Not checked**. If nothing is wrong, say so and say what you checked. A review edits no code.

## Technical debt

- **Ledger of deliberate shortcuts:** search comment markers `shortcut:` (or the project's own word, such as TODO) outside ignored folders. Older Ponytail projects use `ponytail:`. Skip hits that are not deferrals, such as keyboard shortcuts. Group by file, change nothing, and save the ledger only if asked. One row each: `file:line`, what was simplified, its ceiling, the trigger to revisit. Tag entries with no trigger; those are the ones that rot. End with the count and how many have no trigger.
- **Ranking:** order by how often it disrupts work, its risk and its repair cost. Separate proven dead code from code reached through configuration. Measure branches, dependencies or change sites; line count alone says little.
- Never claim lines, time or money saved against a version that was never written.

## Tests

New non-trivial logic (a branch, a loop, a parser, money, security, a whole script) leaves one small test or assert-based check. Trivial changes need none. Cover a normal value, a meaningful boundary and the original failure. Separate checks you ran from tests you propose, and quote failures as printed.

## Task to pull request

Pushing, opening a PR, posting reviews and resolving threads are external actions. Restate the task and plan, say which of these the plan includes, and wait for a clear go. If the user asked for a draft only, stop at the draft. Ask before widening the scope later.

1. **Get the task** from the ticket, the text or an open PR. If you cannot open the ticket, ask for its text; never guess it. Define acceptance criteria. For an open PR, use its existing branch and the worktree that has it, continue the round count, open no new PR, load earlier rejections and start at step 5.
2. **Isolate:** a feature branch from the up-to-date default branch, in a separate worktree when the current one is in use. Follow the repository's branch naming, else `feat/<ticket>-<slug>` or `fix/<slug>`.
3. **Implement**, run the project's tests and linters, and gate on their exit codes. Then commit, push and open the PR, using the repository's template. It says what changed, why, how it was tested and links the ticket.
4. **Review with fresh eyes:** each round, give a new agent the PR, the checkout path, the review rules above and the rejected findings with reasons, which need a new concrete case to be raised again; leave out your conversation. Without one, review from the diff and say that it was not independent. Post one review with one comment per finding, each starting with a fixed label, round and severity so your comments can be told from a person's. A finding outside the diff goes on the nearest changed line or in the review body, or the host may reject the whole review. With no findings, post that.
5. **Collect everything open:** unresolved threads, review bodies and plain comments from every author, not only your reviewer.
6. **Judge each:** *real* (fix it), *false positive* (prove it with a case from the code) or *intended* (cite the decision). Do not accept a finding because it was written down, or reject one because it is work. When intent is unclear ask that one question and keep working on the rest.
7. **Then** run tests, commit and push without force, and only after that answer every item ("Fixed in <sha>: <what>" or the reason) and resolve what is settled. Leave a human's thread open when you rejected their point.
8. **Repeat** from step 4 until a round finds nothing and the only open threads are human ones you have answered. After ten rounds stop and ask. Leave merging to the user.

Report the link, rounds, what was fixed, what was rejected and why, and which threads wait for a person.
