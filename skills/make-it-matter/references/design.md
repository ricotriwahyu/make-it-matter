# Interfaces, interaction and visual systems

Contents: scope, brief, visual argument, mockups, direction, by surface, work order, onboarding, design system, self-check. Then open [visual craft](visual-craft.md) for numbers, [UI tells](ui-tells.md) before writing new UI and for cleanup, [styles](styles.md) for a named system, [platforms](platforms.md) for iOS, Android and web, and [review](review.md) for an audit.

## Decide how much to change

- **Healthy:** say so, offer two or three small refinements with exact values, and apply them only if the user agrees.
- **Light:** fix the findings. Keep palette, type, layout and imagery; larger ideas go in the report.
- **Heavy:** generated patterns across the screen, a blocked task or false information. Agree on a direction first, then work through every pass.
- **Refinement preserves, redesign replaces.** Refinement keeps identity, behaviour, copy and everything outside scope. Redesign keeps product truth, content, function and constraints. Do not polish a look the user has rejected, and do not slip a redesign into a polish.
- A section or page added to an existing system keeps its type, colour and components and varies only the structure. A missing design document does not mean there is no identity: read it from the code. Ask before changing navigation structure, visual identity, a frequent control or a dependency.

## Brief

Settle these from the project first and ask at most two or three questions about what is left: who arrives and in what situation; the one thing they must do or understand; what is true here and nowhere else; real content with its smallest, usual and largest amounts; states that matter; what must stay untouched; how finished it must be (exploration, one finished screen or a whole flow); what would make a polished result feel wrong. Never ask for CSS values or suggest a look inside a question. When asked only to plan, return job and audience, outcome and proof, direction, scope, states and ranges, interaction, constraints and open decisions, then stop.

## Choose a visual argument

Finish this sentence before styling: "A visitor should notice ___ first because ___." Ground the composition in one piece of real material: a print crease, a map scale, a coffee label, the geometry of a court. Repeat its logic in two useful places, such as a crop and a navigation cue. If only the product name would need changing for an unrelated client, revisit the idea.

For an open brief:

1. Write down the page this category always ships and its predictable opposite. Both are ruts. So are the literal reading of the product's name or metaphor and the audience's own tools, such as a terminal for developers; use at most one of each.
2. List about seven concrete things the audience knows by heart: publications, notation, places, rituals, packaging, signage. If more than three share one material, dig further. Ask what this was as an object, before the web. On operate and read pages the audience's own tools are never the source.
3. Turn the best into two or three complete directions that differ in reading path, scale and imagery, not hue. Give each a name a friend would use, one sentence on how it looks, the first viewport, the signature interaction and its honest risk. Offer only what is true, affordable and works across the whole surface. Include the conventional option if the user may want it; if chosen, ask for two or three peer products and match their craft without irony.
4. Let the user choose for a new identity. For a whole new page in an existing identity, offer two or three structures instead. If they already said to go ahead, choose the one that makes the next decision easiest and state the assumption. Do not show a rejected direction again; after two rejected rounds ask which quality is missing.

A pinned style, era, font or palette wins over these heuristics. A product cited as a reference sets the quality bar, not the look, unless the user says so. "Calm" or "no hype" describes how the product behaves, not a dull page; use the full range of a requested style, and do not soften a chosen direction in later passes. Build the technique the idea names, not a still of it. For a targeted fix, keep the existing direction.

**From an approved mockup.** It is a contract. Match layout, scale, lettering, material and background; measure type size and weight and use the closest obtainable face. Copy its words exactly, except an obvious spelling error, which you fix and report, and add no rule, label or container it does not show. Painted, photographed or textured parts ship as images, never CSS, SVG or clip-path imitations or crops of the mockup, at 1.5 times display size or more; text and controls stay real. If you cannot make or obtain an image, leave a labelled gap of the right size and ask for the asset. Record where each image came from, check cut-outs on light and dark, and never present a generated image as a real photo or as evidence. Parts it does not show follow the same corners, lines and palette. Build and compare the first view before the rest, and hold it from 1280 to 1600 wide. Compare at the same size, region by region, and list each deviation with the access, content or user reason that forced it. Dropping an image is the user's decision. Once they accept the first view, do not change it.

## Direction in six lines

- **Product:** what it does and for whom.
- **Use:** where and how: one-handed on a train, all day at a desk, once a month at tax time. This sets density, target size and contrast.
- **Character:** two or three concrete words, such as "exact, calm, a little dry". Not clean, modern, sleek, minimal or premium.
- **Bright spot:** the one or two places that get colour and care, chosen from the content.
- **Signature:** one small detail only this product would have, used consistently.
- **First view:** what is there, how large, where the main action sits. If it reads as a mood, it is not decided yet.

## By surface

- **Persuade** (landing, pricing, event): the offer, proof and working action are clear within seconds. Show the product or place doing its job, and the main action in its working form, such as the search fields or open slots, not a link to it. Allow asymmetry, oversize type, illustration and texture when they carry identity. The first viewport is an argument, not a header. Carry the direction into navigation, buttons, inputs and links, alternate dense and quiet sections, and end on a real close.
- **Operate** (dashboard, admin, checkout): it must look like a sound product of its category at first glance. The theme contributes only type, palette, density and one signature move; never the layout, navigation or controls. Start with alignment, stable controls, states and density. Mark the current or next item inside its list instead of repeating it with the same buttons in a panel, keep it in view on a long list, and quiet what is already done. Look at the busiest real day, not only the sample rows. Statuses that mean different things must look different. Untouched, unsaved, saving, failed and done must be told apart at arm's length, across the whole row and not only by a small label, and a finished item's button goes quiet. On a phone keep progress, the next problem by name and the finishing action in a bar within thumb reach. Familiarity is a feature.
- **Read** (docs, articles): the frame carries identity; the reading column stays calm. The reader always knows where they are and what comes next. Design it with the hardest content: a code sample, a wide table. Keep about four or fewer siblings per level, with related links at the end.
- **Experience** (portfolio, gallery): the work leads and chrome recedes, one decision per screen.

Judge at thumbnail size for the focal point, at working size for the main action, and in greyscale for status and order. Try a long label, no image and one unavailable action. Demonstration data may be authored in full but must be labelled, with a list of what to replace; prices, customers, benchmarks and capabilities may not be invented. Use real or licensed images, one decisive picture before five mediocre ones. Search for the actual object, not its category, and check that every image loads. Do not fill a missing image with a gradient, glass or icon tile. Engraved or ink styles need line and hatching, not flat fills. No faked materials such as CSS bevels or stamped metal. Never use emblems of hate, supremacy or militarism as decoration; factual documentation is exempt. Leave no direction notes in comments, hidden elements or props.

**Example:** for "make a finance dashboard", first decide whether the goal is catching exceptions or exploring trends. With only a list of transfers, group by decision, align amounts and give a safe inspection path. Do not invent a chart, balance or growth rate.

## Work order

Trace one primary journey from intent to evidence of completion as a first-time visitor, a returning user in a hurry, and someone on a keyboard, screen reader or the largest text. Note what already works so it survives. Record links, fields, handlers, test IDs and routes before editing. Fix tokens, then shared components, then screens. On each screen finish one pass before the next:

1. **States and actions.** Distinguish loading, results, confirmed empty, failure, offline and uncertain. For each, decide what the user sees, can do and how to recover. Never offer a retry of a consequential action while its first outcome is unknown. Put warnings near decisions.
2. **Spacing and layout.** One primary focus per context, controls near their targets, aligned edges and figures.
3. **Colour and icons.** Roles with a job; one icon family.
4. **Copy.** The product's nouns: "Due this week", not "Overview". See [writing](writing.md). Copy comes before type, because headline length decides its size.
5. **Type.** Roles, measure, figures.
6. **Remove noise.** Decoration without a function goes. If the result is now anonymous, restore one meaningful original feature and compare the two.
7. **Data.** Units, range, scale, source and comparison period. Zero differs from missing. Keep values and chart type during a cleanup. Add a summary or table when needed.
8. **Motion.** Only after the rest holds still.
9. **Resilience.** Narrow and wide, long text, zoom, themes, focus, contrast, targets, keyboard, safe areas.

## Onboarding and empty states

Get people to the first moment that proves the product is worth their time; do not teach the whole product.

- Ask only for what is needed now and say why. Show progress, and never block the interface during a tour. Offer smart defaults, sample data or a template, and a visible skip. Return people to where they were. Give an honest time estimate.
- Introduce one to three ideas, each at its point of use. A tour, if the product really needs one, has three to seven steps on real controls, can be skipped and replayed, and teaches the task ("Create a project"), not the button. High stakes deserve a practice sandbox. Announce a new feature where it is used, dismissible. Keep help and shortcut hints at the point of use.
- **First use:** what will appear here, why it helps, one action. **Cleared:** a light touch. **No results:** change the query or clear filters. **No permission:** why, and how to get access. **Failed:** what happened and retry.
- Remember dismissals per account and version. Judge by time to first value, not by tour completion.

## Document or extract a design system

- Unless the project has its own format, write a root `DESIGN.md`: YAML tokens first (`colors`, `typography`, `rounded`, `spacing`, `components`), which win over prose, then the sections below.
- Record what the code uses, separately from what you propose: overview, colours, typography, layout, depth, shapes, components, do's and don'ts. Use the format's standard English headings: Overview, Colors, Typography, Layout, Elevation & Depth, Shapes, Components, Do's and Don'ts. Name colours by role or character, not by hue number. Never invent an unused token. Collect values from CSS variables, theme files and computed styles; keep the project's colour format and scale names; give breakpoints, component states and, where there are none, say "no shadows". Describe first, then the value: "gently curved (8px)". Omit empty sections and preserve ones you do not recognise. Keep component tokens to colour, type, radius, padding and size. Ask the user for the character, colour names and what to avoid. Before code exists write a labelled seed with open values marked and no components.
- Extract a component or token after three or more uses with the same intent. Two buttons that look alike but mean different things stay separate. An extracted component ships with its keyboard path, focus, states and a usage note.
- Plan names, variants and migration; replace all uses; delete the old copy; check visual and behavioural parity. Ask where the system should live if none exists. With an existing design document offer refresh, overwrite or merge.
- Classify drift before fixing it: missing token, one-off copy, conceptual mismatch or local defect.
- With the user's agreement keep a one-page project note: stack, platforms, top tasks, brand, accepted exceptions with reasons, off limits. Do not raise an accepted exception again.

## Self-check

1. Cover the logo. Could it belong to an unrelated product? What would someone remember an hour after seeing only the first view?
2. Would a competitor get this exact screen from the same request? If so, change one decision and name it.
3. Did the number of containers fall, and does each colour mean something?
4. Is there more of the user's real content than before, not less?
5. Is the top task's control in the same place or a better one, within one thumb or a few Tabs?
6. Do links, fields and handlers match the inventory?
7. If you can start a fresh reviewer, give it only the screenshots and one line about the product, and ask what looks generic. One look, one batch of fixes, one confirming look.
8. What did you not check?
