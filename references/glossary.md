# Technical glossary

Each heading is the main category. Each row is Term | Used for | Description.

## 01 — Rendering & graphics architecture
| Term | Used for | Description |
|---|---|---|
| Rasterization | Real-time rendering | Converts projected geometry into fragments. |
| RT (Ray Tracing) | Visibility and light transport | Traces rays through scene geometry. |
| HWRT | Accelerated ray tracing | Uses dedicated hardware for ray traversal and intersections. |
| SWRT | Software ray tracing | Performs ray tracing through programmable computation. |
| PT (Path Tracing) | Physical rendering | Samples light paths to estimate light transport. |
| Hybrid Rendering | Fidelity and performance | Combines rasterization and ray tracing. |
| Forward Rendering | Surface shading | Evaluates lighting during geometry rendering. |
| Deferred Rendering | Complex lighting | Stores surface attributes before lighting passes. |
| Forward+ | Scalable lights | Uses spatial light culling in forward rendering. |
| Clustered Rendering | Many lights | Groups lights into spatial clusters. |
| G-Buffer | Deferred shading | Stores surface attributes for later lighting. |
| Z-Buffer | Depth testing | Stores depth to determine visibility. |
| Visibility Buffer | Rendering efficiency | Stores primitive identifiers for later shading. |
| Render Graph | Rendering architecture | Schedules passes and resource dependencies. |
| MRT | Multiple outputs | Writes multiple render targets in a pass. |
| OIT | Transparency | Avoids conventional transparency sorting requirements. |
| NPR | Stylized rendering | Intentionally departs from physical realism. |
| Cel Shading | Cartoon shading | Uses discrete shading bands. |
| Neural Rendering | AI graphics | Uses learned models to reconstruct or approximate rendering. |
| Splatting | Scene rendering | Projects spatial primitives onto the image. |
| 3DGS | Scene reconstruction | Represents scenes using spatial Gaussian primitives. |
| NeRF | Scene reconstruction | Learns density and view-dependent radiance. |
| Differentiable Rendering | Optimization | Exposes derivatives of rendering outputs. |
## 02 — Graphics APIs & GPU architecture
| Term | Used for | Description |
|---|---|---|
| DirectX | Multimedia | Microsoft multimedia API family. |
| DX11 / D3D11 | Graphics | Driver-managed Direct3D graphics API. |
| DX12 / D3D12 | Graphics | Explicit GPU resource and command management. |
| DX12 Ultimate | Graphics capabilities | Feature set including DXR, mesh shaders, VRS and sampler feedback. |
| DXR | Ray tracing | Direct3D ray-tracing interfaces. |
| Vulkan | Cross-platform graphics | Explicit low-level graphics and compute API. |
| OpenGL | Graphics | Established cross-platform graphics API. |
| OpenGL ES | Mobile graphics | Embedded graphics API. |
| WebGL | Browser graphics | Browser-accessible graphics API. |
| WebGPU | Browser graphics | Modern graphics and compute API. |
| Metal | Apple graphics | Apple graphics and compute API. |
| OpenXR | XR | Standard XR application/device interfaces. |
| CUDA | GPU compute | NVIDIA parallel computation platform. |
| OpenCL | Compute | Heterogeneous computation standard. |
| RHI | Engine abstraction | Separates renderer logic from graphics APIs. |
| HLSL | Shaders | High-Level Shader Language. |
| GLSL | Shaders | OpenGL Shading Language. |
| WGSL | Shaders | WebGPU Shading Language. |
| MSL | Shaders | Metal Shading Language. |
| SPIR-V | Shader interchange | Binary intermediate representation. |
| Shader Model | Compatibility | Defines Direct3D shader capabilities. |
| Bindless Rendering | Resource scalability | Allows indexed access to large resource collections. |
| Async Compute | GPU utilization | Overlaps compatible compute and graphics workloads. |
| GPU-Driven Rendering | CPU optimization | Moves rendering decisions and command generation to GPU. |
| Mesh Shaders | Geometry processing | Programmable clustered geometry stages. |
| Work Graphs | GPU scheduling | Supported GPU workloads generate dependent work. |
| Vertex Shader | Geometry | Processes vertices. |
| Fragment / Pixel Shader | Shading | Processes fragments or pixel samples. |
| Compute Shader | Parallel processing | Executes general GPU workloads. |
| Geometry Shader | Primitive processing | Processes and may emit primitives. |
| Task / Amplification Shader | Geometry scheduling | Generates mesh shader workloads. |
## 03 — Global illumination & lighting
| Term | Used for | Description |
|---|---|---|
| GI | Indirect lighting | Simulates bounced illumination. |
| RTGI | Dynamic indirect lighting | Uses ray tracing to calculate indirect light. |
| SSGI | Affordable indirect lighting | Estimates indirect light from screen-space information. |
| DDGI | Dynamic indirect light | Updates spatial irradiance probes. |
| Baked GI | Static lighting | Precomputes indirect illumination. |
| Voxel GI | Indirect light | Uses voxelized scene data. |
| VXGI | Voxel lighting | NVIDIA voxel GI technology. |
| VCT | Indirect light | Traces cones through voxelized data. |
| LPV | Approximate GI | Propagates light through volumetric grids. |
| Lumen | Dynamic GI and reflections | Unreal Engine illumination and reflection system. |
| IBL | Environment lighting | Illuminates using environment images. |
| HDRI | Environment illumination | High-dynamic-range imagery. |
| SH | Lighting approximation | Encodes directional signals in spherical harmonics. |
| Lightmaps | Static lighting | Stores baked lighting in textures. |
| Light Probes | Movable object lighting | Samples spatial illumination. |
| Irradiance Volumes | Spatial lighting | Stores diffuse lighting across volumes. |
| Radiosity | Diffuse transport | Estimates energy exchange between surfaces. |
| Physically Correct Lighting | Physical illumination | Uses physically motivated light quantities and behavior. |
| IES Profiles | Light fixtures | Measured directional light distributions. |
| Area Lights | Soft lighting | Emits light over a surface. |
| Directional Lights | Sunlight | Models parallel incident light. |
| Point Lights | Local lighting | Emits from a position. |
| Spotlights | Directed lighting | Emits within a cone. |
| Emissive Lighting | Glowing surfaces | Emission may contribute to illumination. |
| Light Linking | Artistic control | Limits light influence to selected objects. |
| Inverse-Square Falloff | Attenuation | Models point-source intensity decreasing with squared distance. |
| ReSTIR DI | Direct lighting | Reservoir-based spatiotemporal importance resampling. |
| ReSTIR GI | Indirect lighting | Reservoir-based indirect transport sampling. |
| NRC | Indirect lighting | Neural radiance cache estimates radiance. |
| RTXDI | Many lights | NVIDIA direct-light sampling technology. |
| MegaLights | Dynamic lights | Unreal Engine many-light rendering technology. |
## 04 — Reflections, refraction & optics
| Term | Used for | Description |
|---|---|---|
| SSR | Reflections | Estimates reflections from visible screen-space data. |
| RTR | Reflections | Traces rays for reflections including off-screen geometry. |
| Planar Reflections | Mirrors and water | Renders from a mirrored viewpoint. |
| Reflection Probes | Approximate reflections | Captures surrounding environment. |
| Cubemaps | Environment mapping | Represents directions with six faces. |
| Parallax-Corrected Cubemaps | Interior reflections | Adjusts reflection lookup for local bounds. |
| Refraction | Glass and water | Models light bending at medium boundaries. |
| IOR | Optical behavior | Index of refraction controls refraction. |
| Fresnel Effect | Surface reflectance | Models angle-dependent reflection. |
| Caustics | Focused illumination | Concentrated reflected or refracted light patterns. |
| Dispersion | Prism effects | Wavelength-dependent refraction. |
| Total Internal Reflection | Optics | Internal reflection at a medium boundary. |
| Thin-Film Interference | Iridescence | Wavelength-dependent interference in thin layers. |
| Anisotropic Reflection | Brushed surfaces | Direction-dependent reflection. |
| Rough Reflections | Surface realism | Broadens reflections according to roughness. |
## 05 — Shadows & ambient occlusion
| Term | Used for | Description |
|---|---|---|
| Shadow Map Resolution | Shadow detail | Controls shadow depth texture sampling density. |
| AO | Contact shading | Approximates ambient visibility loss. |
| SSAO | Contact shading | Estimates AO from screen-space geometry. |
| HBAO / HBAO+ | Ambient occlusion | Horizon-based AO techniques. |
| GTAO | Ambient occlusion | Physically motivated screen-space AO approximation. |
| RTAO | Ambient occlusion | Uses rays to estimate ambient visibility. |
| CACAO | Ambient occlusion | AMD adaptive compute AO. |
| Shadow Mapping | Dynamic shadows | Compares light-space depth. |
| CSM | Outdoor shadows | Splits camera depth into shadow-map ranges. |
| Virtual Shadow Maps (VSM) | Detailed shadows | Virtualizes shadow pages, notably in Unreal. |
| Variance Shadow Mapping (VSM) | Filterable shadows | Stores depth moments for visibility approximation. |
| EVSM | Filterable shadows | Exponential variance shadow mapping. |
| PCF | Shadow smoothing | Filters depth comparison results. |
| PCSS | Soft shadows | Estimates variable penumbra width. |
| RT Shadows | Dynamic shadows | Traces light visibility rays. |
| Contact Shadows | Fine shadows | Adds short-range shadow detail. |
| Distance Field Shadows | Soft shadows | Estimates visibility using distance fields. |
| Shadow Bias | Artifact control | Offsets comparisons to reduce self-shadowing artifacts. |
| Penumbra | Soft shadows | Partially occluded region. |
| Umbra | Full shadow | Fully occluded region. |
| Bent Normals | Ambient shading | Encodes mean unoccluded direction. |
## 06 — Anti-aliasing, upscaling & reconstruction
| Term | Used for | Description |
|---|---|---|
| Temporal Stability | Visual consistency | Limits unwanted flicker and instability across frames. |
| AA | Edge smoothing | Reduces sampling artifacts. |
| SS / SSAA | Supersampling | Renders additional spatial samples and resolves them. |
| MSAA | Geometry edge smoothing | Uses multiple coverage samples. |
| FXAA | Cheap AA | Post-process edge smoothing. |
| SMAA | Post-process AA | Morphological edge detection and smoothing. |
| TAA | Temporal stability | Accumulates previous frame information. |
| TAAU | Upscaling | Combines temporal AA and reconstruction. |
| TSR | Upscaling | Unreal Engine temporal super resolution. |
| DLSS | Neural graphics | NVIDIA reconstruction and frame generation family. |
| DLSS SR | Super resolution | Reconstructs higher resolution from lower-resolution inputs. |
| DLAA | Native AA | NVIDIA neural anti-aliasing at native resolution. |
| DLSS RR | Ray reconstruction | Reconstructs noisy ray-traced signals. |
| DLSS FG | Frame generation | Generates intermediate displayed frames. |
| DLSS MFG | Multi-frame generation | Generates multiple additional frames on supported hardware. |
| FSR | Upscaling and frame generation | AMD reconstruction and performance technology family. |
| XeSS | Reconstruction | Intel super-resolution and related technology family. |
| DSR / DLDSR | Downsampling | NVIDIA above-display-resolution rendering and downsampling. |
| VSR | Downsampling | AMD Virtual Super Resolution. |
| DRS | Frame-time control | Dynamically adjusts rendering resolution. |
| Checkerboard Rendering | Lower rendering cost | Reconstructs partially sampled pixel patterns. |
| Spatial Upscaling | Resolution enhancement | Uses current-frame spatial information. |
| Temporal Upscaling | Reconstruction | Uses history, motion vectors and current inputs. |
| Frame Interpolation | Display fluidity | Synthesizes intermediate frames. |
| Motion Vectors | Temporal reconstruction | Encodes movement between frames. |
| Optical Flow | Motion estimation | Estimates apparent pixel movement. |
| Temporal Reprojection | History reuse | Maps previous-frame information to current coordinates. |
| Denoising | Noise removal | Reconstructs cleaner sampled signals. |
| SVGF | Denoising | Spatiotemporal variance-guided filtering. |
| NRD | Denoising | NVIDIA real-time denoisers. |
| Jitter Sampling | Subpixel detail | Offsets sample positions across frames. |
| CAS | Sharpening | AMD Contrast Adaptive Sharpening. |
| RCAS | Sharpening | Robust Contrast Adaptive Sharpening. |
