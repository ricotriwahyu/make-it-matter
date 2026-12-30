# Type, colour, layout and motion

Numbers here are starting points and floors. The project's tokens win unless they fail a floor. Contents: by surface, type, colour, layout, depth, motion, intensity, ambitious effects.

## By surface

| | Persuade, experience | Operate, read |
|---|---|---|
| Type | Display face may carry the voice; fluid scale with `clamp()` | One tuned family, fixed rem scale, ratio 1.125 to 1.2 |
| Colour | May own whole regions | Action, selection, state and wayfinding; an accent works because it is rare |
| Layout | May be asymmetric if the subject earns it | Predictable, dense enough for daily use |
| Motion | One rehearsed focal sequence | 150 to 250ms feedback, no page-load choreography |

## Type

- Assign roles first: display, heading, body, label, metadata, data. Use the fewest sizes and weights that make them distinguishable. An app needs three or four sizes and two weights; editorial steps run 1.25 to 1.33.
- Body 16px or more on the web (14px for secondary text or a dense tool; inputs at 16px stop iOS zooming), measure 45 to 75 characters, line height 1.5 to 1.6 and larger for longer lines. Headlines 1.1 to 1.2. Tables may run wider.
- Display at most about 6rem, tracking no tighter than -0.04em. More space above a heading than below.
- Light text on dark: slightly more line height and tracking, sometimes one weight step up.
- `text-wrap: balance` on headings and `pretty` on paragraphs. Break a line by hand only between phrases, and check it at every width.
- Centre a button label optically: `text-box: trim-both cap alphabetic` on a block span around the text where supported, checked with real mixed-case labels.
- Tabular figures for columns. Paragraph spacing or first-line indent, not both.
- Load only the weights used; `font-display: swap` or `optional`; a fallback with matching metrics. Check that the font covers every shipped language and that its licence allows the use.
- Choose a display face from the subject's world. If the first idea was Inter, Geist, Space Grotesk, Outfit, Plus Jakarta Sans, DM Sans, Syne, IBM Plex, Space Mono, Playfair, Fraunces, Cormorant, Lora, Crimson, Newsreader, DM Serif or Instrument, look once more and keep it only if no other face does the job. "Books want a serif" and "tech wants mono" are not reasons, and a warm or literary subject does not by itself call for cream and serif. Never replace a brand face unasked. For product UI, system fonts are a good answer. A system face is not a brand's display voice, except where Editorial falls back to it until a web font is approved.

## Colour

1. Pick a dosage before hues. **Restrained:** neutrals plus one accent. **Committed:** one saturated colour on 30 to 60% of the surface. **Full palette:** three or four named roles. **Drenched:** the surface is the colour.
2. Let the scene decide light or dark: who uses it, where, in what light. Write that sentence down.
3. Define roles, not swatches: canvas, raised surface, text, secondary text, action, focus, selection, border, success, warning, error, info, data series. Components read roles, never raw hex.
4. For a new web palette OKLCH makes lightness steps predictable; reduce chroma near white and black.
5. On a coloured surface derive secondary text from that hue, not from grey. Prefer explicit colours to stacks of transparency.
6. Grey plus one accent that nobody chose is the category default, not a decision; keep it when the brand or the user calls for it. On persuade and experience pages let the strongest colour own a whole region instead of scattered accents. In a tool colour can own the rail or header, selection, states and data; sidebars and toolbars get a second neutral.
7. Dark mode is its own palette. Show elevation with lighter surfaces and check every pair again.

| Contrast | Minimum |
|---|---|
| Body text, placeholder text | 4.5:1 |
| Large text (24px, or 18.66px bold) | 3:1 |
| Meaningful icons, control boundaries, focus indicator | 3:1 |

The meaning of a colour follows the field and region: red is a gain on some markets. Compute the pairs, including hover, disabled where it must be read, and text on images. Never let colour be the only cue; simulate colour-vision deficiency for status and charts.

## Layout

- State the reading path, what belongs together, what leads and the intended density before moving boxes.
- **Squint test:** blurred, can you still name the primary element, the secondary one and the groups in order?
- Group by proximity before adding containers. Tight inside, clearly looser between. Use a 4-based scale and `gap` for siblings.
- Aim for one primary element, two or three secondary, the rest quiet. At a decision, four or fewer visible options are easy; at eight people skip or misclick. Main navigation holds about five.
- Make responsive behaviour structural: reorder, collapse, reflow. Use container queries for a component living in several widths, `minmax(0, 1fr)` and `min-width: 0` against overflow.
- Keep DOM and focus order the same as visual order.
- Cards are for things that stand alone. A list is usually better than a stack of cards.

## Depth and finish

Shadows have an offset and a soft blur, and belong to things that float: menus, dialogs, dragged items. Inner radius equals outer radius minus padding. One icon family, one stroke, aligned to the text. Do not crop an organic cut-out with a geometric mask. Theme selection, caret, scrollbar, focus ring and `accent-color` from the palette.

## Motion

First name its job: acknowledge an action, explain a change, keep continuity, or one authored moment specific to this product. If removing an animation loses nothing, remove it.

| Duration | Use |
|---|---|
| 100 to 150ms | Immediate feedback |
| 150 to 300ms | Routine state change |
| 300 to 500ms | Layout, overlay, view transition |
| 500 to 800ms | A deliberate focal entrance |

- Exit faster than entrance. Decelerate, for example `cubic-bezier(0.16, 1, 0.3, 1)`. No bounce by reflex. A press may scale to 0.97 or 0.98.
- Animate `transform` and `opacity` by default; blur, masks and shadow in small bounded regions. Avoid width, height, top, left and margins. `will-change` only while it runs.
- Hover never moves the hit area. Keep the element still and move a child, or it flickers at the edge. Delay an optional hover preview on entry, never on leaving.
- Content is visible at rest. A script failure must not leave a blank page.
- Stagger only a list that arrives as a list, and cap the total delay. Loops stop offscreen.
- With `prefers-reduced-motion`, replace travel with a fade or instant change and keep the feedback.
- Check entrance and exit separately, in normal and reduced motion: start, middle and end frames, interruption and repeated use. Look for crossfade dips, replayed entrances, a swap on the last frame and shadow jumps. One screenshot cannot show motion is smooth.

## Adjust intensity

**Bolder.** Amplify what the system already owns: its motif and type scale at full strength. Make one decisive move and quiet everything around it. Touch only the named section. Strip the copy: does the bare structure still show what matters? New colours, fonts or effects need the user's yes.

**Quieter.** Find the source first: saturation, contrast, weight, motion, scale or number of elements. Reduce saturation to about 70 to 85%, weights one or two steps, movement to 10 to 20px. Keep one anchor and the point of view. Quiet is not grey text on white.

**Distil.** Name the one goal. Cut, combine or disclose the rest. Keep what people need to decide, and say what was removed and where it can still be reached.

**Delight.** Put it at first use, completion, recovery or mastery, in proportion to effort and frequency. It must survive the hundredth repeat, never delay the task, never fake work, and never joke about money, loss or privacy. If a neighbouring product could use the moment unchanged, it is generic.

## Ambitious effects

Offer two or three directions with browser support, cost and fallback, and let the user choose before building. For a tool, extraordinary may mean 100,000 smooth rows or a dialog that grows from its trigger.

- **Continuity:** View Transitions, FLIP, `@starting-style`. **Scroll:** `animation-timeline` behind `@supports`, with a static fallback. **Rendering:** Canvas, WebGL, or WebGPU after an adapter check with a WebGL2 fallback. **Heavy work:** workers, OffscreenCanvas, WASM. **Values:** `@property`, Web Animations.
- Fix weak basics before adding spectacle, and change how a thing feels, not what the product does.
- One such moment per surface. Start heavy contexts near the viewport and pause them offscreen. Below 50 FPS on a mid-range device, simplify. Sound and device sensors only after consent.
