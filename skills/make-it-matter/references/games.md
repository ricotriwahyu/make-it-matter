# Games: loop, feel, design and sound

Improve what is there. Keep story, layout and art direction unless the user asks. Open [graphics](games-graphics.md) for looks and worlds, [recipes](games-recipes.md) for exact starting values, [optimization](games-optimization.md) for speed and engine notes. Contents: ask, loop, frame limit, routing, is it a game, guidance, feel, animation, combat, difficulty, levels, puzzles, tension, story, HUD, touch, sound, testing.

## Ask only what changes the work

Read the project and machine first. At most three questions, once.

- "Improve this": ask nothing unless two readings lead to different work.
- "Build a world": kind, graphics level, target machine if it is not this one.
- "Make a gun, car, room": realistic or stylized, and a reference picture.
- The user dislikes a result: which part, and a picture of what they want. Do not guess twice.
- Better light, materials and dressing inside the request need no extra permission. Offer choices when you ask, and promise a gain only after a trial.

## Loop

1. **See it.** Run the real build and capture from fixed cameras, or play the part. If it cannot run here, ask for a clip and frame times and mark results **unverified**. If the engine is installed, load and run every script you hand over, headless if need be; otherwise say that none was run. A script that replaces another keeps everything the old one did, such as turning the sprite, resetting on respawn and ignoring input while paused. Compare every number in your text with the code, and state the pivot and layers it assumes. Set the frame limit before the first change.
2. **Name the fault** in plain words: "the wall has one flat colour", "the player only presses E".
3. **Smallest change, largest effect.** Looks: light, materials, shapes, dressing, post-processing. Speed: measure, then the largest cost.
4. **Change one thing** behind a switch, or keep the old build.
5. **Prove it:** same build type, device, resolution, preset, camera, route, seed and duration. Compare two unchanged runs first to learn the noise. No gain means remove it and note that it failed. Capture a single hitch again before blaming the change.
6. **Optimize**, also after graphics work, and report triangles, draw calls and milliseconds before and after. Then go through the [hard eye](games-graphics.md) list once more.
7. **Regression round:** floating objects, clipping, blocked paths, unreadable text, saves.
8. **Log** the decision, reason and number.

**Fixed captures.** Store named camera positions and angles in one file and add a debug switch that moves the camera, waits for the picture to settle, saves a PNG and logs frame times. Unreal has `BugIt`, `BugItGo` and `HighResShot`. Animation and particles differ between runs, so an image difference shows where to look, not what is better.

## Frame limit

Budget in milliseconds = 1000 / target FPS: 33.3 at 30, 16.7 at 60, 8.3 at 120. Take the target from the project, else from the chosen graphics level, else 60 FPS on this machine, and say so.

- Two numbers must fit in the heaviest place: the **median 10% under** the limit and the **slowest 1%** of frames must still stay within it.
- A change over the limit is optimized, replaced by a cheaper version or removed. Tell the user both prices. Only the user raises the limit. An effect they want in spite of its price goes into a higher level or an option that is off by default.
- Already over before you start: make it faster first; until it fits, no change may add time. Once the target is met, stop optimizing.
- The limit is proven only on the measured machine. A budget is not a measurement.

## Which complaint, which file

| Complaint | Read |
|---|---|
| Blocky, flat, plastic, empty, "AI made", new world, objects, 2D, graphics level | [Graphics](games-graphics.md) |
| Flat outdoors, sun rays, dark room, lake, stiff reload, weak swing, floaty jump, blurry pixels | [Recipes](games-recipes.md) |
| Low FPS, stutter, heat, memory, loading, DLSS, FSR, engine settings | [Optimization](games-optimization.md) |
| Boring, confusing, unfair, silent, stiff | This file |

Several at once: wrong things first, then clarity, looks and speed.

## Is it a game yet

Write what the player does every 30 seconds and count the verbs. If "walk, press a key, read" covers it: turn reading into finding; add held or rhythmic interaction; let players link clues and be wrong; give each chapter one new mechanic (introduce, develop, twist, conclude); offer optional places that cost light, time or noise; show the effect of a choice within minutes. Alternate tension, release and discovery, with no two long dialogues in a row. The ending needs the hardest use of what was learned.

## Guidance

- One current objective, a verb and a place: "Take the kettle to the stove". It advances at the moment of the action.
- Light, sound, path and colour guide first; markers second. Usable things look usable.
- Separate required from optional visibly. Teach one control at a time in safety. The player always knows where, why and what next; after a scene change, within ten seconds.
- Never punish for a hidden rule. On an early exit, say what is missing.

## Feel

- Visible or audible answer to input below 100ms. Buffer input, allow coyote time, use acceleration and braking curves.
- Every action changes something: sound, small camera movement, particles, state. Offer switches for shake, head bob and motion blur.
- Movement uses time, not frames. State units, time source, pause behaviour and what a 500ms spike does. A script that writes a transform every frame gets its own node with a zero rest pose; offsets live on its parent or child. Keep physics on a fixed step and interpolate the picture. Test at 30, 60 and 120 FPS.
- Doors have weight, match their sound, open fully and never push or trap the player. A picked-up thing leaves the world, shows in the hand or inventory and exists once.
- The camera does not enter walls: collision sphere, small near plane, cutscene paths tested against geometry.

## Animation

| Looks | Cause | First try |
|---|---|---|
| Robotic | Linear, everything starts together | Easing, overlap, offset parts by a few frames |
| Weightless | No wind-up or settle | Anticipation, follow-through, overshoot |
| Stiff idle | Frozen pose | Breathing, additive motion, variations |
| Sliding feet | Clip and move speed differ | Root motion, stride warping, foot IK |
| Pops | Hard switch | Crossfade, blend space, inertialization |

Squash and stretch, arcs and secondary action still apply. Terms to look up for characters: lean into turns, animation layers with masks, motion matching, retargeting, two-bone IK, FABRIK, spring bones, cloth, ragdoll, facial blend shapes, visemes; for crowds and plants, vertex animation textures.

- Fast out, slower back; hold the key pose long enough to read. Fire sound, particles and logic from animation events at the exact frame.
- **First person:** own field of view for the weapon; layers of base pose, reload, sway, breathing, recoil and camera that never overwrite each other. Turn around the wrist or grip; aiming has its own pivot. Turn the weapon 15 to 25 degrees with a little roll so its side reads, and keep the second hand from covering it.
- **Hands on a weapon:** the left-hand IK target changes parent between gun, magazine and slide; the wrist leads and the forearm follows; an elbow hint stops flips; finger poses for grip, trigger, magazine and slide; the finger rests along the frame until firing.
- **Reload in beats:** tilt, magazine drops, new one arrives, hard stop at the seat, slide, settle. Ammunition changes at the seat event. Tactical and empty reloads differ. Say when it can be cancelled. A small camera kick at the seat and slide stop, tuned by eye and at most one or two degrees, sells the weight; offer a switch. A near miss at the magazine well, a palm push or a press-check adds life.
- **Recoil:** back and up in one or two frames, spring home; camera kick smaller than weapon kick; muzzle flash and smoke with the shot, the shell on the ejection event.
- Judge from the player's camera at quarter and full speed: hands through parts, teleporting parts, the camera clipping the model, late sound.

## Combat and difficulty

- Attacks have anticipation, active and recovery phases; enemies telegraph before damage. An attack starts only from a distance its hitbox can reach. Hitboxes favour the player; brief invulnerability after a hit. Buffer attack input and define when a move can be cancelled.
- A hit combines hit stop, shake scaled to force, flash, knockback, particles and sound at the contact point. A hit stop halts everything on the weapon, springs and sway included, or it drifts while it should be stuck.
- Enemy roles need different answers. Limit simultaneous attackers with attack tokens.
- Introduce a threat alone, then combine; rest after each peak. Record where people die, quit or hoard. Change one number at a time in data files. Check sources, sinks, time to unlock and any strategy that beats all others.
- Assist options (speed, damage, aim) change challenge without removing content.

## Levels and puzzles

- Block out with real metrics first: door width, step, jump, reach. Use landmarks, sight lines, loops back to known places, prospect and refuge, and gates by key, light or knowledge. Vary scale and light between places. A map may return at another hour or in other weather if something in it changed. Decoration cannot rescue a confusing route.
- The clue lies on the way and is understood before or soon after the lock. The solution follows from the world; a tester who did not know it can explain why it was right. Offer a ladder of three hints after failures.
- After solving: strong feedback, a visible change, the next goal. Never softlock: leave, save, load and do steps out of order.

## Tension and story

- Sound, then a trace, then a silhouette, then contact. Quiet makes the loud moment. Things may change while the player looks away. Break a safe-room rule once.
- Stealth shows its rules: vision and hearing by surface and speed; patrol, suspicious, search, chase, return, each with its own sound; hiding places; tools to distract; near checkpoints. A director keeps the threat near, not on top, and relaxes after a chase.
- The player knows the question, not the answer. A document has a writer, a reader and a reason, and looks made by a person of that place. Signs, letters and notes need fitting handwriting, paper, wear and spelling. It leaves out what both already knew. Plant clues early and pay them off. Each scene changes what the player wants to know next. Dialogue is short, each speaker wants something, and a line can be skipped without losing its meaning.

## HUD, menus and touch

- Fonts, frames and icons from the game's world. Interface inside the world may never hide information. One large thing. Anchor each part to its screen edge and use one spacing scale, or other aspect ratios break it. Avoid the default menu look of rounded boxes, neon gradients, equal cards and dark bars. Readable on bright and dark, at low resolution and TV distance. Show a part when it matters; keep the play field clear. One display face and one text face; check the font licence and glyphs of every language.
- Settings: resolution, window mode, frame limit, vertical sync, presets and single options, upscaling, field of view, sensitivity, subtitles, head bob, motion blur, separate volumes, key mapping. Open [accessibility](accessibility.md) for hold or toggle, colour cues, flashing and subtitle size. Explain options with no current effect.
- Touch: targets about 9mm, inside the safe area, clear of thumbs. Floating stick, few buttons, taps before precise drags. Try it on a small phone in the hand. Pause and save on focus loss; resume at once. Limit frames to 30 or 60 for battery. Measure after ten minutes of heat.

## Sound

- **Real recordings, not generated noise or beeps**, unless the style is chip sound and the user wants it. If nothing fits, leave it out and name what is missing. Cutting, fading, layering, pitch, equalizer and reverb on real recordings are fine; so is a stand-in recording (foley) if you disclose it.
- Use CC0 or public domain unless told otherwise; read the licence on the file's own page and record title, author, page and licence. "Royalty free" is not CC0. Read the description too: some "gun reload" files are door handles. Never take sound from other games or films. Useful places: Freesound, OpenGameArt, Wikimedia Commons, Kenney, Openverse. Freesound originals need an account, so ask the user to download them.
- **Cut:** a few milliseconds before the transient, fades of 3 to 10ms. One file per event, fired on the animation event. Three or four takes for frequent sounds, pitch varied 2 to 4% and level 1 to 2 dB, never the same take twice in a row.
- **Layer** mechanical, body, cloth and tail; a reload needs only its main events. Starts of one hit align within about 5ms; at 20ms they sound like two. Only the tail may come later. Ambience loops run over 30 seconds, cross-fade their ends and contain no recognizable event.
- Footsteps switch by surface, speed and weight. Rooms need tone and reverb; walls muffle by a ray to the source. Random single calls sit on top of a bed; birds stop when something loud happens. First and third person get different versions of a weapon. Interface sounds are short, made from materials of the world, with confirm, back and error clearly different. Limit voices by priority. Music uses stems and ducking, and silence before important moments. Terms to look up: HRTF, attenuation curves, reverb zones.
- **Mix:** voice, threats, the player's actions, ambience, music. Duck lower layers by 3 to 6 dB instead of raising the top one, and cut other sounds where the voice sits. Around -24 LUFS on console and -16 to -18 on phones and handhelds, true peak below -1 dBTP; on PC choose one value and hold it. A limiter is only a safety net. High-pass ambience.
- On small speakers little remains below 400 Hz, so an important hit needs content at 1 to 4 kHz; check it against what plays at the same moment, at the game's volumes. If it is lost, change the recording or duck the others; more volume only moves the problem to headphones.
- You can measure clipping, loudness, start delay, loop clicks, left and right balance, and offset to the frame (under 30ms). You cannot hear: ask the user to listen on headphones and speakers, and say what to judge.

## Testing

A scripted player for story progress, one with real input for blocked paths, and random keys on every screen. Then watch a person who knows nothing for ten minutes without helping, and write down where they stop. Look for doubled objects, prompts through walls, stale objectives, cut-off text, every door from both sides, and saves from the middle of an event.

## Report

What was wrong, what changed, picture or number before and after, what was tried and dropped, what needs a human ear, hand or taste, and which hardware and scenes were not checked. Never call a result fully optimized.
