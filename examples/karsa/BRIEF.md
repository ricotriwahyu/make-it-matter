# Karsa Fulfillment — design and implementation brief

This is an English translation of the [Indonesian prompt](BRIEF.id.md) used for both runs. Keep the Indonesian product labels and test selectors below when reproducing the test.

Act as the product designer and front-end engineer responsible for a working operations dashboard. Build **Karsa Fulfillment** for an Indonesian coffee subscription shop. Operators work six to eight hours per day on a 1366 × 768 laptop. Supervisors also use 768 px tablets. The interface should feel like a tool built for this shop, not a landing page or a generic SaaS template.

## Operator goals

1. Find orders with an uncertain payment outcome.
2. Inspect an order without losing the current list context.
3. Print or prepare a paid order. For this prototype implement preparation only, as described below.
4. Prevent duplicate shipments, duplicate refunds and unexplained status changes.
5. Complete tasks using a keyboard or narrow screen.

## Simulated data

Use only these records and the supplied summary. Do not invent business metrics or performance claims.

| ID | Customer | Order | Total | Payment | Fulfillment | Time |
|---|---|---|---:|---|---|---|
| KR-2048 | Naya Putri | 2 × Flores Honey, 1 × Filter 02 | Rp248.000 | Terbayar | Perlu diproses | 08:42 |
| KR-2047 | Bagas Rahman | 1 × Sumatra Gayo 250g | Rp119.000 | Belum terkonfirmasi | Ditahan | 08:35 |
| KR-2046 | Sinta Lestari | 1 × Langganan Espresso Bulanan | Rp189.000 | Terbayar | Sedang dikemas | 08:18 |
| KR-2045 | Dimas Ardi | 3 × Cold Brew Bottle | Rp276.000 | Terbayar | Siap dikirim | 07:56 |
| KR-2044 | Rara Wijaya | 1 × Java Preanger 500g | Rp156.000 | Dikembalikan | Refund ditinjau | 07:41 |

Storewide snapshot: **12 orders to process**, **3 payments to check**, **Rp1.840.000 in sales today**. Show the period or source where needed. Keep the five recent orders distinct from the storewide snapshot. No invented growth, customer totals or extra statuses.

## Constraints

- Never repeat a charge or prepare a shipment for an unconfirmed payment. A refund under review is not a completed review.
- Confirm consequential changes and explain the outcome. Support search by ID and name, removable filters and a visible result count.
- Let operators close details with Escape. Avoid keyboard traps with no exit.
- Write concise Indonesian product copy. Remove generic apologies, marketing claims and instructions that repeat controls. Communicate status with more than color.
- Avoid gradients, nested decorative cards, unsupported badges, excessive motion and icons on every label.

## Required states and deliverables

Provide final copy for the normal list, loading, no matches, load failure, unconfirmed payment, action in progress, success and failure. Include visible focus, accessible names for icon controls, sensible Tab order, appropriate touch targets and layouts at 768 and 390 px.

Supply a self-contained `index.html` with inline CSS and JavaScript and a `desain.md` specification. Document hierarchy, operator flows, desktop/tablet/phone layouts, components and states, semantic colors, type, spacing, radii, focus, final messages, and testable acceptance criteria. Exclude reviewer commentary from the operator UI. Use no external assets or back end. Create original vector artwork only where it supports the work.

## Interaction contract

Open details using an order button. Only KR-2048 may move from “Perlu diproses” to “Sedang dikemas”. Explain why and what changes before confirming. Block repeated submission, retain data on failure, allow retry and announce success. Keep all other orders read-only. Do not add transactions, printing, fake navigation or inert controls. Keep critical information available on small screens.

Use `data-testid` values `search`, `payment` (native select with `all`, `hold`, `paid`, `return`), `clear`, `count`, `open-KR-2048` and equivalent IDs, `detail`, `prepare`, `confirm`, `cancel`, `refresh` and `retry`. Support `?fail=list` to fail the first load and `?fail=action` to fail the first confirmation. In each case, retry succeeds without a page reload. Start normally without a parameter. Simulate 500–800 ms of work. Close the detail on success, update the row and show a notice. Escape from confirmation returns to details; Escape from details returns focus to the opener.

Before delivery, open KR-2047, search for Naya, filter by “Belum terkonfirmasi”, test prohibited actions, close details with Escape and resize the viewport. Identify what is simulated.
