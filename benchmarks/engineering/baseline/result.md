## Notice

Exports have been delayed since 14:10 UTC. We’re investigating and don’t yet know whether any data was lost. We’ll update you at 15:00 UTC.

## Function

```python
def clean(xs):
    return [x for x in xs if x is not None]


assert clean(iter([3, None, 0, 1, 3])) == [3, 0, 1, 3]
assert clean([None, False, "", [], None]) == [False, "", []]
```

## Frame report

Median frame time fell from 18 ms to 16 ms, a 2 ms decrease. **No**, not every frame met the 60 FPS budget of 16.67 ms. Two of five took longer: 19 ms and 26 ms.

## HUD

Reserve a line below the existing edge gauge. At 20% oxygen or less, show **LOW OXYGEN** in bold white text on solid black. Keep it visible until oxygen reaches 25% to prevent flicker. Then show **OXYGEN RECOVERED** for two seconds and clear the line. A new warning takes priority.

**Test:** With sound muted and the display in grayscale, step oxygen through 21%, 20%, 24%, and 25%. Verify the line stays blank, shows the warning, holds it, then shows recovery and clears after two seconds. Confirm the center stays clear throughout.
