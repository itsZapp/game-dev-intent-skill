# Technical glossary — categories 19–24

## 19 — Multiplayer, networking & distributed simulation
| Term | Used for | Description |
|---|---|---|
| Client-Server Architecture | Multiplayer | Separates clients from server-side game services. |
| P2P | Distributed multiplayer | Peers communicate directly or through relays. |
| Dedicated Server | Hosting | Runs simulation independently of participating clients. |
| Listen Server | Player hosting | Participating client also hosts server functions. |
| Server Authority | State integrity | Server controls authoritative gameplay decisions. |
| Client Authority | Responsiveness | Client controls designated state subject to validation. |
| Replication | Synchronization | Distributes relevant game state. |
| RPC | Network actions | Remote Procedure Call requests remote function execution. |
| State Synchronization | Consistency | Transfers simulation state between participants. |
| Snapshot Interpolation | Smooth movement | Interpolates received state snapshots. |
| Client-Side Prediction | Responsiveness | Predicts local outcomes before confirmation. |
| Server Reconciliation | Correction | Corrects predictions using authoritative state. |
| Rollback Netcode | Responsiveness | Rewinds and resimulates after corrected inputs. |
| Lockstep Simulation | Multiplayer consistency | Advances simulation using synchronized input sequences. |
| Lag Compensation | Fair interactions | Accounts for latency in interaction evaluation. |
| Tick Rate | Server frequency | Frequency of simulation steps. |
| Update Rate | Synchronization | Frequency of state transmission. |
| Interest Management | Scalability | Sends state only to relevant participants. |
| Network Relevancy | Bandwidth | Determines whether an object needs replication. |
| Network Dormancy | Bandwidth | Reduces updates for unchanged objects. |
| Delta Compression | Bandwidth | Sends differences from a baseline. |
| Quantization | Data reduction | Encodes values using reduced precision. |
| UDP | Transport | Connectionless transport without built-in ordered reliability. |
| TCP | Transport | Reliable ordered byte-stream protocol. |
| QUIC | Transport | Encrypted multiplexed transport over UDP. |
| WebRTC | Real-time communication | Real-time media and data communication. |
| NAT Traversal | Connectivity | Establishes connections across address translation boundaries. |
| Relay Server | Connectivity | Forwards traffic when direct connections are unavailable or unsuitable. |
| Matchmaking | Sessions | Groups players according to matchmaking requirements. |
| Host Migration | Continuity | Transfers hosting responsibilities. |
| Network Serialization | Transmission | Encodes game data for transport. |

## 20 — Audio, acoustics & sound design
| Term | Used for | Description |
|---|---|---|
| Spatial Audio | Immersion | Positions audio in a spatial environment. |
| HRTF | Binaural localization | Models filtering from listener head and ear geometry. |
| Binaural Audio | Headphones | Represents ear-specific spatial sound. |
| Ambisonics | Sound fields | Encodes directional sound using spherical harmonics. |
| Object-Based Audio | Dynamic sound | Represents sounds as spatial audio objects. |
| Audio Occlusion | Obstruction | Attenuates or filters sounds blocked by geometry. |
| Audio Obstruction | Partial blockage | Models partial interference with sound propagation. |
| Acoustic Ray Tracing | Acoustics | Estimates sound propagation using geometric rays. |
| Sound Diffraction | Around-corner audio | Approximates bending around obstacles. |
| Convolution Reverb | Acoustics | Applies an impulse response to audio. |
| Algorithmic Reverb | Acoustics | Synthesizes reverberation mathematically. |
| Impulse Response | Acoustic characterization | Represents response to a short excitation. |
| Reverb Zones | Environment | Defines spatial regions with different reverb. |
| Distance Attenuation | Spatial volume | Reduces sound intensity with distance. |
| Doppler Effect | Moving sources | Models frequency change from relative motion. |
| DSP | Processing | Digital Signal Processing transforms audio signals. |
| Audio Ducking | Prioritization | Reduces competing audio levels. |
| Sidechain Compression | Mixing | Controls compression using another signal. |
| Dynamic Range Compression | Consistency | Reduces differences between quiet and loud signals. |
| Audio Bus | Routing | Groups signals into shared processing paths. |
| Procedural Audio | Generated sound | Synthesizes audio from rules and runtime parameters. |
| Granular Synthesis | Sound generation | Constructs audio from small overlapping fragments. |
| RTPC | Responsive sound | Maps runtime parameters to audio properties, notably Wwise. |
| Foley | Interaction sound | Represents physical actions and movement. |
| Surface-Based Footsteps | Material-specific sounds | Selects sounds by contacted surface. |
| Audio Voice Virtualization | Performance | Reduces processing of inaudible or low-priority voices. |
| Adaptive Music | Responsive soundtrack | Changes music based on gameplay state. |
| Vertical Remixing | Music | Adds or removes synchronized layers. |
| Horizontal Resequencing | Music | Transitions between authored segments. |
| Wwise | Middleware | Interactive audio authoring and runtime tools. |
| FMOD | Middleware | Interactive audio design and playback tools. |
| MetaSounds | Procedural audio | Unreal programmable audio processing framework. |

## 21 — UI, UX & accessibility
| Term | Used for | Description |
|---|---|---|
| HUD | Gameplay information | Displays information during gameplay. |
| Diegetic UI | Immersion | Presents interface elements within the fictional world. |
| Non-Diegetic UI | Screen interfaces | Presents information outside the fictional world. |
| Spatial UI | 3D interfaces | Places interface elements in virtual space. |
| Immediate Mode UI | Tools | Reconstructs interface definitions during update or rendering. |
| Retained Mode UI | Persistent interfaces | Maintains interface structures between updates. |
| DPI Scaling | Display adaptation | Scales interfaces according to density and rules. |
| Responsive Layout | Adaptability | Reorganizes interface based on available space. |
| Anchoring | Positioning | Maintains relationships to layout boundaries. |
| Nine-Slice Scaling | Graphics | Resizes images while preserving corners and edges. |
| SDF Fonts | Scalable text | Uses distance fields to render text sharply. |
| MSDF Fonts | Scalable text | Uses multichannel distance fields to preserve corners. |
| Input Remapping | Accessibility | Allows custom input bindings. |
| Input Abstraction | Device support | Maps physical inputs to logical actions. |
| Deadzone | Analog filtering | Ignores input within a threshold. |
| Haptic Feedback | Tactile feedback | Produces tactile responses on supported devices. |
| Focus Navigation | Accessibility | Moves focus between interactive elements. |
| Localization | Languages | Adapts content for target languages and regions. |
| Screen Reader Support | Accessibility | Exposes interface information to assistive technology. |
| Color Vision Accessibility | Accessibility | Avoids dependence on difficult-to-distinguish color combinations. |

## 22 — Asset formats, interoperability & production pipelines
| Term | Used for | Description |
|---|---|---|
| USD / OpenUSD | Scene interchange | Describes composable layered 3D scenes and assets. |
| USDZ | Portable USD | Packages compatible USD data and resources. |
| USDA | Readable USD | Text USD representation. |
| USDC | Binary USD | Compact binary USD representation. |
| FBX | Asset interchange | Format commonly used for meshes, skeletons and animation. |
| OBJ | Geometry interchange | Text polygonal geometry format. |
| glTF | Runtime delivery | Standard for efficient 3D asset transmission and loading. |
| GLB | Packaging | Binary glTF container. |
| Alembic / ABC | Animation caches | Exchanges sampled animated geometry and scene data. |
| COLLADA | Interchange | XML-based 3D asset format. |
| STL | Geometry | Represents triangulated surface geometry. |
| PLY | Scans and meshes | Stores geometry and point clouds with attributes. |
| OpenEXR | HDR imagery | High-precision multichannel image format. |
| DDS | GPU textures | Stores compressed textures and mip levels. |
| Asset Import Pipeline | Preparation | Converts source assets to runtime-compatible resources. |
| Asset Validation | Quality | Checks assets against requirements. |
| Cooking | Runtime preparation | Converts development assets to target runtime formats. |
| Asset Bundling | Distribution | Groups resources for loading or delivery. |
| DDC | Build acceleration | Derived Data Cache stores processed asset data, notably Unreal. |
| HDA | Reuse | Houdini Digital Asset packages procedural networks and parameters. |
| DCC | Production | Digital Content Creation tools. |
| PDM | Management | Product Data Management organizes asset versions and related data. |
| Version Control | Collaboration | Records and manages changes to files. |
| Git LFS | Large assets | Stores large binary files outside ordinary Git objects. |
| Perforce / Helix Core | Large projects | Version-control system used for game assets and code. |
| CI/CD | Automation | Continuous integration and delivery/deployment workflows. |
| Headless Execution | Agent automation | Executes tasks without a graphical interface. |
| MCP | Tool integration | Model Context Protocol standardizes model connections to tools and context. |
| Asset Dependency Graph | Pipeline | Represents dependencies between assets and outputs. |
| Content Hashing | Integrity | Identifies data by calculated hash. |
| Reproducible Builds | Reliability | Produces equivalent outputs from controlled inputs. |

## 23 — Profiling, testing & quality assurance
| Term | Used for | Description |
|---|---|---|
| CPU Profiling | Optimization | Measures CPU execution costs and workload distribution. |
| GPU Profiling | Optimization | Measures GPU timing and utilization. |
| Frame Capture | Analysis | Records graphics commands and resources for a frame. |
| Flame Graph | Visualization | Represents hierarchical execution costs. |
| RenderDoc | Debugging | Captures and inspects graphics commands and resources. |
| PIX | Profiling | Microsoft graphics debugging and analysis tool. |
| NVIDIA Nsight | GPU development | NVIDIA profiling and debugging family. |
| Radeon GPU Profiler | GPU analysis | AMD supported GPU workload analysis. |
| Unreal Insights | Profiling | Analyzes Unreal runtime traces. |
| Unity Profiler | Profiling | Measures Unity runtime performance. |
| FPS | Throughput | Frames produced or displayed per second. |
| Frame Time | Performance | Time required to process or present a frame. |
| 1% Lows | Consistency | Summarizes slowest portion of frame samples; methodology varies. |
| P99 Latency | Consistency | Latency at or below which 99% of observations fall. |
| Input Latency | Responsiveness | Delay from input to relevant response. |
| MTP | XR | Motion-to-photon delay between movement and visible response. |
| CPU-Bound | Bottlenecks | CPU limits workload throughput. |
| GPU-Bound | Bottlenecks | GPU limits workload throughput. |
| Memory-Bound | Bottlenecks | Memory access limits execution. |
| Memory Leak | Stability | Unnecessarily retained allocations or resources. |
| Race Condition | Concurrency | Incorrect dependence on execution order. |
| Deadlock | Concurrency | Tasks wait indefinitely on each other. |
| Unit Testing | Validation | Tests individual components. |
| Integration Testing | Validation | Tests interactions between components. |
| Functional Testing | Gameplay quality | Verifies expected feature behavior. |
| Regression Testing | Stability | Detects previously working functionality broken by changes. |
| Visual Regression Testing | Visual quality | Compares renders against approved references. |
| Golden Master Testing | Output quality | Compares outputs against an established baseline. |
| Automated Playtesting | Gameplay testing | Exercises gameplay using scripts or agents. |
| Fuzz Testing | Robustness | Supplies varied or unexpected inputs. |
| Stress Testing | Capacity | Tests under demanding workloads. |
| Soak Testing | Stability | Tests over extended periods. |
| Telemetry | Monitoring | Collects runtime metrics and behavior. |
| Crash Dump | Diagnosis | Captures process state associated with a crash. |
| Performance Budget | Constraints | Defines allowable resource consumption. |

## 24 — Technical art & artistic consistency (added category)
| Term | Used for | Description |
|---|---|---|
| Art Direction | Visual identity | Establishes coherent visual goals and constraints. |
| Shape Language | Visual identity | Uses consistent shape families to communicate character and function. |
| Material Consistency | Artistic coherence | Maintains compatible material response and detail conventions. |
| Visual Style Constraints | Style preservation | Defines permissible visual choices and prohibited departures. |
| Reference Matching | Asset quality | Compares assets to approved references and acceptance criteria. |
| Silhouette Design | Readability | Makes forms recognizable through outlines. |
| Environmental Composition | World readability | Organizes spatial elements to support hierarchy and navigation. |
| Asset Distribution | Environment density | Places assets with intentional spacing and variation. |
| Scale Consistency | Coherence | Maintains agreed physical or stylized size relationships. |
| Visual Hierarchy | Readability | Prioritizes elements through composition, contrast and scale. |
| Contrast Control | Readability | Manages luminance and color differences. |
| Detail Distribution | Clarity | Allocates detail according to focal importance. |
| Rim Lighting | Separation | Illuminates contours to separate subjects from backgrounds. |
| Color Contrast | Readability | Uses color differences to distinguish elements. |
| Controlled Asymmetry | Natural variation | Introduces deliberate asymmetry without losing design coherence. |
| Procedural Variation | Repetition reduction | Generates bounded changes in placement, shape or material. |
| Stylized PBR | Stylized materials | Uses physically motivated shading within artistic constraints. |
| Technical Consistency | Quality | Maintains shared asset, rendering and performance conventions. |
| Flat Shading | Faceted appearance | Uses constant face normals for a deliberate faceted look. |
| Geometry-Based Foliage | Vegetation volume | Uses actual foliage meshes or cards instead of only ground textures. |
| Shadow Map Resolution | Shadow detail | Controls shadow depth texture sampling density. |
| Gravity | Physics | Acceleration field acting on simulated bodies. |
| Physics Materials | Contact response | Configures friction and restitution behavior. |
| Server-Side Validation | Multiplayer integrity | Checks client requests against authoritative constraints. |
| Facial Rigging | Facial control | Builds controls for facial animation. |
| Temporal Stability | Visual consistency | Limits unwanted flicker and instability across frames. |
| Shader Optimization | Performance | Reduces shader cost without violating visual requirements. |
| Overdraw Reduction | Performance | Reduces repeated shading of overlapping fragments. |
| Occupancy Optimization | GPU performance | Balances register, memory and thread usage for useful parallelism. |
| State Management | Gameplay consistency | Maintains and updates application or simulation state. |
| Memory Leak Detection | Reliability | Identifies allocations retained beyond their intended lifetime. |
