# Game graphics, worlds and objects

Search the bold terms with the engine's name and check settings in the installed version. Contents: symptoms, light, baked or live, materials, shapes and nature, water, people, post, dressing, objects, weapons and hands, 2D, art direction, worlds, levels, hard eye.

## Symptom to technique

| Looks | Usual cause | First try |
|---|---|---|
| Blocky | Hard 90° edges | **Bevel** with **weighted normals**, trims, real parts, broken silhouette |
| Plastic | Even roughness, wrong metalness | **Roughness variation**, **detail normals**, correct **PBR** values |
| Flat | One ambient colour, no contact | **Bounced light**, **GTAO**, **contact shadows**, fewer fill lamps |
| Repeated | Tiling | **Macro variation**, **hex tiling**, **decals**, height-blended second material |
| Stretched | Bad UVs | **Triplanar mapping**, constant **texel density** |
| Floating | No contact | Snap by raycast, sink a few centimetres, dirt or grass at the foot |
| Empty | No story | Dressing in three sizes |
| Cheap | Default sky and material, even light, mixed styles, effects on weak basics | One art sheet, a real **key light**, fewer effects, props grouped with a reason |
| Crawling | Thin geometry, sharp specular | **LOD**, **specular anti-aliasing**, mipmaps, temporal anti-aliasing |

## Light

- Physically based units. One key light per view, a warm and a cool side, dark corners allowed. A bright area needs a visible source; an emissive surface needs a real light beside it.
- Shadows: **PCF** is cheap, **PCSS** softens with distance, cascades for the sun. Tune depth and normal bias per light: too low stripes, too high detaches. Give the sun an angular size near 0.5° and held objects a first cascade of 1 to 2m.
- A held object needs contact shadows to sit in the hand. **Light cookies** give torches and windows a pattern, **IES profiles** give lamps a real spread, flames flicker slightly.
- Ambient occlusion darkens ambient light only; half size outdoors, full size indoors if edges show teeth.
- **Sun rays** need thin fog, a low sun from the side or front and blockers with gaps. Fog alone is a grey veil. Add soft **light shaft cards** if the fog grid is coarse.
- Night reads through cool ambient, rim light and silhouettes, not exposure. Limit the range and speed of automatic exposure.
- **Reflection probes** with box projection in rooms, **probes** for moving things.

## Baked or live

Ask first: does the light or the room change while playing? A bake is not the cheap look; for a fixed room it is usually better and faster. If the project does not say, search the code for a day cycle, light switches and destruction; if there are none, treat the light as fixed and say so.

| Scene | Bounced light |
|---|---|
| Fixed room, corridor, menu | Baked at every graphics level |
| Fixed room, one lamp switches | Baked; first try that lamp live and left out of the bake; one map per state only if its bounce is missed |
| Fixed level, moving people | Baked plus probes |
| Day cycle, destruction, player-built or generated while playing | Live: SDFGI, VoxelGI, Lumen, ray traced |
| Large open land | Live or probes; bake interiors |

1. Give each fixed mesh a **second UV set** without overlap; mark it static; leave out glass, leaves and moving things.
2. Sun direct light live with baked bounce; fixed lamps fully baked with a real size. Moving things cast no shadow from a baked lamp, so keep direct light live on the one or two lamps where that shows.
3. Remove fill lamps, high ambient and screen-space bounce, or they count twice.
4. One reflection probe per room. Quick low-quality bake first: look for leaks, seams and dark spots.
5. White dots on thin edges: replace MSAA with a temporal or supersampling method and widen the UV2 gaps. Draw cloth, lamp shades and leaves two-sided and count the light that comes through. Do not let the denoiser smear one UV island into the next.
6. Bake again after every change to a wall, lamp or colour. Report bake time and map size, and say for each compared picture whether it is baked or live.

## Materials

- Albedo without baked shadow; metal 0 or 1 except dirt and rust; roughness carries character; little specular on dry matter and wood; grain along the longer side; normal and AO from the same source.
- Layers: base, dirt in cavities, wear on edges (**curvature mask**), dust on top (**world-up mask**), damp below. Wetness means darker and smoother in low places, only on materials that hold water.
- **Subsurface** for skin, leaves, wax; **anisotropy** for hair and brushed metal; **clear coat**, **sheen** for wool and velvet; glass with refraction, fresnel and dirty edges, never plain grey alpha. Displacement for near ground. **Parallax occlusion** fails at silhouettes, so give edges real geometry. **Trim sheets** and atlases serve many small parts with one material.

## Shapes, nature and water

- Bevel what a hand could touch. Real thickness for doors, boards and cloth. Silhouette first. A **modular kit** needs variants: turn, scale slightly and break the repetition at eye height.
- Procedural rules use a fixed seed, weights and exceptions; new decoration gets its own random stream so older placement stays.
- Terrain: **erosion**, **splat maps** by slope and height, worn paths, stones at the foot of slopes. Undergrowth in clusters with **Poisson disk** and density maps, bushes at trunks and walls, none on paths, roads or indoors.
- Trees: tapering branches, leaf cards cut to the outline, alpha test with coverage-preserving mipmaps and alpha-to-coverage, outward normals, translucency, wind, **impostors** far away.
- Scanned trees with millions of needle triangles are not usable as they are: replace twigs with cards cut from the scan's own texture, two crossed near, one far, fewer and larger with distance. Single huge cards at the skyline look like feathers: there, keep more and smaller ones.
- Distance has layers with less contrast and more blue.
- Water lies in a bed and follows its slope: **flow map**, two normal layers, **depth fade**, shore foam, fresnel, reflection. A calm lake is darker than expected; its blue comes from the reflection; too blue usually means the sky is reflected twice. Rain falls near the camera and only under open sky, wets surfaces, ripples water only while it rains, and has matching sound.

## People

Skin with subsurface, a highlight and dark contact line in the eyes, slight asymmetry, blinking and eye darts. Foot IK, look-at with limits and delay, breathing, no snapping when a conversation starts. Cloth patterns follow the body. Vary age, build, hair, posture and wear, not only shirt colour.

## Post-processing

Last and small: neutral or ACES tone mapping, one colour grade per place, bloom with a high threshold, light vignette and grain, motion blur with a switch, short depth of field in cutscenes. Chromatic aberration and lens dirt only as an event. Bloom, grain and fog over flat materials look worse.

## Dressing

Ask who lives here, what they did an hour ago, and what time and weather did. Use anchors (stove), helpers (tools) and traces (crumbs, stains, cables). Group with overlap and leave quiet areas. Look at several reference photographs first and use objects of that country and period. Block no path, door swing or usable thing.

## Objects and references

- **Licences:** use CC0, CC BY with credit, OFL fonts or bought files. Never take any asset from another game.
- **Realistic props:** take a scanned CC0 model first (Poly Haven, ambientCG) and build walls, floors, windows, curtains and cables by code. **Stylized, voxel or pixel games:** never mix scans in.
- Measure each scan: metres, front, origin, triangles. Use one texture density: 2k near, 1k elsewhere. Reduce or LOD a small prop above about 20,000 triangles. Unite the scans with palette, wear and light: tint what you have before adding more. Record source and licence.
- From a picture, write down proportions, three main shapes, sharp and round edges, materials and light. Build large to small and compare side by side at the same angle. Openverse and museum open-access collections are good sources. Reference pictures are not assets; omit real logos and serial numbers.
- **Hard surface:** trace the side profile, extrude, chamfer, then panel lines, screws and wear where parts rub or are touched. Two or three clearly different materials; wear changes colour and roughness, hardly height. Metal needs something to reflect; a lamp near the mirror angle turns steel into a white patch, so move the lamp. Visible scratches are smoother than the surface, micro scratches rougher.
- **Weapons:** recognizable from the player's view within a second; reshape a source model that people cannot name. Slide, magazine, trigger and hammer are separate parts with real pivots. Brushed steel: metal 1 with directional roughness; coated frame: dark and rough; polymer: metal 0. Put markings in the normal map, with invented text. Outdoors use a local reflection probe, or metal turns sky blue.
- **Hands:** prefer a rigged hand with a suitable licence, such as the CC0 MakeHuman base, subdivided and pushed out about 1mm for a glove with seams and low wrinkles. Solve natural grips by contact against the object. Pads and palm touch, no point lies inside the object, and joint angles stay within human limits. All points of one ring at the wrist share the same skin weight, or the cuff tears. Sleeves continue past the elbow. Hands by code need one joined skin, never loose capsules; gloves hide most faults.

## 2D and pixel art

| Looks | Cause | First try |
|---|---|---|
| Blurry | Bilinear filter, mipmaps, compression | **Nearest filter**, none of the others |
| Shimmering | Fractional scale | **Integer scaling**, **pixel perfect camera**, one pixel size |
| Flat | Same contrast everywhere | **Parallax**, atmospheric layers, dark foreground frame |
| Hard to read | Actor and background share value | Value separation, rim or outline, quieter background |
| Repeated | One tile | Weighted variants, **autotiling**, decals |
| Halo at edges | Alpha bleeding | **Premultiplied alpha**, colour padding, atlas extrude |
| Mixed | Assets from several sources | One palette, light direction, outline rule and texel size |

Fix base resolution and palette first. Shift shadows cool and lights warm; avoid pillow shading and jagged lines, outline selectively. Use 2D lights with normal maps where volume matters and an ambient tint per place. Rotation breaks the grid: draw the angles or render small and scale the whole picture. Use uneven frame timing, smear frames and a camera with look-ahead and dead zone that snaps to pixels after smoothing. Parallax layers snap too, repeat over the level, and move at rates that give even steps at the running speed. Painted art: 9-slice panels, skeletal animation for large characters, mesh deformation for cloth and hair; author at the largest target size with mipmaps. Sort by Y in top-down views. Stop the camera at level edges. Give sprites a contact shadow, dust on landing and idle life. Check 1x and the largest window, standing and in slow scroll, and odd resolutions with bars instead of stretching.

## Art direction

One sheet: palette, shape language (round friendly, square solid, triangular danger), texel density, wear, light mood, fonts, and pictures of what is not wanted. Note on each reference picture why it is there. SDF text stays sharp when scaled. One palette per place. Value before hue; strong colour only where the eye should go. Check a thumbnail at 200px, greyscale, and the scene without HUD. Compose with a focal point, leading lines, framing, foreground to background and a scale reference.

## Worlds

| Kind | Core | Largest risk |
|---|---|---|
| Open world | Heightmap, streaming, biomes, HLOD, floating origin | Empty land, memory |
| FPS level | Blockout, lanes, cover spacing, sight lines, spawn logic | Bad flow behind good looks |
| Voxel | Chunks, greedy meshing, 3D noise, palette compression, flood-fill light | Rebuild stutter |
| Roguelike | BSP rooms, wave function collapse, room graph, seeds | Rooms that feel equal |
| Island | Radial falloff, erosion, resource spread | Walking without goals |
| City | Road graph or L-system streets, lots, facade grammar, interior mapping | Draw calls |
| Interior | Modular rooms, portals, dressing | Wrong scale |
| Planet | Cube sphere, quadtree LOD, origin shift | Precision |

Finish one screenshot-sized piece at final quality, then widen: shape (**fBm**, **domain warping**, **ridged noise**), erosion and rivers that run downhill, roads that follow the land, biomes from height, slope, moisture and temperature with blended borders, landmarks and paths, scatter, life (wind, animals, weather, day and night, sound beds), budget. Keep one visible goal from every viewpoint. The same seed gives the same world. Walk it without a map, looking for chunk seams, floating plants, traps without exit, repeated rocks and pop-in, and measure while moving fast.

## Graphics levels at 1080p

Starting points; correct them by measurement. Use **high** when none is named, and say so. Read the machine first. Build at the chosen level, then derive the others. Every level keeps layout, mood and readable clues; low is a designed look. Where live bounce is off, a bake, probes or a designed ambient colour takes its place, or the room turns black: look at the low picture.

| | Low | Mid | High | Extreme |
|---|---|---|---|---|
| Target | Integrated or old GPU | 6 GB card | 8 GB card | Newest cards, or photo mode |
| Frame | 16.7 to 33ms | 16.7ms | 16.7ms | 16.7ms with upscaling |
| Triangles drawn | under 1M | 1 to 3M | 3 to 8M | 8M+ with virtual geometry or strict LOD |
| Textures | 512 to 1k | 1k | 2k | 4k near, 2k far |
| Fixed room | Baked, small map | Baked, reflection probe | Baked, fine map, probes | Baked, finest map, ray traced reflections |
| Changing light | Ambient probes | Probes | SDFGI, Lumen, screen space | Ray or path traced |
| Sun shadow | 1 cascade, 1024, hard | 2, 2048, small filter | 4, 4096, soft | 4+, 8192, contact hardening or ray traced |
| AO | None or baked | Half size | GTAO | Ray traced or full GTAO |
| Reflections | One probe | Probes | Screen space plus probes | Ray traced or planar, full size |
| Fog | Distance | Height | Volumetric | Volumetric, high resolution, all lights |
| Plant density | 30%, short range | 65% | 100% | 150%, long range, wind on all |
| Materials | Albedo, normal | Adds roughness, AO | Adds detail maps, parallax, wetness | Adds layers, subsurface, clear coat, displacement |
| Anti-aliasing | FXAA | MSAA 2x or TAA | TAA, upscaler, or MSAA 2x with FXAA | DLAA, native or supersampling |
| Post | Tone map | Adds bloom, grading | Adds depth of field, motion blur option | Adds physical camera, lens effects as events |

Shadow sizes are for all cascades together; some engines ask per cascade, where 2048 with four cascades equals the 4096 column. Triangle budgets: weapon and hands 30 to 100k, main character 50 to 150k, prop 1 to 10k, background under 1k. LOD0 carries bevels, screws and stitching; LOD1 is about half, LOD2 a quarter, then an impostor or nothing; switch when the error is below a pixel, with a fade or dither.

For extreme, look up path tracing, ReSTIR, ray reconstruction, virtual geometry, strand hair, layered materials, froxel volumetrics, FFT ocean, subsurface profiles, facial capture, wrinkle maps, physical camera units and HDR output. None of it repairs weak composition, light, scale or roughness. Neural rendering can make faces uncanny.

## Hard eye

Look at the whole picture, then at full pixel size at hands, held object, far edge and the end of each view. Capture from eye height: each room from its doors, each path both ways, by day and night, near a wall, under a lamp and with the torch. Also look for mirrored text, missing back faces, two suns and shadow stripes. One yes means work is left.

| Fault | First fix |
|---|---|
| Orange cast: paper or a ceiling reads much higher in red than in blue | Paler wall and lamp; neutral daylight |
| Crushed colour: wood glows red, no grain left | Less saturation in the texture tint, not in the grading |
| Blown sun patch, floor pattern gone inside it | Less sun or exposure, more sky light |
| Black holes under tables | More bounce or paler walls, no fill lamp |
| Wrong scale | Door 2.0 to 2.1m, table 0.72 to 0.78, seat 0.42 to 0.48, sideboard 0.75 to 0.9, books 0.18 to 0.30, ceiling 2.4 to 2.9 |
| Wrong material for the place | Check what the texture is a photo of; give each thing its own |
| Visible tile, plastic wood | Second texture, turn and offset; a real roughness map |
| Floating or sunk furniture | Set it on the surface; look from floor height |
| Wood or cloth turned black | Metal set to 0; check that metalness reads the right texture channel |
| Bright lines at wall joints | Thick blockers behind walls |
| Everything too neat | Turned chair, leaning books, a cup, a cable |
| One flat colour outside the window | Photo sky brighter than the room, sun from the same side |
| Odd hands | Count fingers, thumb side, joints, contact |
| Sparkle on far water: white pixels that jump between two frames | Normal mipmaps, lower far smoothness |
| Street ends at a bare wall | Windows, door, lamp, or something in front |
