# Performance diagnosis

Define the symptom and boundary: input to visible feedback, navigation to useful content, or a frame in a repeatable scene. Never call performance healthy without profiling; from code alone write **Not profiled** and list leads. For games use [optimization](games-optimization.md). Contents: method, targets, web fixes, code leads, profilers, writing it up.

## Method

1. Pin device, build, dataset, cache state, viewport and tool. Use a release build and a mid-range device. Separate cold and warm runs.
2. Capture a baseline and a trace. Split waiting for I/O from computation, layout, paint, GPU work, decoding and memory pressure. Concurrent stages overlap; do not add them up.
3. Pick the largest supported contributor. Change one variable and keep a way back.
4. Repeat under matched conditions. Report samples, median and tail where the sample supports them, absolute difference before relative. With a zero baseline give only the absolute difference.
5. Check quality, memory, input, accessibility and recovery for regressions. If the change does not exceed the noise between two identical runs, remove it.

## Targets

| Measure | Good |
|---|---|
| Largest Contentful Paint | under 2.5s |
| Interaction to Next Paint | under 200ms |
| Cumulative Layout Shift | under 0.1 |
| Main-thread task | under 50ms |
| Frame | 16.7ms at 60 Hz, 8.3ms at 120 Hz |

The first three are judged at the 75th percentile of real visits; a lab run is a clue.

## Web fixes by cause

- **Slow first content:** server time, then the LCP element. Right-sized WebP or AVIF, not lazy-loaded, `fetchpriority="high"`; critical CSS early; fewer blocking scripts. Lazy-load only what is below the fold. Compress images to about 80 to 85% quality and serve static assets from a CDN.
- **Slow input:** break up long tasks, move heavy work to a worker, ship less JavaScript, split by route, delay third parties, avoid rendering what did not change.
- **Jumps:** width and height or `aspect-ratio`, reserved space for late content, matching fallback font metrics.
- **Jank:** batch layout reads before writes; animate transform and opacity; bound blur and shadow; `contain` on independent regions; no unused CSS; `content-visibility: auto` or virtualization for long pages.
- **Fonts:** two or three files, subset, preload only the critical one.
- **Network:** paginate, request needed fields, compress, cache with correct headers, remove waterfalls, prefetch the likely next page.
- **Growing memory:** listeners, timers, subscriptions and caches without an owner.

Compare fewer mounted rows against focus and findability, and smaller images against crop quality. Memoize only what a profile shows as repeated work.

## Leads visible in code

| Stack | Look for |
|---|---|
| Web | Images without dimensions; every image eager or the hero lazy; a large library for a small job; layout reads in scroll handlers; client code for content the server could render |
| React | Unstable props into memoized rows; context that changes for everyone; long lists without windowing |
| React Native | `.map` in a scroll view; `FlatList` without `keyExtractor` or stable `renderItem`; no `getItemLayout` on fixed rows; JS-driven or layout animation on every row |
| SwiftUI | Unstable identity (`id: \.self` on mutable values); work in `body` |
| Compose | `items` without `key`; unstable parameters; work during composition |
| Flutter | `ListView(children:)` for long lists; work in `build` |
| Any app | Full-size images decoded for thumbnails; synchronous storage or parsing on the main thread; network or database calls while a view is built; SDKs, fonts, remote config or analytics before the first frame; large PNGs where a vector would do |

Label these "suspected".

## Profilers

| Stack | Tool | Read |
|---|---|---|
| Web | DevTools Performance with CPU and network throttling, Lighthouse on a production build, field data | LCP, INP, CLS, long tasks |
| iOS | Instruments: Time Profiler, Hangs, SwiftUI | Hangs over 250ms, body updates |
| Android | Studio Profiler, Macrobenchmark, `dumpsys gfxinfo` | Janky frames, startup, recompositions |
| React Native | React DevTools profiler, Perf Monitor | JS and UI thread frame rate, commits |
| Flutter | DevTools in profile mode | Build and raster time over 16ms |
| Ionic, Capacitor | Safari Web Inspector or Chrome DevTools on the device WebView | Long tasks, shifts, scroll frame rate |

Simulators and debug builds are not evidence of speed.

## Write it up

State what was slow, for whom, the measured cause, the change, before and after under the same conditions, and the cost. Separate **measured**, **calculated** and **estimated**. If you could not measure, give the next experiment, not an invented gain.
