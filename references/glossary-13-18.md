# Technical glossary — categories 13–18

## 13 — Physics, collision & simulation
| Term | Used for | Description |
|---|---|---|
| Physics Materials | Contact response | Configures friction and restitution behavior. |
| Gravity | Physics | Acceleration field acting on simulated bodies. |
| Rigid Body Dynamics | Solid-object physics | Simulates non-deforming bodies. |
| Soft Body Dynamics | Deformation | Simulates bodies changing shape under forces. |
| PBD | Stable simulation | Position-Based Dynamics corrects particle positions to enforce constraints. |
| XPBD | Constraint simulation | Extends PBD with compliance-aware constraints. |
| FEM | Deformation | Finite Element Method discretizes material behavior. |
| MPM | Complex materials | Material Point Method combines particles and grids. |
| SPH | Fluids | Smoothed Particle Hydrodynamics approximates fluids with interacting particles. |
| FLIP | Fluids | Combines particle representation and grid solving. |
| PIC | Fluids | Transfers physical quantities between particles and grids. |
| Cloth Simulation | Fabric | Simulates flexible fabric under constraints. |
| Hair Simulation | Hair movement | Simulates strands or guides. |
| FEM Fracture | Destruction | Models failure with finite elements. |
| Voronoi Fracturing | Destruction | Divides geometry into irregular cells. |
| Destruction Simulation | Dynamic environments | Models structural breakage and debris. |
| Friction | Contact | Resistance to relative surface movement. |
| Restitution | Impacts | Ratio of relative normal separation to approach speed. |
| CCD (Continuous Collision Detection) | Fast collisions | Detects collisions along trajectories between simulation steps. |
| Discrete Collision Detection | Collision | Tests individual simulation states. |
| Broad Phase | Collision optimization | Finds potentially intersecting pairs. |
| Narrow Phase | Accurate collision | Computes detailed contacts. |
| AABB | Bounding geometry | Axis-aligned bounding box. |
| OBB | Bounding geometry | Oriented bounding box. |
| Convex Hull | Collision geometry | Smallest convex region enclosing points. |
| Convex Decomposition | Complex collisions | Approximates concave geometry with convex components. |
| BVH | Acceleration | Hierarchy of bounding volumes. |
| GJK | Convex collision | Determines intersection or distance between convex shapes. |
| EPA | Penetration | Estimates penetration depth and direction. |
| SAT | Collision | Uses separating axes to test convex intersections. |
| Raycast | Queries | Tests intersections along a ray. |
| Spherecast | Queries | Sweeps a sphere through space. |
| Capsulecast | Queries | Sweeps a capsule through space. |
| Shape Sweep | Queries | Tests a moving shape for collision. |
| Trigger Volume | Interaction | Detects overlaps without requiring physical contact. |
| Collision Channels | Filtering | Categorizes collision and overlap interactions. |
| Collision Matrix | Filtering | Configures collision relationships. |
| Constraint Solver | Physics | Enforces joints and contacts. |
| Physics Substepping | Stability | Adds physics steps within frame intervals. |
| Fixed Timestep | Consistency | Updates simulation at fixed intervals. |
| Deterministic Physics | Reproducibility | Produces consistent outcomes under specified equivalent conditions. |
| Chaos Physics | Physics | Unreal Engine physics and destruction framework. |
| PhysX | Physics | NVIDIA physics SDK. |
| Havok | Physics | Commercial simulation middleware. |
| Jolt Physics | Physics | Multithreaded rigid-body physics library. |
| Buoyancy | Floating | Upward force from fluid displacement. |
| Aerodynamic Drag | Resistance | Models air resistance. |
| Suspension Simulation | Vehicles | Models springs, damping and wheel contacts. |
| PID Controller | Control | Proportional, integral and derivative feedback. |
## 14 — VFX, particles & procedural effects
| Term | Used for | Description |
|---|---|---|
| VFX | Visual effects | Visual representation of events and phenomena. |
| Particle System | Effects | Manages simulated visual elements. |
| GPU Particles | Large effects | Simulates particles on GPU. |
| CPU Particles | Gameplay effects | Simulates particles on CPU. |
| Niagara | VFX | Unreal programmable effects framework. |
| VFX Graph | VFX | Unity graph-based visual effects system. |
| Sprite Particles | Lightweight effects | Renders image-based particles. |
| Mesh Particles | 3D effects | Renders particles as meshes. |
| Ribbon Particles | Trails | Connects particle positions into strips. |
| Flipbook Animation | Effects animation | Samples sequential texture frames. |
| SubUV Animation | Effects animation | Selects texture-sheet regions. |
| Vector Fields | Movement | Represents spatial directions and forces. |
| Curl Noise | Organic flow | Produces divergence-free procedural flow. |
| Perlin Noise | Variation | Smooth gradient noise. |
| Simplex Noise | Variation | Gradient noise on simplex lattices. |
| Worley Noise | Cellular patterns | Uses distances to spatial feature points. |
| FBM | Fractal detail | Combines noise octaves at different scales. |
| Domain Warping | Procedural variation | Distorts sampling coordinates. |
| Dissolve Shader | Disappearance | Progressively discards or transforms material regions. |
| Distortion Shader | Heat and energy | Offsets image or texture sampling. |
| Decals | Surface effects | Applies localized material information. |
| DBuffer Decals | Material modification | Stores decal contributions for later shading. |
| Trail Rendering | Motion | Generates geometry following moving objects. |
| Lightning Procedural Generation | Electrical effects | Constructs irregular branching paths. |
| Metaballs | Organic shapes | Smoothly blends implicit surfaces. |
| VAT | Efficient animation | Stores vertex motion in textures. |
| Particle LOD | Optimization | Reduces particle complexity based on importance. |
| Event-Driven VFX | Feedback | Triggers effects from gameplay events. |
## 15 — World building, terrain & procedural generation
| Term | Used for | Description |
|---|---|---|
| PCG | World creation | Procedural Content Generation uses algorithms and authored rules. |
| Terrain Heightfield | Terrain | Represents elevation on a 2D grid. |
| Voxel Terrain | Volumetric terrain | Supports caves and overhangs. |
| Clipmaps | Terrain rendering | Maintains nested resolution regions around a viewpoint. |
| Quadtree | Spatial subdivision | Recursively divides 2D regions into four. |
| Octree | Spatial subdivision | Recursively divides 3D regions into eight. |
| Spatial Partitioning | World management | Organizes spatially related data. |
| World Partition | Open worlds | Unreal grid-based world streaming framework. |
| Level Streaming | Memory efficiency | Loads and unloads environment sections. |
| Chunk Streaming | Procedural worlds | Generates or loads spatial segments. |
| Data Layers | World states | Groups content for controlled activation. |
| Floating Origin | Precision | Repositions origin to reduce numerical errors. |
| LWC | Large worlds | Higher-precision coordinates or related precision techniques. |
| Biome Generation | Environments | Assigns characteristics by ecological and spatial rules. |
| Erosion Simulation | Terrain | Models geological alteration. |
| Hydraulic Erosion | Terrain | Models water and sediment transport. |
| Thermal Erosion | Terrain | Redistributes material according to slope stability. |
| Poisson-Disk Sampling | Asset placement | Distributes points with minimum separation. |
| Blue Noise Sampling | Sampling | Reduces low-frequency distribution patterns. |
| Scatter Systems | Vegetation and props | Distributes assets using placement rules. |
| Spline-Based Generation | Roads and rivers | Generates assets or geometry along curves. |
| WFC | Layouts | Wave Function Collapse satisfies adjacency constraints. |
| L-Systems | Botanical generation | Recursive grammar for branching structures. |
| BSP | Layouts | Binary space partitioning divides space using planes. |
| Modular Environment Design | Reusable assets | Constructs environments with compatible pieces. |
| Kitbashing | Asset assembly | Combines existing components into new structures. |
| Grid Snapping | Alignment | Aligns transforms to increments. |
| Terrain Splatmaps | Materials | Stores terrain blending weights. |
| Slope-Based Blending | Materials | Selects materials by terrain slope. |
| Height-Based Blending | Materials | Blends materials using elevation or height information. |
| Procedural Foliage | Vegetation | Generates foliage by environmental rules. |
| Photogrammetry | Capture | Reconstructs geometry from overlapping images. |
| LiDAR | Capture | Measures distances using emitted light pulses. |
| Point Clouds | Spatial data | Stores collections of 3D points. |
## 16 — Rendering optimization & GPU performance
| Term | Used for | Description |
|---|---|---|
| Occupancy Optimization | GPU performance | Balances register, memory and thread usage for useful parallelism. |
| Overdraw Reduction | Performance | Reduces repeated shading of overlapping fragments. |
| Shader Optimization | Performance | Reduces shader cost without violating visual requirements. |
| Frustum Culling | Visibility | Excludes objects outside viewing volume. |
| Occlusion Culling | Visibility | Excludes hidden geometry. |
| Backface Culling | Visibility | Excludes faces oriented away from the view. |
| Distance Culling | Visibility | Excludes objects beyond distance thresholds. |
| GPU Culling | Scalability | Executes visibility decisions on GPU. |
| Hi-Z / HZB | Occlusion testing | Uses hierarchical depth information. |
| PVS | Visibility | Potentially visible set of regions or objects. |
| VRS | Shading efficiency | Variable Rate Shading changes shading frequency. |
| Foveated Rendering | XR optimization | Concentrates quality in focal regions. |
| Eye-Tracked Foveation | XR optimization | Adjusts quality according to measured gaze. |
| Draw Call | Rendering | Command requesting rendering. |
| Draw Call Batching | CPU optimization | Combines compatible submissions. |
| Static Batching | Optimization | Combines compatible stationary geometry. |
| Dynamic Batching | Optimization | Groups compatible geometry at runtime. |
| Indirect Drawing | GPU rendering | Reads drawing parameters from GPU-accessible buffers. |
| MDI | Submission | Multi-Draw Indirect executes multiple indirect commands. |
| Overdraw | Pixel overhead | Repeated shading of overlapping pixels. |
| Early-Z | Fragment efficiency | Rejects occluded fragments before expensive shading. |
| Z-Prepass | Depth efficiency | Establishes depth before shading. |
| Depth Priming | Shading efficiency | Reuses established depth to reduce redundant shading. |
| Mip Bias | Texture quality | Offsets mip level selection. |
| Sampler Feedback | Streaming | Records texture sampling requirements. |
| Mesh Simplification | Geometry efficiency | Reduces complexity while preserving shape. |
| Triangle Budget | Performance | Defines allowable geometry complexity. |
| Shader Complexity | Performance | Estimates shader computational demands. |
| Shader Permutations | Specialization | Produces shader variants for feature combinations. |
| PSO | Rendering | Pipeline State Object encapsulates pipeline configuration. |
| PSO Precaching | Stutter reduction | Prepares pipeline configurations before use. |
| Shader Precompilation | Stutter reduction | Compiles required shaders ahead of runtime use. |
| Shader Warmup | Stability | Prepares shaders or pipelines ahead of expected workloads. |
| SER | Ray-tracing efficiency | Shader Execution Reordering improves execution coherence on supported hardware. |
| Wave Intrinsics | Parallel optimization | Operations between shader execution lanes. |
| SIMD | Parallel processing | Executes an instruction across multiple data elements. |
| SIMT | GPU execution | Groups threads executing related instructions. |
| Warp / Wavefront | GPU execution | Scheduled groups of shader threads. |
| Warp Divergence | GPU performance | Execution lanes follow different control flow. |
| GPU Occupancy | GPU utilization | Active execution resources relative to capacity. |
| Memory Coalescing | Memory efficiency | Combines memory accesses into efficient transactions. |
| Tile-Based Rendering | Mobile efficiency | Processes screen tiles to reduce memory traffic. |
| Resource Aliasing | Memory efficiency | Shares allocations across nonoverlapping resource lifetimes. |
| VRAM Budgeting | Memory stability | Controls graphics allocations against available memory. |
| Frame Pacing | Smoothness | Maintains consistent presentation intervals. |
| Frame-Time Budget | Performance | Defines available time per frame. |
## 17 — Hardware acceleration & ray-tracing internals
| Term | Used for | Description |
|---|---|---|
| RT Cores | Ray tracing | NVIDIA ray traversal and intersection hardware. |
| Tensor Cores | Neural graphics | NVIDIA matrix computation hardware. |
| Ray Accelerators | Ray tracing | AMD ray-intersection acceleration hardware. |
| XMX | Matrix acceleration | Intel matrix processing hardware. |
| BLAS | Acceleration | Bottom-level structure describing geometry. |
| TLAS | Acceleration | Top-level structure describing instances. |
| BVH Traversal | Ray intersections | Searches hierarchical bounding structures. |
| BVH Refit | Dynamic ray tracing | Updates bounds without fully rebuilding topology. |
| BVH Rebuild | Acceleration | Regenerates hierarchy topology. |
| Ray Query | Flexible ray tracing | Performs inline ray-tracing queries. |
| Ray Generation Shader | Ray tracing | Defines ray generation and related processing. |
| Closest-Hit Shader | Shading | Processes closest accepted intersection. |
| Any-Hit Shader | Filtering | Evaluates candidate intersections. |
| Miss Shader | Background | Handles rays without accepted hits. |
| SBT | Shader selection | Shader Binding Table associates geometry and ray types with records. |
| SPP | Quality | Number of samples per pixel. |
| Ray Bounce | Light transport | Subsequent ray interaction. |
| Russian Roulette | Path optimization | Probabilistic path termination with proper weighting. |
| MIS | Sampling efficiency | Multiple Importance Sampling combines strategies. |
| NEE | Direct light | Next Event Estimation explicitly samples light contributions. |
| OMM | Alpha geometry | Opacity Micromaps classify opacity regions for intersection decisions. |
| DMM | Geometry detail | Displaced Micro-Meshes compactly represent subdivided displacement. |
| RTX Mega Geometry | Complex geometry | NVIDIA scalable detailed ray-traced geometry technology. |
| Monte Carlo Integration | Light transport | Estimates integrals through statistical sampling. |
| Importance Sampling | Efficiency | Concentrates sampling according to expected contribution. |
## 18 — Engine architecture, gameplay & agent systems
| Term | Used for | Description |
|---|---|---|
| State Management | Gameplay consistency | Maintains and updates application or simulation state. |
| ECS | Scalable architecture | Entity Component System separates identity, data and processing. |
| DOD | Runtime efficiency | Data-Oriented Design optimizes data access and processing. |
| OOP | Architecture | Object-Oriented Programming organizes data and behavior in objects. |
| SoA | Data efficiency | Structure of Arrays stores attributes in separate arrays. |
| AoS | Data organization | Array of Structures stores complete records together. |
| Event Bus | Communication | Distributes events between decoupled systems. |
| Observer Pattern | Reactive systems | Notifies subscribers of state changes. |
| Object Pooling | Optimization | Reuses objects to reduce allocations. |
| Dependency Injection | Modularity | Supplies dependencies externally. |
| FSM | Behavior | Finite State Machine defines states and transitions. |
| HFSM | Behavior | Hierarchical finite state machine nests states. |
| Behavior Trees | Game AI | Hierarchical decision and execution structure. |
| Blackboard | Shared AI state | Stores decision-making information. |
| GOAP | AI planning | Goal-Oriented Action Planning finds actions satisfying goals. |
| Utility AI | Decisions | Scores actions by contextual utility. |
| HTN | Planning | Hierarchical Task Network decomposes goals. |
| EQS | Spatial decisions | Unreal Environment Query System evaluates spatial queries. |
| NavMesh | Navigation | Polygonal representation of traversable regions. |
| Navigation Graph | Pathfinding | Represents traversable connections. |
| A* | Pathfinding | Searches using accumulated and estimated cost. |
| Dijkstra's Algorithm | Pathfinding | Finds shortest paths with nonnegative edge weights. |
| Flow Fields | Crowd navigation | Provides shared directional guidance. |
| RVO | Avoidance | Reciprocal Velocity Obstacles coordinates agent velocities. |
| ORCA | Avoidance | Optimal Reciprocal Collision Avoidance computes velocity constraints. |
| Steering Behaviors | Movement | Produces motion via behavioral direction rules. |
| Boids | Flocking | Models separation, alignment and cohesion. |
| Crowd Simulation | NPCs | Coordinates many agents. |
| GOAP Planner | Planning | Searches sequences transforming world state toward goals. |
| Spatial Hashing | Queries | Maps spatial regions to hash lookup structures. |
| Job System | Parallel CPU | Distributes tasks among workers. |
| Task Graph | Parallel processing | Organizes task dependencies. |
| Gameplay Tags | State categorization | Structured identifiers for gameplay properties. |
| GAS | Abilities | Unreal Gameplay Ability System. |
| Mass Entity | Simulation | Unreal data-oriented entity framework. |
| DOTS | Architecture | Unity Data-Oriented Technology Stack. |
| Component-Based Architecture | Modularity | Composes behavior from reusable components. |
| Fixed Update | Simulation | Executes logic at fixed intervals. |
| Tick Management | Performance | Controls periodic updates. |
