# Game recipes: complaint to starting values

Adapted from Gamedev. **Tested upstream** means its author built and looked at the scene in Godot 4.8 Forward+ or Unity 6000.6 HDRP, in metres; Make It Matter has not rerun them. **Starting point** means not tuned there: swing and jump are untested, and for the static room the bake ran but its values were not adjusted by eye. Tell the user when a value is a starting point. Pixel settings carry no label upstream. Set the values, capture from the fixed camera, change one at a time. If the scene already has a mood, borrow ratios, not colours. Check property names in the installed version. Contents: outdoors, sun rays, static room, changing room, prop, lake, forest, HDRP shadows, reload, swing, jump, pixels, 2D dusk.

## Flat outdoor scene (Godot, tested upstream)

| Setting | Value |
|---|---|
| Sun pitch, colour, energy | -28 to -36°, (1.0, 0.86, 0.62), 2.3 |
| Sky, ambient | HDRI 0.9; sky contribution 0.85, energy 1.15 |
| Tone map | ACES, exposure 0.92 |
| SSAO, SSIL, glow | 2.5, on, 0.35 |
| Depth fog | 0.007 in forest, 0.004 over water, sky affect 0.15 |
| Volumetric fog | 0.009 in forest, 0.004 over water, anisotropy 0.4 |
| Contrast, saturation | 1.06, 1.08 |

Too grey: halve both fogs before touching contrast. Still flat: bring the sun from the side of the main view.

## Low morning sun with rays (tested upstream)

| Setting | Godot 4 | Unity HDRP |
|---|---|---|
| Sun height, angular size | 11°, 0.55 | same |
| Colour, strength | (1.0, 0.86, 0.68), 3.0 | same colour, 9.4 lux, fixed exposure -1.25 |
| Sun energy in fog | 2.6 | volumetric dimmer 2.6 |
| Fog | density 0.0026, length 90 | mean free path 330, base 6, max height 60, depth 100 |
| Anisotropy | 0.55 | 0.55 |
| Tone map | AgX, exposure 1.45, contrast 1.08, saturation 1.12 | ACES, contrast 4, saturation 4 |
| AO | radius 0.8, intensity 2.2 | radius 1.2, intensity 1.2 |
| Contact shadow | no switch; shadow bias 0.02, normal bias 1.6 | length 0.12, distance 40 |

Strong sun in thin fog gives rays; dense fog gives a veil. Add shadow-only trunks out of view if nothing breaks the light.

## Static room (Godot, starting point)

| Setting | Value |
|---|---|
| LightmapGI | High, 3 bounces, directional, denoiser |
| Texel | 0.04m; 0.1 for a test bake |
| Sun | Dynamic mode, angular distance 0.5 |
| Fixed lamps | Static mode, size 0.05 or more |
| Fill lamps, SDFGI, SSIL | Off |
| ReflectionProbe | Room size, box projection, interior, update once, no ambient |
| SSAO | radius 0.5, intensity 1 to 1.5 |

Set exposure after the bake. Too dark: more bounces or a paler wall, never a new fill lamp. No graphics card for the bake: use Blender Cycles on the CPU (second UV set, diffuse without colour, indirect light plus direct with the sun hidden, multiplied by the albedo in the shader). Dense small props can take one light value per vertex instead of a map. Card present but the scripted bake cannot run: ask the user to press **Bake Lightmaps** on the LightmapGI node. Keep volumetric fog off unless rays are wanted, and raise exposure last. Whole room orange: desaturate wall and lamp before grading. Weak window: raise the sky energy of the bake.

## Changing room (Godot, tested upstream with one window and one lamp)

Sun 3.2, (1.0, 0.8, 0.55), shadow distance 20. Lamp 1.7, (1.0, 0.66, 0.34), range 4.5, size 0.05. Cool fill 1.0, (0.6, 0.72, 1.0), range 4, no shadow. Ambient colour (0.3, 0.34, 0.45) at 0.5. SDFGI cell 0.08, energy 1.2. SSAO radius 0.5, intensity 3.0. SSIL on. Volumetric fog 0.025, length 5. Glow 0.3, threshold 1.1. ACES, exposure 1.3. The warm lamp against cool fill does most of the work. Raise exposure before ambient.

## Plastic weapon or prop (Godot, tested upstream)

Reflections from a studio HDRI even with a dark background; ambient 0.6. Key spot 0.9m away, energy 2.6, size 0.06, **specular 0.12**. Small radii: SSAO 0.02, SSIL 0.1, shadow bias 0.01. Metal 0 or 1. Bring slide and frame to a similar dark albedo, about 0.22, before adding wear.

## Calm lake (tested upstream)

- **HDRP:** pool, ripple wind 1.2, chaos 0.9, smoothness 0.97 near and 0.93 far, scattering (0.010, 0.026, 0.020), refraction (0.10, 0.20, 0.16), absorption distance 1.6, ambient scattering 0.15, planar probe 1024 with atmospheric scattering off.
- **Own shader (Godot):** body (0.010, 0.022, 0.018), absorption per metre for red, green, blue (1.15, 0.62, 0.80), fresnel `0.02 + 0.98 * pow(1 - facing, 5)`, slowly scrolling normal layers at scales 0.055, 0.17, 0.61, first 3cm of depth faded at the shore.

## Forest too slow (Godot, tested upstream)

Went from 12.0M to 3.3M triangles and 10.1 to 7.5ms there: MultiMesh cells of about 9m (3m near and 12m far with several LODs); far tree mesh from 30m; no shadows from grass; plants end where fog hides them; sun shadows to 80m at most.

## Sun shadows too slow (Unity HDRP, tested upstream)

At 1600 by 900, went from 38.9 to 18.2ms there without visible loss: shadow resolution 4096 to 2048 per cascade; four cascades, 110m, splits 0.012, 0.10, 0.40; fog quality high to medium, with both denoising filters.

## Stiff reload (tested upstream)

Keys set a target pose, springs follow, impacts add velocity. Metres and degrees.

| Spring | Stiffness | Damping |
|---|---|---|
| Position | 1500 | 44 |
| Rotation | 1100 | 34 |
| Camera | 420 | 22 |

```text
velocity += ((target - value) * stiffness - velocity * damping) * dt
value    += velocity * dt
```

Heavier: lower stiffness, damping = 1.1 * sqrt(stiffness). Use small fixed steps or the feel changes with frame rate.

| Event | Position m/s | Rotation °/s | Camera °/s |
|---|---|---|---|
| Magazine seats | up 0.62 | pitch 230, roll 60 | pitch 26, roll 8 |
| Slide pulled | back 0.22 | pitch -70 | none |
| Slide stops | forward 0.5 | pitch -190, yaw 30 | pitch -22, yaw 6 |

Scale camera shake by 0.35. Slide forward in 45ms, accelerating. Breathing 0.8mm sideways and 1.4mm up at different rates. Whole reload about 2.8s.

## Weak axe or melee swing (starting point)

| Phase | Time | Motion |
|---|---|---|
| Answer | same frame, always under 100ms | Hands already pull back |
| Wind-up | 0.25 to 0.35s heavy, 0.10 to 0.15s light | Slow at the end, head comes last |
| Strike | 0.12 to 0.16s | Accelerates into the hit |
| Hit | one frame | Damage, sound, chips and kick on one event |
| Recovery | 0.35 to 0.50s | Past rest and back; buffer input in the second half |

A miss has no hit stop, no camera kick and a longer follow-through. At the hit add a spring impulse against the swing. The upper hand slides down the handle during the strike. A blade stuck in wood for 0.3s, then a short pull with its own sound, is for chopping, never combat. Turn around shoulder and lower hand.

## Floaty jump, weak hits (starting point)

- Falling gravity 1.5 to 2 times rising; halve upward speed on early release.
- Coyote time 80 to 120ms; jump buffer 100 to 150ms.
- Hit stop 40 to 60ms light, 80 to 120ms heavy, for attacker and target, not the interface.
- Shake 100 to 200ms falling to zero, with a switch.

## Blurry pixel art

- **Godot 4:** `rendering/textures/canvas_textures/default_texture_filter` Nearest, stretch mode `viewport`, scale mode `integer`, base 320 by 180 or 640 by 360.
- **Unity:** Point filter, no compression, no mipmaps, one Pixels Per Unit, Pixel Perfect Camera at the same base.
- 320 by 180 scales by whole numbers to 720p, 1080p and 4K.

## Flat 2D dusk (tested upstream at 320 by 180)

Sky bands with a dithered line between: (38, 30, 74), (66, 42, 98), (112, 58, 112), (176, 82, 110), (228, 124, 98), (248, 180, 112). Ridges far to near: (146, 84, 122), (98, 62, 108), (56, 44, 82). Foreground (14, 12, 28). Glow as flat circles of radius 24, 15 and 8 at alpha 0.05, 0.08 and 0.14. Contact shadow two pixels high at alpha 0.35. Platforms get one light pixel on top and one dark pixel at the sides and bottom.
