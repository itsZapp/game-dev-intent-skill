# Specialist follow-ups
Use these narrower cues only when relevant. Entries include diagnostic concepts, formats and alternative techniques. Check the glossary for each role and platform gates before proposing a change.

## 01 — Rendering & graphics architecture
- draw triangles on screen → Rasterization
- trace without dedicated hardware → SWRT
- why do surfaces hide each other → Z-Buffer
- draw point footprints → Splatting
- optimize scene parameters through rendering → Differentiable Rendering

## 02 — Graphics APIs & GPU architecture
- Windows graphics stack → DirectX, DX12 Ultimate
- general GPU computation → CUDA, OpenCL
- shader bytecode or capabilities → SPIR-V, Shader Model
- which stage processes vertices, pixels, primitives or mesh tasks → Vertex Shader, Fragment / Pixel Shader, Geometry Shader, Task / Amplification Shader

## 03 — Global illumination & lighting
- compare volume grids for bounced light → Voxel GI, VXGI, VCT, LPV
- use a captured sky → HDRI
- simulate diffuse surface exchange → Radiosity
- match measured light quantities → Physically Correct Lighting
- bulb or focused cone → Point Lights, Spotlights
- reuse indirect light samples → ReSTIR GI

## 04 — Reflections, refraction & optics
- room reflections slide with camera motion → Cubemaps, Parallax-Corrected Cubemaps
- light trapped inside glass → Total Internal Reflection

## 05 — Shadows & ambient occlusion
- compare ambient visibility approaches → HBAO / HBAO+, RTAO
- filter depth moments → Variance Shadow Mapping (VSM), EVSM
- soft shadows from distance fields → Distance Field Shadows
- name the fully shadowed area → Umbra
- direction of unoccluded ambient light → Bent Normals

## 06 — Anti-aliasing, upscaling & reconstruction
- simple edge smoothing → AA, FXAA
- reconstruct using prior frames → TAAU
- generate multiple intermediate frames → DLSS MFG
- shade alternating samples → Checkerboard Rendering
- scale using only this frame → Spatial Upscaling
- estimate image motion → Optical Flow
- remove sampling noise → Denoising
- offset samples across frames → Jitter Sampling

## 07 — Materials, surface properties & shading
- physically based shading model → PBS
- transmission distribution → BTDF
- compare specular and diffuse response models → Cook-Torrance, Lambertian Shading, Oren-Nayar
- artist-friendly reflectance model → Disney BRDF
- author specular color directly → Specular Workflow
- surface color before lighting → Albedo, Base Color
- inverse roughness control → Smoothness
- fade using a stipple → Dithered Transparency
- avoid reflecting excess energy → Energy Conservation
- layered Unreal material framework → Substrate

## 08 — Textures, mapping & surface detail
- separate UV charts → UV Islands
- compare height cues and directional displacement → Height Mapping, Parallax Mapping, Vector Displacement
- pack ambient occlusion first → ARM Map
- filter within and between mip levels → Bilinear Filtering, Trilinear Filtering
- compare two-channel and color compression → BC5, BC7
- portable texture delivery → KTX2, Basis Universal
- baked texture seams bleed → Texture Baking, Texture Padding

## 09 — Geometry, mesh architecture & 3D modeling
- edit mesh connectivity → Polygonal Modeling, Topology
- export faces with many sides → Triangulation, N-Gon
- check closed surface connectivity → Manifold Geometry
- smooth a subdivision cage → Catmull-Clark
- subdivide during rendering → Tessellation
- rebuild mesh distribution → Remeshing
- preserve CAD surfaces → NURBS, B-Rep
- convert meshes to volumes and back → Voxelization, Dual Contouring
- small geometry clusters → Meshlets
- face the camera → Billboarding

## 10 — Atmosphere, weather, water & volumetrics
- fog cells aligned with view → Froxel Rendering
- directional scattering in mist → Phase Function, Henyey-Greenstein
- store sparse volume grids → VDB / OpenVDB, NanoVDB

## 11 — Post-processing, cameras & color science
- identify display range, primaries or transfer curve → SDR, sRGB, Rec.709, Rec.2020, PQ / ST.2084, HLG
- exposure from camera settings → EV100
- bright streaks near light → Lens Flare
- split color at lens edges → Chromatic Aberration
- straight lines bow at edges → Barrel Distortion, Pincushion Distortion
- squeezed widescreen look → Anamorphic Rendering

## 12 — Animation, rigging & characters
- animate bones → Skeletal Animation
- solve a chain toward a target → FABRIK, CCD IK
- deform vertices around bones → Skinning, LBS
- walk cycle stays centered → In-Place Animation
- control transitions between poses → Animation State Machine
- overlay a breathing pose → Additive Animation
- limp physics motion → Ragdoll
- record actor movement → Mocap
- smooth rotations → Quaternion Interpolation, SLERP
- rotation axes lock → Gimbal Lock

## 13 — Physics, collision & simulation
- compare particle and grid solvers → MPM, PIC
- moving hair strands → Hair Simulation
- stress-driven breakage → FEM Fracture
- sample contacts at each step → Discrete Collision Detection
- rotated bounding box → OBB
- convex overlap and penetration tests → GJK, EPA, SAT
- sweep a character volume → Capsulecast
- which layers collide → Collision Channels, Collision Matrix
- compare simulation backends → Chaos Physics, PhysX, Havok, Jolt Physics
- air resistance → Aerodynamic Drag
- controller overshoots a target → PID Controller

## 14 — VFX, particles & procedural effects
- name the effects discipline → VFX
- simulate particles on CPU → CPU Particles
- node-based effects authoring → Niagara, VFX Graph
- animated particle sheets → Sprite Particles, SubUV Animation
- cellular or layered noise → Worley Noise, FBM
- blobs merge smoothly → Metaballs

## 15 — World building, terrain & procedural generation
- nested terrain detail → Clipmaps
- divide space for queries → Quadtree, Octree, Spatial Partitioning
- weather terrain over time → Erosion Simulation
- even but irregular sampling → Blue Noise Sampling
- split space into rooms → BSP
- align modular pieces → Grid Snapping

## 16 — Rendering optimization & GPU performance
- skip hidden work after measuring visibility → Backface Culling, GPU Culling, Hi-Z / HZB, PVS
- focus detail where eyes look → Eye-Tracked Foveation
- diagnose many submissions → Draw Call, Static Batching, Dynamic Batching
- let GPU determine draw arguments → Indirect Drawing
- measure repeated pixel shading → Overdraw
- avoid shading occluded fragments → Early-Z, Z-Prepass, Depth Priming
- adjust texture detail or inspect sampled regions → Mip Bias, Sampler Feedback
- limit mesh density → Triangle Budget
- inspect material cost and variants → Shader Complexity, Shader Permutations
- first-use pipeline hitch → PSO, Shader Warmup
- threads take different paths → SIMD, SIMT, Warp / Wavefront, Warp Divergence
- check lane residency and memory access → GPU Occupancy, Memory Coalescing

## 17 — Hardware acceleration & ray-tracing internals
- dedicated ray hardware → RT Cores, Ray Accelerators
- walk the acceleration tree → BVH Traversal
- rays that hit nothing → Miss Shader
- count reflection steps → Ray Bounce
- estimate lighting statistically → Monte Carlo Integration

## 18 — Engine architecture, gameplay & agent systems
- compare object code and record layout → OOP, AoS
- notify listeners → Observer Pattern
- decompose agent tasks → HTN
- find least-cost routes → Navigation Graph, Dijkstra's Algorithm
- plan actions toward goals → GOAP Planner
- find nearby entities quickly → Spatial Hashing
- schedule simulation updates → Fixed Update, Tick Management

## 19 — Multiplayer, networking & distributed simulation
- who controls local state → Client Authority
- simulation steps per second → Tick Rate
- compare network transports and peer communication → UDP, TCP, QUIC, WebRTC
- find players for a lobby → Matchmaking
- encode network state → Network Serialization

## 20 — Audio, acoustics & sound design
- surround field or individual sources → Ambisonics, Object-Based Audio
- model a room or capture its response → Algorithmic Reverb, Impulse Response
- process a sound signal → DSP
- compress music when speech plays → Sidechain Compression

## 21 — UI, UX & accessibility
- overlay outside the game world → Non-Diegetic UI
- rebuild widgets or retain a tree → Immediate Mode UI, Retained Mode UI

## 22 — Asset formats, interoperability & production pipelines
- package or encode USD scenes → USDZ, USDA, USDC
- exchange mesh data → OBJ, COLLADA, STL, PLY
- deliver GPU textures → DDS
- content authoring tool → DCC
- track product data → PDM

## 23 — Profiling, testing & quality assurance
- inspect CPU stacks or Radeon captures → Flame Graph, Radeon GPU Profiler
- average versus slow frames → FPS, 1% Lows
- head motion to display delay → MTP
- test components, boundaries or unexpected inputs → Unit Testing, Integration Testing, Fuzz Testing
