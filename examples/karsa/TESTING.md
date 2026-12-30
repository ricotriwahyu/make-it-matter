# Reproducing the Karsa comparison

Use the same [original prompt](BRIEF.id.md) for both runs. Start in fresh sessions. Give only the second session the [Indonesian skill](original-guide.md). Keep the model, available tools and input data as similar as possible. Do not show either session the other output. The [English brief](BRIEF.md) is a translation for readers, not the prompt used in the recorded run.

## Try the recorded builds

Open `index.html` in a browser after downloading the repository. The wrapper displays the two builds at a selected viewport width and scales them to fit. Use **Full screen** to test a build at your actual window size. **Reset** reloads both simulations. Use the scenario selector to inject one failure at a time. Each order list has its own local state.

| Indonesian control or label | Meaning |
|---|---|
| Pesanan / Pelanggan | Orders / customer |
| Belum terkonfirmasi / Ditahan | Payment unconfirmed / fulfillment on hold |
| Terbayar / Perlu diproses | Paid / awaiting preparation |
| Sedang dikemas / Siap dikirim | Being packed / ready to ship |
| Dikembalikan / Refund ditinjau | Payment returned / refund under review |
| Hapus filter / Coba lagi | Clear filters / retry |
| Batal / Tutup | Cancel / close |

## Test procedure

The recorded checks use each original `index.html`. The side-by-side viewer uses `embedded.html` copies that focus the same dialog controls explicitly after opening. This replaces the `autofocus` attribute that browsers block inside sandboxed frames. Full-screen links open the original builds.

Start from a fresh page for each scenario. Use the same browser, zoom level and viewport for both builds. The `data-testid` names in the brief let you identify controls independently of their wording.

1. Compare the five orders and three storewide values with the brief. Keep the sample size separate from the store totals.
2. Search for `nAyA` and then `KR-2047`. Clear the query and select `hold`. Check for one matching order and a visible count.
3. With `hold` selected, search for `Naya`. Verify an empty state. Clear filters and confirm all five records return.
4. Open `KR-2047`. Check that it is held and preparation is unavailable.
5. With the hold filter active, open `KR-2047` using Enter, then press Escape. Check focus and filter state.
6. Inspect `KR-2044`, `KR-2045` and `KR-2046`. None should allow a repeat preparation. The refund review is still pending.
7. Start preparation for `KR-2048`. Press Escape in the confirmation. Repeat and cancel using the button. Check the original state.
8. Confirm preparation. Check that a second submission is unavailable while pending. Reopen the order after success. It should be marked `Sedang dikemas`, with no active preparation button.
9. Select **Load failure**. Retry and check that the list returns.
10. Select **Save failure**. Confirm preparation for `KR-2048`. Check the original state after failure, then retry without reloading. Verify success.
11. Inspect the list and held-order details at 1366 × 768, 768 × 1024 and 390 × 844 CSS pixels. Check page width and how much of the queue is visible without scrolling.
12. Watch for script exceptions and outbound HTTP requests during those steps.

Use the side-by-side images for visual review. The number of controls visible before scrolling is a density measure. It cannot tell you whether operators work faster or prefer a design. A usability study would need multiple participants, counterbalanced order and observed completion times and errors.
