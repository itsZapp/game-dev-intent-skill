# Technical glossary — categories 07–12
Each heading is the main category. Each row is Term | Used for | Description.

## 07 — Materials, surface properties & shading
| Term | Used for | Description |
|---|---|---|
| PBR | Consistent materials | Physically based rendering models light-material interaction. |
| PBS | Surface shading | Physically based shading evaluates material responses. |
| BRDF | Reflection | Describes directional surface reflectance. |
| BSDF | Surface interaction | Describes reflection and transmission. |
| BTDF | Transmission | Describes directional transmitted light. |
| BSSRDF | Subsurface transport | Describes light entering and exiting at different positions. |
| SSS | Skin, wax, foliage | Simulates subsurface scattering. |
| GGX | Specular shading | Microfacet distribution for specular highlights. |
| Cook-Torrance | Specular shading | Physically motivated microfacet reflection model. |
| Lambertian Shading | Diffuse lighting | Models ideal diffuse reflection. |
| Oren-Nayar | Rough diffuse shading | Models diffuse reflection from rough surfaces. |
| Disney BRDF | Material shading | Artist-oriented principled material model. |
| Metallic Workflow | PBR authoring | Uses base color, metallic and roughness. |
| Specular Workflow | PBR authoring | Uses explicit specular reflectance properties. |
| Albedo | Reflectance | Underlying diffuse reflectance without baked illumination. |
| Base Color | Color | Material color according to workflow. |
| Roughness | Reflections | Controls microsurface reflection spread. |
| Smoothness | Gloss | Inverse roughness convention. |
| Metallic | Metal behavior | Controls metallic versus dielectric response. |
| Specular | Reflectance | Controls reflected light according to shading model. |
| Clear Coat | Layered surfaces | Adds an upper reflective coating. |
| Transmission | Transparent materials | Allows light through a surface. |
| Sheen | Fabric | Grazing-angle scattering response. |
| Anisotropy | Directional reflection | Models directional surface response. |
| Opacity | Transparency | Controls visibility blockage. |
| Alpha Masking | Cutouts | Discards fragments at an opacity threshold. |
| Alpha Blending | Translucency | Blends surface and underlying imagery. |
| Dithered Transparency | Approximate transparency | Uses spatial or temporal patterns. |
| Emission | Glowing surfaces | Defines emitted radiance. |
| Energy Conservation | Physical accuracy | Prevents reflected/transmitted energy exceeding input. |
| Material Layering | Complex surfaces | Combines multiple material responses. |
| Material Instancing | Reusable materials | Parameterized variations of shared materials. |
| Material Blending | Transitions | Combines materials using masks or conditions. |
| Vertex Painting | Local variation | Stores artist-controlled vertex attributes. |
| Triplanar Mapping | Seamless texturing | Projects textures along spatial axes. |
| World-Aligned Texturing | Environment materials | Projects texture coordinates in world space. |
| Substrate | Layered materials | Unreal modular shading framework. |
| MaterialX | Interoperability | Standard material and shading-network representation. |

## 08 — Textures, mapping & surface detail
| Term | Used for | Description |
|---|---|---|
| UV Mapping | Texture placement | Maps mesh positions to 2D coordinates. |
| UV Unwrapping | Texture authoring | Flattens mesh surfaces into UV layouts. |
| UV Islands | UV organization | Groups connected UV regions. |
| UDIM | High-resolution textures | Distributes UVs across numbered tiles. |
| Normal Mapping | Fine detail | Perturbs shading normals without changing geometry. |
| Bump Mapping | Surface irregularities | Derives shading perturbations from heights. |
| Height Mapping | Elevation | Encodes relative height in textures. |
| Displacement Mapping | Geometry detail | Moves surface geometry using displacement data. |
| Parallax Mapping | Apparent depth | Offsets texture lookup by view angle and height. |
| POM | Apparent depth | Searches height representation for surface intersections. |
| Vector Displacement | Geometry detail | Displaces geometry in multiple directions. |
| Detail Maps | Close-range detail | Adds secondary high-frequency data. |
| ORM Map | Channel packing | Packs occlusion, roughness and metallic. |
| ARM Map | Channel packing | Alternative ambient occlusion, roughness and metallic naming. |
| Texture Atlas | Resource efficiency | Combines texture regions into one image. |
| Texture Arrays | Resource management | Stores compatible textures in an indexed resource. |
| Mipmapping | Texture filtering | Uses progressively smaller texture representations. |
| Anisotropic Filtering | Oblique clarity | Improves sampling at steep angles. |
| Bilinear Filtering | Texture smoothing | Interpolates neighboring texels. |
| Trilinear Filtering | Mip transitions | Interpolates between mip levels. |
| Texel Density | Asset consistency | Texture resolution relative to physical size. |
| VT | Large textures | Pages texture data on demand. |
| SVT | Texture streaming | Streams virtual texture tiles dynamically. |
| RVT | Terrain blending | Unreal runtime virtual texture system. |
| Texture Streaming | Memory optimization | Loads mip levels according to requirements. |
| BCn / S3TC | Compression | Family of GPU block-compressed formats; S3TC is a subset. |
| BC5 | Normal-map compression | Two-channel block compression. |
| BC7 | Color compression | High-quality color and alpha block compression. |
| ASTC | Flexible compression | Configurable block-size texture compression. |
| KTX2 | Texture interchange | Container for distributing texture data. |
| Basis Universal | Transcoding | Supercompressed representation convertible to GPU formats. |
| NTC | Texture memory | Neural texture compression. |
| Texture Baking | Asset optimization | Transfers detail or lighting into textures. |
| High-to-Low Baking | Optimized assets | Transfers high-poly surface detail onto low-poly meshes. |
| Procedural Texturing | Automated textures | Generates textures algorithmically. |
| Texture Padding | Seam prevention | Extends texture colors beyond UV boundaries. |

## 09 — Geometry, mesh architecture & 3D modeling
| Term | Used for | Description |
|---|---|---|
| Polygonal Modeling | Asset creation | Constructs vertices, edges and faces. |
| High-Poly Modeling | Detailed assets | Creates complex surface geometry. |
| Low-Poly Modeling | Efficient or stylized assets | Uses intentionally simplified geometry. |
| Topology | Mesh structure | Connectivity of geometric elements. |
| Retopology | Mesh optimization | Reconstructs connectivity for deformation or efficiency. |
| Edge Flow | Deformation | Organizes edges around expected shape and movement. |
| Edge Loops | Modeling | Connected sequences of mesh edges. |
| Quad Topology | Subdivision and deformation | Uses mainly quadrilateral faces. |
| Triangulation | Rendering | Converts polygons into triangles. |
| N-Gon | Modeling | Polygon with more than four edges. |
| Manifold Geometry | Valid meshes | Maintains locally consistent surface connectivity. |
| SubD | Smooth geometry | Refines control meshes into smooth surfaces. |
| Catmull-Clark | Subdivision | Common smooth subdivision algorithm. |
| Tessellation | Geometric detail | Subdivides primitives. |
| Decimation | Polygon reduction | Removes geometric complexity while preserving shape. |
| Remeshing | Reconstruction | Regenerates mesh structure or density. |
| Boolean Operations | Complex modeling | Combines, intersects or subtracts volumes. |
| CSG | Procedural shapes | Constructs solids using set operations. |
| Beveling | Edge detail | Creates angled or rounded edge transitions. |
| Chamfering | Mechanical modeling | Cuts a flat edge transition. |
| Hard-Surface Modeling | Rigid assets | Models manufactured structures. |
| Organic Modeling | Natural assets | Models biological and irregular forms. |
| Sculpting | Detailed assets | Shapes geometry with brush operations. |
| NURBS | Precision modeling | Mathematical curves and surfaces. |
| B-Rep | CAD | Represents solids by boundary surfaces and topology. |
| SDF | Volumetric geometry | Signed distance to a surface. |
| Voxelization | Volumetric representation | Converts data into volumetric cells. |
| Marching Cubes | Isosurface extraction | Builds polygons from sampled scalar fields. |
| Dual Contouring | Isosurface extraction | Extracts surfaces while preserving sharper features. |
| Geometry Nodes | Procedural modeling | Blender node-based geometry processing. |
| Nanite | Virtualized geometry | Unreal hierarchical geometry rendering system. |
| Micropolygon Rendering | Fine detail | Renders extremely small primitives. |
| Meshlets | GPU geometry | Small independently processed primitive clusters. |
| Mesh Clustering | Geometry scalability | Groups geometrically related primitives. |
| HLOD | Large worlds | Simplifies groups of objects at distance. |
| LOD | Optimization | Selects alternative representations by importance. |
| Impostors | Distant rendering | Substitutes image-based approximations for geometry. |
| Billboarding | Lightweight visuals | Orients simple geometry toward a view or direction. |
| GPU Instancing | Repeated assets | Renders shared geometry with per-instance data. |
| ISM / HISM | Repeated assets | Unreal instanced and hierarchically instanced static meshes. |
| WPO | Shader movement | Unreal World Position Offset modifies vertex positions. |
| Morph Targets / Shape Keys | Deformation | Interpolates alternate mesh shapes. |
| Custom Normals | Shading control | Overrides default surface normals. |
| Weighted Normals | Hard-surface shading | Weights normals by face area or angle. |

## 10 — Atmosphere, weather, water & volumetrics
| Term | Used for | Description |
|---|---|---|
| Volumetric Rendering | Atmospheric effects | Models light transport through participating media. |
| Volumetric Fog | Spatial fog | Represents fog in three-dimensional volumes. |
| Height Fog | Environmental depth | Varies fog density with elevation. |
| Exponential Height Fog | Atmosphere | Uses exponentially varying height density. |
| Ray Marching | Field sampling | Samples spatial fields in steps along a ray. |
| Froxel Rendering | Efficient volumetrics | Processes camera-space volumetric cells. |
| Rayleigh Scattering | Sky color | Models scattering by small particles and molecules. |
| Mie Scattering | Haze | Models scattering associated with larger particles. |
| Phase Function | Scattering | Defines angular scattering distribution. |
| Henyey-Greenstein | Scattering | Approximates anisotropic scattering. |
| Atmospheric Transmittance | Illumination | Represents light surviving atmospheric propagation. |
| Aerial Perspective | Depth | Models distance-related atmospheric contrast and color. |
| Sky Atmosphere | Sky simulation | Models atmospheric illumination. |
| Volumetric Clouds | Clouds | Represents 3D cloud density fields. |
| God Rays | Light shafts | Visible scattering regions or approximated beams. |
| VDB / OpenVDB | Sparse volumes | Efficient sparse volumetric data representation. |
| NanoVDB | Volume processing | Compact GPU-friendly volume representation. |
| FFT Ocean | Waves | Synthesizes waves in the frequency domain. |
| Gerstner Waves | Water deformation | Parametric directional wave motion. |
| Wave Spectrum | Ocean simulation | Distribution of wave energy across frequencies. |
| Shallow Water Equations | Local water | Models water flow at relatively shallow depths. |
| Shoreline Foam | Water edges | Generates foam at wave and shore interactions. |
| Depth-Based Water Color | Water appearance | Changes color according to depth and absorption. |
| Beer-Lambert Law | Absorption | Exponential attenuation through absorbing media. |
| Weather Systems | Environmental simulation | Coordinates rain, clouds, wind and conditions. |
| Wind Fields | Environmental motion | Represents spatial wind vectors. |
| Dynamic Wetness | Weather response | Modifies surfaces according to moisture. |
| Snow Accumulation | Weather response | Models snow deposition. |
| Flow Maps | Surface movement | Encodes directional texture flow. |

## 11 — Post-processing, cameras & color science
| Term | Used for | Description |
|---|---|---|
| HDR | Expanded luminance | Preserves a wide brightness range. |
| SDR | Conventional output | Standard dynamic range display representation. |
| Tone Mapping | Display conversion | Maps scene luminance to display range. |
| ACES | Color management | Standardized color workflow and transforms. |
| AgX | Filmic rendering | Maps scene colors to display-referred imagery. |
| OCIO | Color consistency | Configurable color transformation framework. |
| LUT | Color transformation | Precomputed lookup table for transforms. |
| Color Grading | Artistic appearance | Adjusts color, contrast and tonal relationships. |
| sRGB | Color representation | Defines common primaries and transfer function. |
| Linear Color Space | Lighting calculations | Values proportional to light intensity. |
| Rec.709 | HDTV color | Standard HDTV color representation. |
| Rec.2020 | Wide gamut | UHD wide-gamut color standard. |
| PQ / ST.2084 | HDR | Perceptual absolute-luminance transfer function. |
| HLG | HDR broadcast | Hybrid log-gamma transfer function. |
| Auto Exposure | Adaptation | Adjusts exposure according to scene luminance. |
| EV100 | Exposure | Exposure value referenced to ISO 100. |
| White Balance | Color correction | Adjusts coloration to reference illumination. |
| Bloom | Bright highlights | Spreads intense highlights spatially. |
| Lens Flare | Optical effects | Simulates lens scattering and internal reflections. |
| DOF | Focus | Depth-dependent optical blur. |
| Bokeh | Defocus | Appearance of out-of-focus highlights. |
| CoC | Focus | Projected blur circle diameter. |
| Motion Blur | Movement | Approximates temporal exposure integration. |
| Chromatic Aberration | Optics | Wavelength-dependent image displacement. |
| Vignette | Composition | Reduces brightness near boundaries. |
| Film Grain | Artistic texture | Controlled image noise. |
| Barrel Distortion | Optics | Outward radial distortion. |
| Pincushion Distortion | Optics | Inward radial distortion. |
| FOV | Projection | Angular extent visible through camera. |
| Focal Length | Perspective | Optical projection property combined with sensor size. |
| Aperture | Exposure and focus | Controls lens opening and depth of field. |
| Orthographic Projection | Parallel views | Projects without perspective size reduction. |
| Perspective Projection | Spatial perspective | Projects distant geometry smaller. |
| Anamorphic Rendering | Cinematic optics | Simulates nonuniform optical projection. |

## 12 — Animation, rigging & characters
| Term | Used for | Description |
|---|---|---|
| Facial Rigging | Facial control | Builds controls for facial animation. |
| Skeletal Animation | Character movement | Deforms mesh through bone hierarchy. |
| Rigging | Animation preparation | Builds deformation structures and controls. |
| Armature | Skeleton | Articulated skeletal hierarchy. |
| FK | Joint animation | Propagates parent transforms to children. |
| IK | Target-driven animation | Solves joints to reach targets. |
| FABRIK | IK solving | Iterative position-based IK. |
| CCD IK | IK solving | Cyclic coordinate descent rotates joints iteratively. |
| Full-Body IK | Whole-body posing | Coordinates multiple skeletal chains. |
| Skinning | Mesh deformation | Associates vertices with skeletal transforms. |
| LBS | Deformation | Linearly blends weighted bone transformations. |
| DQS | Deformation | Uses dual quaternions to reduce rotational artifacts. |
| Weight Painting | Influence control | Assigns vertex bone weights. |
| Corrective Blendshapes | Joint correction | Adjusts shape for particular poses. |
| Blendshapes | Facial animation | Interpolates predefined geometry shapes. |
| FACS | Facial animation | Facial Action Coding System. |
| Animation Retargeting | Animation reuse | Transfers animation between rigs. |
| Root Motion | Locomotion | Derives movement from animation root transforms. |
| In-Place Animation | Locomotion | Animation does not drive root translation. |
| Animation State Machine | Animation logic | Transitions between motion states. |
| Blend Trees / Blend Spaces | Motion blending | Blends animation by parameter values. |
| Animation Layers | Combined movement | Applies separate contributions to skeletal regions. |
| Additive Animation | Secondary motion | Adds relative pose changes. |
| Motion Matching | Locomotion | Searches pose and trajectory feature databases. |
| Motion Warping | Contextual motion | Aligns animated movement to environmental targets. |
| Pose Warping | Pose correction | Modifies poses for changing constraints. |
| Stride Warping | Locomotion | Adjusts stride to movement speed. |
| Orientation Warping | Locomotion | Adjusts pose orientation to travel direction. |
| Foot IK | Ground alignment | Aligns feet to terrain. |
| Foot Locking | Foot-slide prevention | Maintains planted foot position. |
| Procedural Animation | Runtime motion | Generates movement by rules or mathematics. |
| Secondary Animation | Supporting movement | Adds motion to complement primary action. |
| Spring Bones | Appendages | Simulates spring-driven movement. |
| Ragdoll | Physics movement | Simulates constrained skeletal bodies. |
| Active Ragdoll | Physical control | Tracks target poses using physics. |
| Physical Animation | Animation-physics integration | Uses forces to track animated motion. |
| Mocap | Movement capture | Records movement for animation. |
| Control Rig | Skeletal controls | Programmable rig controls, notably in Unreal. |
| Quaternion Interpolation | Rotation | Interpolates orientations using quaternions. |
| SLERP | Rotation | Spherical linear interpolation. |
| Gimbal Lock | Rotation artifact | Euler axes lose independent degrees of freedom. |
| Inertialization | Transitions | Decays pose and velocity differences across transitions. |
