# Named style systems

Use when the user names a style or asks for one. A style supplies tokens and component rules. Content, brand colour, nouns, bright spot and signature still come from the product. With an unknown or missing name, show this table and ask.

| Style | Also called | For | Not for |
|---|---|---|---|
| `monochrome` | mono, black and white, vercel | Tools used all day | Playful or multi-colour brands |
| `editorial` | serif, magazine, reading | Articles, recipes, docs, portfolios, restaurants | Dense dashboards |
| `ios-native` | iOS, HIG, Apple, Cupertino | iPhone and iPad apps | Websites, Android |
| `material-you` | Material 3, M3 | Android; web already on Material | iOS |

## Applying one

1. Check the platform. On a cross-platform app ask whether the other platform gets its own style; if one look is wanted on both, each keeps its own navigation and back behaviour. If iOS is requested for a website, offer monochrome or editorial.
2. List the tokens and files that will change, and the screens outside scope that will look different. Wait for a yes. A requested style applies even to a screen that is healthy. Ask before replacing a style the project recorded, and record the new one.
3. Tokens first, then shared components, then the scoped screens. Fix task and truth problems before the new look.
4. Keep the brand colour as accent or seed, plus logo and brand typeface. If it fails contrast in one role, keep the hue and adjust lightness for that role only. With no brand colour, ask; never ship the sample values as a brand.
5. Contrast, targets, text scaling, focus and states hold in every style. New fonts and packages need approval.

## Monochrome

Neutral ramp plus one accent on the primary action, selection, focus and links.

| Role | Light | Dark |
|---|---|---|
| Page | `#FFFFFF` | `#0A0A0A` |
| Menus, popovers, sheets | `#FFFFFF` with a hairline | `#171717` |
| Text | `#0A0A0A` | `#EDEDED` |
| Secondary | `#525252` | `#A3A3A3` |
| Placeholder, disabled | `#737373` | `#8F8F8F` |
| Hairline | `#E5E5E5` | `#262626` |

- Regular and semibold only. Web app: 14px body, 13px secondary, 20 and 24px titles, 36 to 40px rows, 16px inputs on touch. Phones keep platform sizes and targets.
- One radius of 6 or 8px. Hairlines and space, no shadow except on things that float.
- Red, amber and green only for real status, always with a word. A tool with no problems shows none.
- Tabular, right-aligned figures; monospace for IDs and shortcuts. Pills only for status. Shortcuts for the top tasks on the web. Real tables with sticky headers.
- Avoid: a card per group, muted text under every title, a badge on every row, dark mode as flipped greys.
- **Check:** every non-grey pixel is the accent, a status or content. Cover the logo; this style sits closest to the generated default.

## Editorial

Serif headlines, a real scale, a comfortable measure, almost no chrome.

| Role | Light | Dark |
|---|---|---|
| Page | `#FBFAF7` or white | `#151412` |
| Text | `#1C1B19` | `#E8E4DD` |
| Secondary | `#5C5853` | `#A39E96` |

- Accent on links, the one primary action and the bright spot. 1px rules, square or nearly square corners, no shadows, nothing under 16px.
- Body 18 to 20px on the web, about 65 characters, line height 1.5 to 1.6; headlines 1.1 to 1.2, steps of 1.25 to 1.33.
- Brand serif, else the platform's: `ui-serif, Georgia, serif`; `.fontDesign(.serif)`; `FontFamily.Serif`. A web font needs approval.
- Lists show headline, one line and date, divided by rules or space. Captions say what the image shows. Bylines, dates and sources in secondary text, sentence case. Links are underlined in body text.
- Use `<article>`, `<figure>`, `<figcaption>`, `<time>`. Hold the measure on tablets and wide screens.
- Avoid: cards with shadows, tracked capitals over headlines, drop caps, paper textures, invented bylines or quotes, sections fading in.
- **Check:** characters per line at 1280 and 1920, 200% zoom, and the page with the serif blocked.

## iOS native

- Brand colour is the tint, on interactive elements and the selected tab only. Provide separate light and dark values if it fails contrast.
- Semantic colours: `label`, `secondaryLabel`, `systemBackground`, `systemGroupedBackground`, `separator`. Destructive through the role.
- Dynamic Type at the default size: Large Title 34, Title 28/22/20, Headline 17 semibold, Body 17, Callout 16, Subheadline 15, Footnote 13, Caption 12/11.
- System containers set their own radius; custom ones use continuous corners. Materials and glass belong to bars and sheets, never behind content.
- `List` inset grouped for settings, large titles at top level, SF Symbols at text weight, swipe actions for repeated row actions, detented sheets for side tasks.
- Avoid: custom tab bars, back buttons and switches; a card behind each row; web or Material icons; fixed sizes.
- **Check:** largest text on an SE-size phone, Increase Contrast, edge swipe back, VoiceOver order.

## Material You

- Brand colour is the seed; generate the scheme with Material Theme Builder or `ColorScheme.fromSeed`, never by hand. Wallpaper colour replaces the brand, so ask first and keep a static fallback.
- Components read roles: `primary` for the one filled action, `primaryContainer` for the FAB, `secondaryContainer` for tonal buttons and the active nav indicator, `surfaceContainer*` for depth, `outline`, `error`.
- Type in sp (line height): Display 57 (64), 45 (52), 36 (44); Headline 32 (40), 28 (36), 24 (32); Title 22 (28), 16 (24), 14 (20); Body 16 (24), 14 (20), 12 (16); Label 14 (20), 12 (16), 11 (16). Weight 500 on Title medium and small and all Labels. A brand face on Display and Headline only.
- Shape: 4dp on the top corners of fields, 8 chips, 12 cards, 16 FAB, 28 dialogs and the top corners of sheets, full buttons. A 4dp grid with 16dp margins on phones, 24 on larger windows.
- Depth by surface tone; shadow only for what floats. The top bar changes tone on scroll. Material Symbols in one style, filled when selected.
- Avoid: a card per row, large `primary` backgrounds, two FABs, iOS switches or chevrons, template purple.
- **Check:** font scale 2.0, dark, dynamic colour on and off, predictive back, no raw hex outside the theme.
