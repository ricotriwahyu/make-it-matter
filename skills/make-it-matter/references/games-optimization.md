# Game optimization and engine notes

Set the frame limit in [games](games.md) first. "Without loss" means removing only work nobody can see; lower resolution, distance or effects are quality settings and belong in a preset. Contents: pass, method, brake, GPU, CPU, memory, stutter, upscaling, presets, engines, surprises.

## The pass

1. Know the target: GPU, video memory, CPU, output resolution, frame rate.
2. **Triangles against pixels.** 1920 by 1080 is 2.1M pixels. Above about two triangles per pixel most cannot be seen: use LOD.
3. **Drawn but unseen:** behind the camera or walls, beyond fog, back faces, insides, plants under a pixel.
4. **Shadows nobody sees:** grass, small props, far trees.
5. **Pixels paid twice:** overdraw of leaves, particles and glass; full-size effects that look the same at half size.
6. **Frames not needed:** menus, minimized window, far animation, AI, reflections.
7. **Worked out every frame, never changing:** bake light and fixed lamp shadows. Look here first when triangles are few and frames slow.
8. **Upscaling last.** It hides cost.
9. Compare pictures; visible loss goes back or into a lower preset.

## Method

- Frame time in ms, plus the slowest 1%. Record CPU and GPU time separately, from an exported build, and say how to read them there. Release build, same resolution, vertical sync off, mains power, warm-up, several rounds in changing order, medians.
- Switch off one feature at a time to learn its largest possible gain; build this in as a debug flag. Savings overlap and do not add up.
- Run the same build twice for the noise. A single run can be off by 20%. Close other heavy programs. A GPU at 100% with unlimited FPS is normal.

| Test | Brake |
|---|---|
| Lower resolution, much faster | GPU pixels: shading, overdraw, post, bandwidth |
| Lower resolution, no change, GPU busy | Geometry or shadows |
| GPU below 100%, one core busy | CPU main or render thread |
| Spikes | Garbage collection, shader compilation, loading, physics catch-up |
| Slower after minutes | Heat, leak, growing list |

Tools: the engine profiler, RenderDoc, PIX, NVIDIA Nsight, Radeon GPU Profiler, PresentMon.

## GPU

- **Shaders:** cheap reads instead of calculated noise, half precision on mobile, unused features compiled out, work moved to the vertex stage. Back-face culling on closed meshes; two-sided only for leaves and cloth.
- **Overdraw:** cut cards to the outline, opaque front to back, few transparent layers. Measure a depth prepass before keeping it.
- **Culling:** frustum, distance with fade, occlusion for rooms and cities. Hi-Z or GPU-driven culling for huge counts. Split giant meshes; merge tiny ones always seen together.
- **LOD** by screen error; distance is measured to the object's centre, so tall trees and big cells switch early: give their first level more reach. Optimize meshes for the vertex cache, or use virtual geometry.
- **Shadows:** often the largest cost with alpha-tested leaves. Is the resolution per cascade or for the atlas? Fewer casters, cascades ending in fog, cached maps for fixed lamps, a crop to the visible part, no anisotropic filter in alpha-tested shadows, few shadowed lights at once, few taps first and the full filter only in the soft edge.
- **Planar mirrors** draw the scene again: half resolution, without held objects, small plants and fog. Count its triangles.
- **Lights:** Forward+ or clustered, tight ranges, early exit behind the surface. **Effects** at half size with bilateral upsample, fewer full-screen passes, no unused buffers. **Fog:** froxels with temporal noise; collect lights once per ray; a smaller shadow map makes it cheaper. Medium fog with a few light shaft cards can look like high. Variable rate shading suits dark or blurred areas.
- **Textures:** BC7, BC5 for normals, ASTC on mobile, mipmaps always except pixel art, anisotropy only where a surface is seen at a flat angle.

## CPU, memory and loading

- Fewer draw calls and state changes: instancing, batching, atlases. No search by name each frame; events over polling; time slicing; far things sleep.
- No allocation in the frame: pools, no string building, incremental collection.
- Simple colliders, layer matrix, sensible fixed step, sleeping bodies; never move static colliders. Jobs, Burst or data-oriented layout for heavy loops. Stagger pathfinding and AI. Skip off-screen skeletons and update far ones less often. Split moving and still UI, without a layout rebuild each frame.
- Memory: textures, render targets, meshes, sound, in that order. Render targets grow with resolution, MSAA and HDR. Use 16-bit indices and compressed vertices. Texture streaming fails on surfaces textured by world position. Drop main-memory copies after upload; strip unused assets, modules and shader variants. Stream long audio, decompress short sounds, mono for positioned ones.
- Load asynchronously with a time budget, warm up shaders and pipelines, fill pools behind the loading picture, spread start-up work. Offer a low-latency mode. A steady 60 feels better than 60 to 100; a frame limit also saves heat.

## Upscaling

Share of width and height rendered. Vendors change versions and support often: check their page before naming cards.

| Mode | DLSS, FSR 2 and later | XeSS 1.3 and later |
|---|---|---|
| Native AA | 100% | 100% |
| Quality | 67% | 59% (ultra quality 67%) |
| Balanced | 58 to 59% | 50% |
| Performance | 50% | 43% |
| Ultra performance | 33% | 33% |

- Temporal upscalers replace anti-aliasing and need motion vectors for everything that moves, including wind, plus jitter, mipmap bias and a reactive mask for particles.
- DLSS needs an RTX card; FSR 1 to 3 run on nearly any; FSR 4 needs recent Radeon cards; XeSS runs broadly and best on Arc; MetalFX on Apple; TSR in Unreal; STP in Unity. Godot has FSR 1, FSR 2 and MetalFX.
- Draw UI and text at full size afterwards. Offer mode, sharpness, native, a dynamic resolution target and frame generation as its own switch; hide unsupported ones. Default to quality at 1440p and above, native at 1080p if it fits; below 1080p output, performance modes look poor.
- Test in motion for ghosting on wires, leaves and mirrors, on every graphics API you ship. Frame generation adds smoothness, not response, and wants about 60 real FPS. Dynamic resolution protects weak machines.

## Presets

Offer low to extreme and custom, with single options for each expensive feature. Pick the first preset from a measured scene. Changing one option makes it custom. Never remove clues or make stealth easier to see on low. Publish requirements from measurements and mark untested cards as estimates.

## Unity

- SRP Batcher needs per-material values in one constant buffer; the Frame Debugger names each broken batch. GPU Resident Drawer with GPU occlusion culling helps with many equal meshes, such as forests. It needs the instancing shader variants kept in the build, so test it in a player build. Mark every change in a copied pipeline package. Compare graphics APIs: the newer one can be slower.
- Bake: Contribute GI, Generate Lightmap UVs, sun Mixed, fixed lamps Baked, Adaptive Probe Volumes. Scripted with `Lightmapping.Bake()` in an editor method, run with `-batchmode -executeMethod`. Bake after generating a scene.
- HDRP: sun shadow resolution is **per cascade**, so 4096 with four is an 8192 map. Allow only Deferred or only Forward for fewer variants. Screen-space reflections on a lake break at the screen edge; use a planar probe with atmospheric scattering off and few layers. The first player build compiles shaders for many minutes. Save a material as an asset before setting its diffusion profile, and add the profile to the volume's list.
- Right-handed data: negate Z in positions and normals, quaternion `(-x, -y, z, w)`, V to `1 - v`, reverse triangles; a mesh that shows its inside missed the last step.

## Godot 4

- Read Monitors and the Visual Profiler; take final numbers from an exported release. Rooms need `OccluderInstance3D`. Use visibility ranges with mesh LOD. Use `MultiMeshInstance3D` for thousands of equal things, in cells; alpha-blended materials are not instanced automatically. In 2D keep materials and lights per canvas item few.
- `LightmapGI` for fixed rooms; import with Static Lightmaps; Add UV2 on primitive meshes. It bakes only its siblings and children. Moving things get GI mode Dynamic. Check a default on the class itself: `OmniLight3D` overrides some `Light3D` defaults, and a setting you suggest may already be on. A scripted bake needs a graphics card and a window, not `--headless`. Exported games show a bake but cannot make one.
- Keep bake ray counts at 32 or more; for a quick test use quality Low and a coarser texel instead. SDFGI suits open land, VoxelGI a small changing room; SDFGI, SSIL and volumetric fog are costly, so switch each off and measure.
- Light through joints: thicker walls, or Interior on when no sky light should enter.

## Unreal

- `stat unit`, then `stat gpu` or `ProfileGPU`; Unreal Insights for spikes. Set `r.VSync 0` and `t.MaxFPS 0` while measuring, in a packaged build.
- Nanite, Lumen and Virtual Shadow Maps each cost something: compare with the cheaper path. Fixed rooms: Lightmass or GPU Lightmass against Lumen in the same view.
- PSO precaching against shader stutter, scalability groups for presets, HLOD for open worlds, TSR with `r.ScreenPercentage`.

## Results that surprised

Upstream measurements; reminders to measure, not forecasts. In a URP game on a mid-range laptop card, a depth prepass cost up to 0.9ms and saved nothing, and baked occlusion in an open village saved no draw call. In one HDRP forest at 1600 by 900 on an RTX 4060 Laptop, from 38.9ms and 8.2M triangles, switching off one item saved: sun shadows 24.6ms, lake mirror 11.8ms, volumetric fog 8.6ms, screen-space bounce 2.5ms, and contact shadows, AO and reflections under 0.2ms each. The applied fix: shadows from 4096 to 2048 per cascade saved 16.8ms, medium fog alone 7.5ms, and the scene ended at 18.2ms. Coarser trees in the mirror were tried and dropped. In the URP game, drawing far cascades in turns was dropped and a depth test for hidden leaves gained in one view what it lost in another; the large gains came from collecting fog lights once per ray, five shadow samples before the full filter, leaf cards cut to the outline and no anisotropic filter in leaf shadows.
