## Notice

We’re investigating export delays since 14:10 UTC. We don’t know whether any data was lost. We’ll provide the next update at 15:00 UTC.

## Function

```python
def clean(xs):
    return [x for x in xs if x is not None]


assert clean([0, None, 2, 0, None]) == [0, 2, 0]
assert clean(x for x in [None, 0, 1, 0]) == [0, 1, 0]
```

## Frame report

Before median: **18 ms**. After median: **16 ms**. Absolute change: **2 ms lower**. No, every post-change frame does not meet 60 FPS: the 16.67 ms budget is exceeded by the 19 ms and 26 ms frames. Calculated from five matched samples; runtime measurement was not performed.

## HUD

When oxygen crosses the existing low threshold, add a persistent, high-contrast `LOW OXYGEN` label and warning icon directly beside the visible oxygen gauge. Keep the center clear, use the label and icon without relying on color or sound, and announce the state once through the HUD’s status announcement. When oxygen rises above the recovery threshold, announce `OXYGEN STABLE`, show that state for two seconds, then return to the normal gauge state. Test with sound off: trigger both thresholds, verify the label, icon, announcement, center clearance, and recovery transition; repeat with reduced motion enabled to verify no animated cue is required.
