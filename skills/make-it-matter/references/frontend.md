# Frontend implementation

Start with the real route and one representative record. Map the data owner, supported platforms, controls and effects before changing markup. Match project primitives, tokens and naming. Contents: states, mutations, components, content extremes, gestures, resilience, finish.

## States

Write a table: trigger, visible message, available actions, exit. Distinguish loading, stale, empty, no results, permission denied, read-only, failed, offline and unknown. Every control also has default, hover, focus, active, disabled and busy.

- Show one skeleton shaped like the result, not a chain of spinners. Show empty only after loading succeeds. A long wait shows real progress when it is known and an honest expectation when it is not.
- Keep drafts, filters, scroll and selection after a recoverable error, a refresh and Back. An update that arrives by itself (clock, live data) keeps focus and scroll where they were.
- An older response must not replace newer results: abort it or compare a request ID.
- One failing component must not blank the page.

| Response | Show |
|---|---|
| 400, 422 | The field and how to fix it |
| 401 | Sign in, then return to the same place |
| 403 | Why, and how to get access |
| 404 | What is missing and a way back |
| 409 | What changed and which version to keep |
| 429 | When to try again |
| 5xx, timeout | Whether the action may have happened, then a safe next step; offer support if it repeats |

## Mutations

1. One source of truth per field. Validate on the client for speed and on the server for safety.
2. Explain the consequence before a consequential action. Guard repeat activation while pending. After success, a second press on the same spot must not reverse the action: do not swap Undo in where Confirm was and give it focus. Put Undo beside the new status.
3. When the outcome is unknown, reconcile before retrying. Use an idempotency key where the backend supports one. A disabled button cannot enforce authorization or deduplicate requests on the server.
4. Optimistic update only when it can be rolled back visibly. Never for payments, permissions or deletion that cannot be undone.
5. No fake success. In a prototype, label simulated operations and make failures repeatable.

## Components

- Prefer native elements and the project's components. Extend a shared part instead of cloning it.
- Use a modal only when the task needs interruption or protected focus; try inline editing, a panel or a page first.
- Overlays escape clipping containers through `<dialog>`, `popover` or a portal.
- Put view state in the URL through the router, keeping other parameters. Nothing private goes there.
- For a clickable row, stretch the name's link and keep other controls above it. Do not nest interactive elements.
- Connect every visible action. Preserve routes, field names, analytics, test IDs, focus return and keyboard behaviour unless the brief changes them.
- `useEffect` is not the place for values that can be derived. Clean up listeners, timers, subscriptions and requests.

## Content extremes

Test 0, 1, typical and 1,000 items; a 100-character name; one character; emoji, accents, CJK and right-to-left; missing image, null and very large numbers; the longest translation; 200% zoom.

- `min-width: 0` on flex and grid children; `overflow-wrap: anywhere` for long tokens. A truncated value needs a way to be read in full, by keyboard too.
- Reserve image and async space. Reflow around content and preserve comparison units.
- Paginate or virtualize long lists without breaking find, focus or screen-reader position. Give large lists search or filters.
- Inputs: right `type`, `inputmode` and `autocomplete`; allow paste; mark required or optional consistently; show validation beside the field, before submission where possible, but let people submit and then say what is missing instead of disabling the button without a reason; keep the field above the on-screen keyboard.

## Gestures

Handle `pointercancel`, `lostpointercapture`, a release outside, window blur and a second pointer. After each, the next drag works without a reload. Set `touch-action` only on the drag surface so the page still scrolls. Add a regression test for each gesture fix when the runner can drive input.

## Resilience

- Core content and links work before scripts finish, where the stack allows it. Detect features, not browsers.
- Debounce search (about 300ms); throttle scroll work. Test offline, slow and mid-request loss.
- Treat all displayed data as untrusted: escape by default, sanitize rich text, validate URL schemes.
- Provide an animation-free path and content that is visible without the reveal script.

## Finish

1. Walk the happy path and one failure through the rendered result by mouse, keyboard and touch size.
2. Check 375 and 1440 wide at least, both themes, zoom, long content and the console. Run the project's accessibility checks, such as axe, if it has them.
3. Compare the inventory of links, fields, handlers and test IDs with the original.
4. Remove debug code, dead styles and accidental churn.
5. Recheck [accessibility](accessibility.md), and measure real delays with [performance](performance.md).
