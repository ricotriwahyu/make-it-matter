# Performance diagnosis

Define the symptom and measurement boundary: input to visible feedback, navigation to useful content, or a frame in a repeatable scene. Pin device, build, dataset, cache state, viewport and instrumentation. Separate cold and warm runs. Record counts and units.

1. Capture a baseline and a trace if available. Split waiting for I/O from computation, layout, paint, GPU work, decoding and memory pressure. Concurrent stages may overlap: do not sum them as independent wall time.
2. Pick the largest supported contributor. Change one variable; keep a rollback path. For a list, compare fewer mounted rows against focus and findability. For imagery, compare smaller assets against crop quality. For a game, compare render scale against readable cues.
3. Repeat under matched conditions. Show raw samples or a reproducible summary, median and tail where the sample supports them. Report absolute differences before relative ones. With a zero baseline, report only the absolute difference. Separate estimates from observed measurements.
4. Check regressions in quality, memory, input, accessibility and recovery. When measurements are unavailable, provide the next experiment, not an invented gain.
