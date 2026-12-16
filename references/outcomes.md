# Outcomes from human speech
Use the nearest branch, then check neighboring branches and the specialist index. Each row contrasts evidence that changes the recommendation. Treat the other branch as counterevidence, never assume a cause from phrasing. Verify at the moment the user noticed the problem.


## perception

| Observation | Evidence and candidates | Alternative evidence and candidates |
|---|---|---|
| **grounding** · “These crates look pasted on” / “They seem to hover” | Bases touch the floor but contact darkening is absent → Contact Shadows, AO, GTAO | Crates should bob in water as the water level changes → Buoyancy |
| **depth** · “It looks flat” / “Give this some depth” | The scene loses depth with distance. Preserve mesh silhouettes → Aerial Perspective, Value Structure | The stone edge needs actual relief in silhouette → Displacement Mapping, Polygonal Modeling |
| **shine** · “Can we try ray tracing for this plastic look?” / “Maybe ray tracing would fix this?” | Clay has mirror-like highlights. Keep the existing renderer → Roughness, Specular | The issue is identical scratches repeated on every prop. Vary the materials → Material Layering, Procedural Texturing, Material Blending |
| **light** · “Make the light feel believable” / “I need more bounce” | Static mobile room with a verified baking pipeline and no real-time GI → Baked GI, Lightmaps | Moving room with dynamic light sources and a supported probe GI budget. No baking → DDGI |
| **shadows** · “We need shadows here” / “It's missing some shade” | The sun casts no shadow across the path. Use conventional depth maps → Shadow Mapping | Only the creases need ambient darkening. Keep direct shadows unchanged → AO, SSAO, GTAO |
| **clarity** · “Make it stand out” / “It disappears into everything else” | The hero blends into a background of equal brightness → Value Structure, Rim Lighting, Contrast Control | HUD text is tiny on high-density screens → DPI Scaling, Responsive Layout |
| **grass** · “The lawn needs life” / “Grass looks cheap” | Keep the stylized lawn. The surface is only a painted plane and needs volume → Geometry-Based Foliage | The mesh coverage is approved. Only add the feeling of a breeze → WPO, Wind Fields |
| **color** · “The colors feel wrong” / “It looks washed out” | The image pumps brighter when entering shadows → Auto Exposure, EV100 | The same asset differs between authoring and export. Check transforms → OCIO, Linear Color Space, sRGB |
| **shadow acronym** · “Explain VSM” / “Should we use VSM?” | We are filtering depth moments → Variance Shadow Mapping (VSM) | We mean virtualized shadow pages in Unreal → Virtual Shadow Maps (VSM) |

## motion

| Observation | Evidence and candidates | Alternative evidence and candidates |
|---|---|---|
| **solver** · “What about CCD?” / “Explain CCD here” | Solve a skeletal chain toward a wrist target → CCD IK | A fast ball passes through thin walls between steps → CCD (Continuous Collision Detection) |
| **jump** · “My jumps get eaten” / “Jump feels unforgiving” | Trace shows a press just before landing. Keep gravity unchanged → Input Buffering | Trace shows a press just after leaving a ledge → Coyote Time |
| **weight** · “Make it heavier” / “It's too floaty” | Keep the jump arc and timing. Landing needs stronger sound on different surfaces → Surface-Based Footsteps, Foley | The simulated body takes too long to fall. Change downward force only → Gravity |
| **slide** · “It looks like skating” / “They slide around” | Feet slide during planted frames while the controller is stopped → Foot Locking | A released physics crate skids across the floor → Friction, Physics Materials |
| **camera** · “It's lagging behind” / “It needs to catch up quicker” | Only the follow camera trails the player. Preserve player speed → Camera Damping | Camera is locked. The controller reaches full running speed too slowly → Acceleration Curves |
| **impact** · “The action lacks punch” / “Give it more weight” | The pose needs preparation before contact. No camera movement → Anticipation | Allow a tiny pause on impact. Keep the camera still → Hit Stop |
| **pose** · “That feels stiff” / “Loosen it up” | The cape freezes the instant the torso stops → Follow Through, Secondary Animation | Elbows collapse during bending. Inspect deformation weights → Weight Painting, DQS, Corrective Blendshapes |
| **camera wall** · “The view is wrong” / “Fix the camera please” | The third-person camera clips through walls → Camera Collision, Spring Arm | Players moving fast cannot see what is ahead on unobstructed paths → Look Ahead |

## play

| Observation | Evidence and candidates | Alternative evidence and candidates |
|---|---|---|
| **interaction** · “The door is annoying” / “Opening this feels bad” | Players cannot tell which handle works → Affordance, Environmental Cues | The handle activates from across the room → Interaction Radius |
| **navigation** · “People get lost” / “It's confusing” | Players loop past indistinguishable corridors → Landmarks, Spatial Readability | AI gets stuck finding walkable routes → NavMesh, A* |
| **pacing** · “It's a grind” / “This takes forever” | Late levels require too much experience. Keep reward timing → Progression Curves | Total experience is fine. Give more frequent smaller rewards → Reward Schedules |
| **economy** · “Balance the coins” / “Fix the gold economy” | Gold accumulates indefinitely. Keep income unchanged → Resource Sinks | Players have no income. Keep all prices and spending fixed → Resource Faucets |
| **world** · “Make the town feel alive” / “It feels dead” | Villagers stay in place all day. Give them schedules → NPC Routines | No characters allowed. Show traces of recent activity → Set Dressing, Visual Narrative, Environmental Cues |
| **learning** · “People quit early” / “First session feels rough” | Beginners never learn how to plant seeds → Onboarding, Discoverability | Players know the controls. The second challenge spikes abruptly → Difficulty Curves |
| **generation** · “My random levels break” / “These maps seem off” | Need to replay the same generated layout for QA → Seed Management | Exit sometimes cannot be reached. Check the generated route → Spatial Validation, Constraint-Based Generation |
| **focus** · “Too much going on” / “Clean this up” | Scene has no quiet background around focal objects → Negative Space, Visual Hierarchy | Tutorial presents ten simultaneous instructions → Cognitive Load, Onboarding |

## network

| Observation | Evidence and candidates | Alternative evidence and candidates |
|---|---|---|
| **smooth** · “Smooth out movement” / “It's choppy online” | Only remote players jitter between received states → Snapshot Interpolation | Local movement waits for server confirmation. Remote avatars look fine → Client-Side Prediction |
| **host** · “Keep the session alive” / “We lose the match when someone leaves” | Player host quits. Preserve player hosting and transfer session ownership → Host Migration | We can provision a persistent independent server instead of player hosting → Dedicated Server |

## audio

| Observation | Evidence and candidates | Alternative evidence and candidates |
|---|---|---|
| **space** · “The sound is wrong” / “Make it believable” | Voices behind walls sound unobstructed → Audio Occlusion, Audio Obstruction | Music masks speech. Lower it automatically under dialogue → Audio Ducking, Sidechain Compression |
| **room** · “It sounds dead” / “Give it space” | Need the reflections of the current hall → Reverb Zones, Convolution Reverb, Algorithmic Reverb | Distant outdoor steps sound as loud as nearby ones → Distance Attenuation |

## ui

| Observation | Evidence and candidates | Alternative evidence and candidates |
|---|---|---|
| **controls** · “Controller feels bad” / “Fix my pad” | Cursor drifts with untouched stick → Deadzone | Players need to reassign buttons → Input Remapping |
| **size** · “Make it scale” / “Fix the interface” | Widgets overlap on narrow windows → Responsive Layout, Anchoring | Glyph edges blur when enlarged. Layout is approved → SDF Fonts, MSDF Fonts |

## performance

| Observation | Evidence and candidates | Alternative evidence and candidates |
|---|---|---|
| **frame** · “My FPS tanks” / “It runs badly” | No trace yet. Diagnose before changing graphics → CPU Profiling, GPU Profiling, Frame Capture | Measured high pixel overdraw in layered grass → Overdraw Reduction |
| **memory** · “Memory is a problem” / “Reduce memory use” | Heap grows after unloading the same scene repeatedly → Memory Leak Detection | Stable peak from oversized resident textures on GPU → Texture Streaming, VRAM Budgeting |
| **stutter** · “It hitches” / “Frames skip” | Capture confirms first-use pipeline compilation stalls → PSO Precaching, Shader Warmup, Shader Precompilation | CPU spikes allocating the same enemies every wave → Object Pooling |

## production

| Observation | Evidence and candidates | Alternative evidence and candidates |
|---|---|---|
| **transfer** · “How do we move this?” / “What's the right export?” | Exchange a layered scene with variants between tools → USD / OpenUSD | Deliver baked animated geometry as a cache → Alembic / ABC |
| **build** · “Speed up production” / “Can we automate this?” | Build and test each commit on a runner → CI/CD | Repeat the same import settings on hundreds of meshes → Asset Import Pipeline |

## ambiguity

| Observation | Evidence and candidates | Alternative evidence and candidates |
|---|---|---|
| **target** · “Make it better” / “Fix that thing” | No project, target or prior description is available → Ask which target, meaning or outcome is intended | The selected button label is unreadably small on dense displays → DPI Scaling |
| **scope** · “Same for that one” / “Do it there too” | Two unrelated changes and two objects are possible. No selection → Ask which target, meaning or outcome is intended | The only prior edit was rim lighting on a hero. The second hero is selected → Rim Lighting |
| **acronym** · “Use VSM” / “Which VSM should I use?” | No engine, technique or other clues are available → Ask which target, meaning or outcome is intended | The task explicitly concerns filtering shadow map moments → Variance Shadow Mapping (VSM) |
| **novel** · “What about FloroFlux77?” / “Can we use FloroFlux77?” | Unknown label with no documentation and no stated goal → Ask which target, meaning or outcome is intended | Team nickname for our existing terrain grass placement tool. Discuss placement only → Procedural Foliage, Scatter Systems |
