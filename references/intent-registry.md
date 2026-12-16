# Human intent registry
Semantic examples, not exact-match triggers. Each leaf lists candidate glossary terms, not instructions to enable them together. Resolve ambiguity, verify current project constraints and select appropriate alternatives. Cross-category links are intentional. Read the glossary definitions before recommending a term.

## 01 Rendering
- improve visual realism / lighting looks fake → PBR, GI, Hybrid Rendering, RT (Ray Tracing), PT (Path Tracing)
- preserve cartoon or drawn style → NPR, Cel Shading, Stylized PBR
- many lights → Clustered Rendering, Forward+, Deferred Rendering
- transparency sorting artifacts → OIT, Alpha Blending
- reconstruct photographed environment → 3DGS, NeRF, Photogrammetry
- improve render architecture → Render Graph, G-Buffer, Visibility Buffer, MRT
- neural graphics → Neural Rendering, DLSS, NRC, NTC

## 02 Graphics APIs
- modern rendering backend → DX12 / D3D12, Vulkan, Metal, WebGPU
- older or mobile hardware → DX11 / D3D11, OpenGL, OpenGL ES
- browser game → WebGL, WebGPU
- cross-platform renderer → RHI, Vulkan, OpenGL
- utilize GPU better → Async Compute, GPU-Driven Rendering, Compute Shader
- reduce CPU submission overhead → Bindless Rendering, Mesh Shaders, Work Graphs
- hardware ray tracing → DXR, HWRT
- custom shaders → HLSL, GLSL, WGSL, MSL
- VR support → OpenXR, Forward Rendering, Foveated Rendering

## 03 Lighting
- better lighting / scene looks flat → GI, IBL, SSGI, Light Probes, Area Lights
- light should bounce around → RTGI, DDGI, SSGI, Lumen
- believable interiors → Baked GI, Irradiance Volumes, Light Probes
- natural sunlight → Directional Lights, GI, Lightmaps
- moving lights or day-night cycle → RTGI, DDGI, Lumen, Sky Atmosphere
- glowing surfaces light surroundings → Emissive Lighting, GI
- cheap lighting → Baked GI, Lightmaps, SH, Light Probes
- real fixtures → IES Profiles, Inverse-Square Falloff
- hundreds of lights → ReSTIR DI, RTXDI, MegaLights
- artistic lighting control → Light Linking, Area Lights, Color Grading

## 04 Reflections
- improve reflections → SSR, RTR, Reflection Probes
- working mirrors → Planar Reflections, RTR
- reflective water → SSR, Planar Reflections, RTR
- metallic appearance → PBR, Metallic Workflow, Fresnel Effect
- realistic glass → Refraction, IOR, Transmission, Fresnel Effect
- blur reflections → Roughness, Rough Reflections, GGX
- off-screen reflections → RTR, Reflection Probes
- rainbow/iridescence → Dispersion, Thin-Film Interference
- focused light patterns → Caustics, Refraction
- brushed metal → Anisotropy, Anisotropic Reflection

## 05 Shadows
- add cast shadows → Shadow Mapping, RT Shadows; inspect light and caster settings
- add local grounding → AO, Contact Shadows
- objects look like they float → Contact Shadows, SSAO, GTAO; first verify placement and collision
- darken corners → AO, SSAO, GTAO
- detailed shadows → Virtual Shadow Maps (VSM), CSM, RT Shadows
- soft shadows → PCF, PCSS, Area Lights, Penumbra
- shadows look pixelated → Shadow Map Resolution, Shadow Mapping
- distant shadows disappear → CSM, Virtual Shadow Maps (VSM)
- flickering shadows → Shadow Bias, Shadow Mapping, Temporal Stability
- affordable shadows → CSM, Baked GI, CACAO, SSAO

## 06 Reconstruction
- jagged edges → SS / SSAA, MSAA, SMAA, TAA, DLAA
- sharper image → CAS, RCAS, DLAA, SS / SSAA
- increase FPS with visual quality → DLSS SR, FSR, XeSS, TSR
- smoother display → DLSS FG, Frame Interpolation, Frame Pacing
- noisy ray tracing → DLSS RR, NRD, SVGF, SPP
- shimmering textures → TAA, Mipmapping, Anisotropic Filtering
- ghosting → Motion Vectors, Temporal Reprojection, TAA
- adaptive frame time → DRS, Temporal Upscaling
- render above native resolution → SS / SSAA, DSR / DLDSR, VSR

## 07 Materials
- realistic materials → PBR, BSDF, BRDF, GGX
- looks plastic → Roughness, Metallic, Specular, Material Layering
- natural skin → SSS, BSSRDF
- fabric → Sheen, Anisotropy, Roughness
- wet or glossy → Clear Coat, Roughness, Specular, Fresnel Effect
- transparency → Opacity, Alpha Blending, Transmission
- leaf translucency → SSS, Transmission, Alpha Masking
- local material variation → Vertex Painting, Material Blending
- reusable colors → Material Instancing
- seamless textures → Triplanar Mapping, World-Aligned Texturing
- dirt/rust/scratches → Material Layering, Material Blending, Procedural Texturing

## 08 Textures
- blurry textures → Texel Density, Mipmapping, Anisotropic Filtering, Texture Streaming; inspect source and compression first
- flat surface needs detail → Normal Mapping, Bump Mapping
- surface needs actual depth → Displacement Mapping
- apparent depth without silhouette change → POM, Normal Mapping
- repetition → Procedural Texturing, Detail Maps, Triplanar Mapping
- stretching → UV Mapping, UV Unwrapping
- distant clarity → Anisotropic Filtering, Mipmapping
- texture memory → BCn / S3TC, ASTC, NTC, Texture Streaming
- huge textures → VT, SVT, UDIM
- sculpt detail to game mesh → High-to-Low Baking, Normal Mapping
- texture resources → Texture Atlas, Texture Arrays, ORM Map
- terrain blending → RVT, World-Aligned Texturing

## 09 Geometry
- detailed models → High-Poly Modeling, Sculpting, SubD
- less blocky → SubD, Beveling, Custom Normals
- retain low-poly look → Low-Poly Modeling, Flat Shading, Visual Style Constraints
- animation-ready mesh → Retopology, Quad Topology, Edge Flow
- improve character shape → Organic Modeling, Sculpting, Edge Loops
- mechanical objects → Hard-Surface Modeling, Beveling, Weighted Normals
- soften edges → Beveling, Chamfering
- reduce polygons → Decimation, Mesh Simplification, Retopology
- detailed environment rendering → Nanite, Mesh Clustering, Micropolygon Rendering
- cheap distant objects → LOD, HLOD, Impostors
- repeated assets → Geometry Nodes, GPU Instancing
- cut holes → Boolean Operations, CSG, SDF
- shape variations → Morph Targets / Shape Keys
- vegetation movement → WPO, Procedural Animation, Wind Fields

## 10 Atmosphere
- atmospheric scene → Volumetric Fog, Aerial Perspective, Sky Atmosphere
- sunlight shafts → Volumetric Rendering, God Rays, Mie Scattering
- natural sky → Rayleigh Scattering, Mie Scattering, Atmospheric Transmittance
- realistic clouds → Volumetric Clouds, Ray Marching
- ground fog → Exponential Height Fog, Height Fog
- ocean waves → FFT Ocean, Wave Spectrum, Gerstner Waves
- shore interaction → Shallow Water Equations, Shoreline Foam
- deeper water darker → Depth-Based Water Color, Beer-Lambert Law
- rain effects → Weather Systems, Dynamic Wetness
- accumulating snow → Snow Accumulation, Material Blending
- wind → Wind Fields, WPO, Spring Bones
- flowing surfaces → Flow Maps, Procedural Texturing

## 11 Camera and color
- cinematic → Tone Mapping, Color Grading, DOF, Area Lights
- natural color → ACES, AgX, OCIO, White Balance
- bright glow → Bloom, HDR
- blurred background → DOF, CoC, Bokeh
- perceived speed → Motion Blur, FOV
- washed out → Tone Mapping, Auto Exposure, Color Grading
- camera realism → Focal Length, Aperture, Perspective Projection
- isometric camera → Orthographic Projection
- retro film → Film Grain, Vignette, LUT
- adapt to darkness → Auto Exposure
- consistent color across tools → OCIO, ACES, Linear Color Space

## 12 Animation
- natural movement → Blend Trees / Blend Spaces, Inertialization, Motion Matching; inspect timing and pose quality before requiring a database
- foot sliding → Foot Locking, Stride Warping, Root Motion
- uneven terrain → Foot IK, Full-Body IK
- grab accurately → IK, Motion Warping
- improve bones → Rigging, Armature, Control Rig
- ugly joint deformation → Weight Painting, DQS, Corrective Blendshapes
- smooth transitions → Blend Trees / Blend Spaces, Inertialization, Animation Layers
- physical impacts → Active Ragdoll, Physical Animation
- moving accessories → Spring Bones, Secondary Animation
- expressive faces → FACS, Blendshapes, Facial Rigging
- reuse animation → Animation Retargeting
- match reference pose → Full-Body IK, FK, Control Rig, Pose Warping
- dynamic movement → Procedural Animation
- turn while running → Orientation Warping, Motion Matching

## 13 Physics
- objects fall → Rigid Body Dynamics, Gravity
- bounce → Restitution, Rigid Body Dynamics
- slide or grip → Friction, Physics Materials
- pass through walls → CCD (Continuous Collision Detection), Shape Sweep, Physics Substepping
- accurate collision → Convex Hull, Convex Decomposition, Narrow Phase
- deformable objects → Soft Body Dynamics, FEM, XPBD
- destructible buildings → Voronoi Fracturing, Destruction Simulation
- cloth → Cloth Simulation, PBD, XPBD
- fluid interactions → SPH, FLIP, Buoyancy
- vehicle handling → Suspension Simulation, Friction, Rigid Body Dynamics
- unstable physics → Fixed Timestep, Physics Substepping, Constraint Solver
- objects should float in a fluid → Buoyancy
- nearby interactions → Raycast, Spherecast, Trigger Volume
- physics performance → Broad Phase, BVH, AABB

## 14 VFX
- explosions → GPU Particles, Mesh Particles, Volumetric Rendering
- fire → Particle System, Flipbook Animation, Curl Noise
- smoke → Vector Fields, Curl Noise, Volumetric Rendering
- sword slashes → Ribbon Particles, Trail Rendering, Emission
- electricity → Lightning Procedural Generation, Ribbon Particles, Bloom
- dissolve → Dissolve Shader, Perlin Noise
- heat distortion → Distortion Shader, Refraction
- footprints and impacts → Decals, DBuffer Decals
- responsive effects → Event-Driven VFX, Particle System
- thousands of particles → GPU Particles, Particle LOD, VAT
- less repetitive effects → Perlin Noise, Simplex Noise, Domain Warping

## 15 World building
- open world → World Partition, Chunk Streaming, HLOD
- automatic layout → PCG, WFC, Perlin Noise
- natural mountains → Terrain Heightfield, Hydraulic Erosion, Thermal Erosion
- caves → Voxel Terrain, SDF, Marching Cubes
- different regions → Biome Generation, Procedural Foliage
- natural forest → Poisson-Disk Sampling, Scatter Systems, L-Systems
- roads and rivers → Spline-Based Generation
- modular city → Modular Environment Design, Kitbashing, PCG
- grass everywhere / looks flat → Geometry-Based Foliage, Procedural Foliage, GPU Instancing, WPO
- terrain transitions → Terrain Splatmaps, Height-Based Blending, Slope-Based Blending
- seamless loading → Level Streaming, Chunk Streaming, Data Layers
- coordinate precision → Floating Origin, LWC
- real location → Photogrammetry, LiDAR, Point Clouds

## 16 Performance
- more FPS → CPU Profiling, GPU Profiling, LOD, GPU Instancing
- stutter → PSO Precaching, Shader Precompilation, Frame Pacing
- many objects → GPU Instancing, ISM / HISM, MDI
- avoid rendering unseen geometry → Occlusion Culling, Frustum Culling
- objects disappear unexpectedly → Frame Capture, Frustum Culling, Occlusion Culling; inspect bounds and visibility flags before changing settings
- CPU overhead → Draw Call Batching, Job System, GPU-Driven Rendering
- GPU overhead → VRS, Shader Optimization, DRS
- VRAM → Texture Streaming, Resource Aliasing, VRAM Budgeting
- expensive grass → ISM / HISM, LOD, Overdraw Reduction, Impostors
- large worlds → HLOD, Distance Culling, World Partition
- expensive transparency → Overdraw Reduction, Particle LOD
- mobile efficiency → Tile-Based Rendering, Forward Rendering, ASTC
- stable frame times → Frame-Time Budget, Frame Pacing, DRS
- shader execution → Wave Intrinsics, SER, Occupancy Optimization

## 17 Ray-tracing internals
- ray tracing faster → BVH, BLAS, TLAS, SER
- moving objects → BVH Refit, BVH Rebuild
- path tracing noise → MIS, NEE, Importance Sampling, SPP
- bounce cost → Russian Roulette, NRC
- ray-traced foliage → OMM, BLAS
- detailed geometry → Mesh Clustering, DMM, RTX Mega Geometry
- AI acceleration → Tensor Cores, XMX
- custom ray effects → Ray Query, Ray Generation Shader, Closest-Hit Shader, Any-Hit Shader, SBT

## 18 Gameplay and AI
- NPCs should adapt choices → Behavior Trees, GOAP, Utility AI; define the observable decision first
- NPC memory → Blackboard, State Management
- enemies navigate → NavMesh, A*, EQS
- crowds → Crowd Simulation, RVO, ORCA, Flow Fields
- flocking → Boids, Steering Behaviors
- decisions → Utility AI, GOAP, FSM
- many entities → ECS, DOD, SoA, Mass Entity, DOTS
- modular systems → Component-Based Architecture, Event Bus
- reusable abilities → GAS, Gameplay Tags
- maintainable logic → FSM, HFSM, Dependency Injection
- repeated spawning → Object Pooling
- parallel systems → Job System, Task Graph

## 19 Multiplayer
- add multiplayer → Client-Server Architecture, Replication, RPC
- friends host → Listen Server, P2P
- cheating prevention → Server Authority, Server-Side Validation
- smooth remote movement → Snapshot Interpolation, Update Rate; inspect packet arrival and animation
- my own movement responds late online → Input Latency, Client-Side Prediction, Server Reconciliation
- delay → Client-Side Prediction, Rollback Netcode, Lag Compensation
- rubberbanding → Server Reconciliation, State Synchronization
- bandwidth → Delta Compression, Quantization, Interest Management
- many players → Network Relevancy, Network Dormancy, Interest Management
- host disconnects → Host Migration, Dedicated Server
- no port forwarding → NAT Traversal, Relay Server
- consistent multiplayer physics → Deterministic Physics, Lockstep Simulation

## 20 Audio
- immersive sound → Spatial Audio, HRTF, Binaural Audio
- material footsteps → Surface-Based Footsteps, Foley
- room acoustics → Reverb Zones, Convolution Reverb
- blocked sound → Audio Occlusion, Audio Obstruction
- propagation → Acoustic Ray Tracing, Sound Diffraction
- distance → Distance Attenuation
- passing vehicles → Doppler Effect
- responsive music → Adaptive Music, Vertical Remixing, Horizontal Resequencing
- dynamic sound → Procedural Audio, Granular Synthesis, MetaSounds
- mixing → Dynamic Range Compression, Audio Ducking, Audio Bus
- many sounds → Audio Voice Virtualization
- audio pipeline → Wwise, FMOD, RTPC

## 21 UI and accessibility
- cleaner UI → HUD, Responsive Layout, Anchoring, Visual Hierarchy
- all resolutions → DPI Scaling, Responsive Layout
- interface in world → Diegetic UI, Spatial UI
- sharp text → SDF Fonts, MSDF Fonts
- scalable graphics → Nine-Slice Scaling
- controller → Input Abstraction, Focus Navigation
- customize controls → Input Remapping
- stick drift → Deadzone
- tactile feedback → Haptic Feedback
- languages → Localization
- accessibility → Screen Reader Support, Color Vision Accessibility

## 22 Production
- move models between tools → FBX, glTF, GLB, USD / OpenUSD
- share complex scenes → USD / OpenUSD, MaterialX
- animation caches → Alembic / ABC, FBX
- high-quality render interchange → OpenEXR, OCIO
- automate assets → HDA, Asset Import Pipeline, Headless Execution
- agent tool integration → MCP, Headless Execution
- collaborate → Git LFS, Perforce / Helix Core, Version Control
- automatic builds → CI/CD
- runtime assets → Cooking, Asset Bundling
- broken assets → Asset Validation, Asset Dependency Graph
- build speed → DDC, Content Hashing
- reproducibility → Reproducible Builds, Version Control

## 23 QA
- why slow → CPU Profiling, GPU Profiling, Frame Capture
- identify bottleneck → CPU-Bound, GPU-Bound, Memory-Bound
- rendering errors → RenderDoc, PIX, NVIDIA Nsight
- engine performance → Unreal Insights, Unity Profiler
- increasing memory → Memory Leak, Memory Leak Detection
- concurrency crashes → Race Condition, Deadlock
- broken features → Regression Testing
- visual quality → Visual Regression Testing, Golden Master Testing
- automated game testing → Automated Playtesting, Functional Testing
- capacity → Stress Testing
- long-duration stability → Soak Testing
- live diagnostics → Telemetry, Crash Dump
- quality targets → Performance Budget, Frame Time, P99 Latency

## 24 Technical art
- looks generic or AI-generated → Art Direction, Shape Language, Material Consistency, Reference Matching
- preserve style → Visual Style Constraints, Reference Matching
- recognizable characters → Silhouette Design, Shape Language
- empty environment → Environmental Composition, Negative Space, Asset Distribution; preserve intentional breathing room
- inconsistent assets → Texel Density, Material Consistency, Scale Consistency
- visual clutter → Visual Hierarchy, Contrast Control, Detail Distribution
- character separation → Rim Lighting, Silhouette Design, Color Contrast
- handmade appearance → Controlled Asymmetry, Procedural Variation
- polished low-poly → Weighted Normals, Beveling, Stylized PBR
- living world → Secondary Animation, Event-Driven VFX, Spatial Audio, NPC Routines, Environmental Cues
- professional cohesion → Art Direction, Visual Hierarchy, Technical Consistency

## 25 — Game feel
- hits lack punch → Hit Stop
- jump just before landing gets lost → Input Buffering
- jump right after the edge fails → Coyote Time
- impacts need a visible jolt → Screen Shake

## 26 — Player movement
- takes too long to get going → Acceleration Curves
- keeps sliding after release → Deceleration
- cannot steer a jump → Air Control
- bounces down slopes → Ground Snapping

## 27 — Camera systems
- camera follows too slowly → Camera Damping
- cannot see where I am going → Look Ahead
- camera passes through walls → Camera Collision
- third person camera needs a flexible boom → Spring Arm

## 28 — Interaction design
- players miss usable handles → Affordance
- can pick things up from too far → Interaction Radius
- same button should open or pick up → Contextual Interaction
- choices need consequences → Feedback Loops

## 29 — Level design
- test the route before making art → Greyboxing
- players cannot see the next room → Sightlines
- every corridor looks alike → Landmarks
- main route gets lost → Critical Path
- hard to understand the layout → Spatial Readability

## 30 — Game design
- what keeps players playing → Core Gameplay Loop
- features feel unrelated → Gameplay Pillars
- let players invent solutions → Emergent Gameplay
- villagers stand around all day → NPC Routines

## 31 — Progression and economy
- where does gold enter play → Resource Faucets
- gold piles up forever → Resource Sinks
- later levels take forever → Progression Curves
- too long between rewards → Reward Schedules

## 32 — Player experience
- too much to remember at once → Cognitive Load
- players overlook settings → Discoverability
- new players are lost → Onboarding
- sudden difficulty spike → Difficulty Curves

## 33 — Animation principles
- swing starts without warning → Anticipation
- everything stops at once → Follow Through
- bounce feels rigid → Squash and Stretch
- poses barely read → Exaggeration

## 34 — Visual composition
- everything blends in grayscale → Value Structure
- nowhere to look → Focal Points
- need breathing room → Negative Space
- draw the eye toward the exit → Leading Lines

## 35 — Environmental storytelling
- room feels unoccupied → Set Dressing
- show what happened without dialogue → Visual Narrative
- props look randomly sprinkled → Prop Clustering
- hint that someone was here → Environmental Cues

## 36 — Procedural design
- never place doors behind furniture → Constraint-Based Generation
- recreate this generated map → Seed Management
- random rooms sometimes unreachable → Spatial Validation

## Context examples (conditional, never blanket rules)
- Static low-poly room: consider Baked GI, Lightmaps, SSAO if available. Preserve faceting; do not assume low-end hardware.
- Dynamic stylized scene: consider SSGI, Contact Shadows, Area Lights; preserve palette and silhouettes.
- High-fidelity dynamic desktop: consider RTGI or engine-specific GI, RT Shadows or shadow maps after profiling. Do not prescribe redundant GI systems.
- Mobile constrained scene: consider Lightmaps, Light Probes, simplified Shadow Mapping, subject to engine support.
- Unspecified project: give conditional alternatives or ask a targeted question only if project inspection and available evidence cannot resolve a material uncertainty.
