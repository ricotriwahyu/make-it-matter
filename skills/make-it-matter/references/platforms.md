# iOS, Android, web, adaptation and languages

Read the parts for what the product ships to. Share the brand across platforms, not every control. Contents: iOS, Android, translation, stacks, web, adapting, right to left, internationalization, capture commands.

## iOS and iPadOS

Would someone with ten years of iPhone use trust this, or stop at a control that is almost right?

- **Structure:** tab bar for two to five places, never actions. Navigation stack to drill in, large titles at the top level. Sheet for a short task, with detents; full-screen cover only for immersion, with Cancel and Done. Edge swipe back always works, and swipe-to-dismiss unless data would be lost. A Material app on iPhone still owes safe areas, edge swipe and Reduce Motion.
- **Insets:** nothing tappable under the Dynamic Island, home indicator, rounded corners or keyboard.
- **Controls:** system switch, picker, segmented control, menu, context menu, swipe action and confirmation dialog. Settings go in an inset grouped list. SF Symbols, no web icon set.
- **Type and colour:** text styles with Dynamic Type, 11pt floor, semantic colours, one tint for interaction. Design and test dark mode. Brand face for display moments, scaled with `relativeTo:`.
- **Targets:** 44 by 44pt with space between.
- **Motion:** system transitions; Reduce Motion becomes a crossfade. Haptics for confirmation and selection only.

## Android

Would a long-time Android user trust this, or see an iPhone app in a costume?

- **Structure:** navigation bar for three to five destinations on compact width, rail or drawer when expanded. Top app bar for the screen's context. System Back always works and predictive back previews its target; intercept only to protect real data, with `BackHandler` or `OnBackPressedCallback`.
- **Insets:** edge to edge with status, navigation, cutout and IME insets (`WindowInsets.safeDrawing`, `imePadding()`).
- **Controls:** Material 3 buttons, chips, switches, bottom sheets. One FAB for one primary action. Snackbar for transient feedback, with Undo; dialog only for a decision that must interrupt.
- **Type and colour:** type scale in `sp`, colour roles, tonal elevation, designed dark theme.
- **Targets:** 48 by 48dp with 8dp between.
- **Motion:** container transform, shared axis, fade through; honour Remove animations. Haptics for confirmations and long presses only.

## Translate, do not transplant

| iOS | Android |
|---|---|
| Tab bar | Navigation bar, rail or drawer |
| Edge swipe, back chevron | Predictive Back |
| Action sheet | Bottom sheet or dialog |
| Segmented control, system picker | Segmented button or chips, Material picker |
| SF Symbols, Dynamic Type | Material Symbols, `sp` |
| Materials and semantic colour | Colour roles, tonal surfaces |

From web to native: replace the navigation model, HTML-shaped controls, hover and pixel type. Signs of a website in a phone: hamburger for main destinations, hero, footer, breadcrumbs, centred modals, hand-built back buttons.

## Stack building blocks

| Stack | Navigation | Lists | Sheets and details | Common tell |
|---|---|---|---|---|
| SwiftUI | `NavigationStack`, `TabView` | `List`, `.refreshable`, `.swipeActions` | `.sheet` + `.presentationDetents`, `ContentUnavailableView`, `.sensoryFeedback` | A rounded card behind each row |
| UIKit | `UINavigationController`, `UITabBarController` | `UICollectionView` lists | `UISheetPresentationController`, `preferredFont` | Fixed fonts |
| Compose | `Scaffold`, `NavigationBar`, `NavigationSuiteScaffold` | `LazyColumn` with `key`, `PullToRefreshBox` | `ModalBottomSheet` | `Purple40` theme |
| React Native, Expo | Native stack and tabs | `FlatList`, FlashList | `formSheet`, `Pressable`, safe-area context, `expo-haptics` | `Alert.alert` for everything; double safe-area padding; `TouchableOpacity` as the only pressed state; starter components |
| Flutter | `NavigationBar`, `CupertinoTabBar` | `ListView.builder` | `showModalBottomSheet`, `.adaptive`, `SafeArea`, `PopScope` | `Colors.deepPurple`, `WillPopScope`, clamped text scale |
| Ionic, Capacitor | `ion-tabs`, router | `ion-list`, virtual scroll | `ion-modal` breakpoints, platform `mode` | One `mode` forced everywhere; missing `viewport-fit=cover` |
| NativeScript | `page-router-outlet`, native tabs | Native virtualized list | Native modal | Web hover styles |
| Angular Native | As React Native, through the project's Angular components | Virtualized list | Native sheet | Web hover styles |

Check names against the installed version; these APIs change. Do not ship preview data as the empty state. On phones order fields as people think, submit from the keyboard, dismiss it by tap or scroll, and offer pull to refresh where freshness matters.

## Web

- **Real controls:** `<button>` acts, `<a href>` navigates, `<dialog>` with `showModal()`, `popover`, `<details>`, `<select>`, typed inputs, before custom versions.
- **URLs mean something:** Back returns to the previous view; shareable filters, tabs, search and pages live in the URL; open in new tab works.
- **Zoom stays on.** No page-wide `touch-action`, and no `preventDefault()` on `gesturestart`, that blocks pinch.
- **Widths:** no horizontal scroll at 320 to 375; capped and centred at 1920. Break where the content breaks, often near 640, 768 and 1024, from the small layout up with `min-width`.
- **Input, not size:** `(pointer: coarse)` gets bigger targets; `(hover: hover)` gates hover. Nothing works only on hover.
- **Safe areas:** `viewport-fit=cover` with `env(safe-area-inset-*)`.
- **Images:** `srcset` and `sizes` for resolution, `<picture>` for a different crop, width and height always. An image hidden with `display: none` can still download.
- **Browsers:** test Safari, Chrome and Firefox where shipped. Chromium emulation is not evidence for iOS Safari; name the engine used.
- **Theme:** custom properties, `color-scheme`, `prefers-color-scheme`.

## Adapting to another context

Ask what the source assumed (large screen, mouse, fast network) and what breaks. Never hide core functionality on the small version, and keep one information structure across sizes.

- **To phone:** one column, primary content first, thumb reach, sheets instead of dropdowns, less typing. Tables become labelled rows or scroll inside their own region with a visible cue.
- **To tablet:** restructure, do not stretch: list plus detail, sidebar or rail, popovers. Drive it from size classes, never device names; Split View can hand a tablet a phone-width window.
- **To desktop:** persistent navigation, several panes, shortcuts, multi-select, a capped width.
- **Foldable and landscape:** test folded, open and tabletop. Lock orientation only if the task demands it.
- **Print:** remove navigation, expand links and hidden sections, page numbers and date, sensible breaks, no dependence on colour.
- **Email:** 600px, one column, inline CSS, table layout, button-sized links, no hover.
- **Gestures:** tap, drag to completion, scroll across the control, lift outside, add a second finger, then try again.

## Right to left

- Set `dir="rtl"` and `lang` at the root from the chosen language. `text-align: right` alone is not support. On native use the platform's layout direction: `LocalLayoutDirection`, `Directionality`, `I18nManager`; SwiftUI and UIKit follow the language.
- Use logical sides for margin, padding, position, borders and corner radii: `margin-inline-start`, `inset-inline-end`, `text-align: start`, Tailwind `ms-4 pe-2 text-start`, `.leading`, `EdgeInsetsDirectional`, Compose `start`. Leave `left: 50%` with `translateX(-50%)` alone; it works both ways. Use `:dir(rtl)` for exceptions. An override must also clear the opposite side.
- **Mirror** back and forward arrows, chevrons, progress, sliders, sidebar side. **Keep** media controls, clocks, checkmarks, logos, photographs and usually time axes. Take mirrored pen and send icons from the platform set.
- Arabic script: letter spacing 0, no italics or capitals, a family drawn for the script, line height 1.6 to 1.8 for body and 1.3 to 1.4 for headings; do not shrink it to match Latin. Use the script's own punctuation (`،` `؟`). Set religious or quoted text plainly and exactly.
- Isolate mixed text with `<bdi>`; keep `+12%`, codes, phone numbers, email, URL and card fields left to right. One digit system per screen.
- Walk the main task from the right, including focus order and the back gesture. Capture each changed screen in both directions and look for anything that stayed on the left.

## Internationalization

- Leave 30 to 40% room; no fixed-width text. Test the longest language and a script with different height.
- Format dates, numbers, currency and lists with `Intl` and the locale. Use the library's plural rules, never an appended "s". Respect the calendar people use.
- Turkish and Azerbaijani casing needs `lang` and `toLocaleUpperCase('tr')`; never re-case identifiers.
- Preserve the zero-width non-joiner in Persian and Kurdish. Treat Arabic and Persian forms of yeh and kaf as equal in search, but store what was typed.
- Test names with accents, emoji, CJK and one character.

## Capture commands

Read the current value first and restore it afterwards. Run them only on a test device you may change. With several attached, name one: the simulator UDID or `adb -s <serial>`.

```text
iOS      xcrun simctl io booted screenshot out.png
         xcrun simctl ui booted appearance dark
         xcrun simctl ui booted content_size accessibility-extra-extra-extra-large   (reset: large)
Android  adb exec-out screencap -p > out.png
         adb shell cmd uimode night yes
         adb shell settings get system font_scale ; adb shell settings put system font_scale 2.0
Web      Playwright: viewport 375/768/1280/1920, colorScheme 'dark', reducedMotion 'reduce'
```

Simulators, emulators and resized browsers show layout. Gestures, haptics, refresh rate and speed need hardware. Say which one produced the evidence.
