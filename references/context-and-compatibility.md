# Context and compatibility
Preserve explicit art direction, platform and project constraints. Record evidence and unknowns. Current explicit requests override previous instructions only where they actually conflict. Do not equate style with hardware capacity.

| Context | Evidence to retrieve |
|---|---|
| Engine and version | Project manifest, renderer configuration, documentation |
| Art direction | Approved references, style guide, prior instructions |
| Platform and hardware | Target specifications, feature support, device tiers |
| Performance | Measured CPU/GPU frame time, memory, latency, quality budgets |
| Scene dynamics | Movable lights, geometry, destructibility, world scale |
| Existing implementation | Assets, code, enabled features and dependencies |
| Production stage | Prototype, production, optimization or polish |

## Compatibility gates
- API selection: check platform, engine version, feature level and migration cost. Do not switch API merely for perceived quality.
- Ray tracing: verify renderer, API, hardware or software fallback, acceleration structures, memory and frame budget.
- GI: distinguish static and dynamic scenes. Baked GI requires suitable baking workflow and movable-object lighting; screen-space methods cannot reliably see off-screen geometry; ray/probe methods have different costs and artifacts. Select complementary methods only when justified.
- Shadows: distinguish virtual shadow maps from variance shadow mapping. Check renderer-specific restrictions. AO is not a substitute for direct shadows.
- Upscaling: verify supported plugin/version, motion vectors, depth, exposure and other required inputs. Do not stack competing temporal reconstructors. Frame generation is not an increase in simulation rate and can add latency/artifacts.
- Geometry: validate Nanite and other engine-specific feature support for the actual asset and renderer. Preserve silhouette and deliberate faceting. Normal maps do not change geometry; displacement may.
- Transparency: check depth, sorting, shadow, motion-vector and pipeline support.
- Multiplayer: choose authority and replication model according to trust, latency and game design. Rollback and lockstep require suitable simulation/state management; determinism is not automatic.
- Performance: measure bottleneck before selecting changes. Profile representative hardware; compare against baseline and visual acceptance criteria.
- Audio, UI, animation and physics: verify middleware, runtime requirements, platform and budget before adding dependencies.
- For current support consult official documentation, not static version assumptions. Useful starting points: https://dev.epicgames.com/documentation/ ; https://docs.unity3d.com/ ; https://docs.godotengine.org/ ; https://docs.blender.org/ ; https://learn.microsoft.com/windows/win32/direct3d12/ ; https://docs.vulkan.org/ ; https://developer.nvidia.com/ ; https://gpuopen.com/ ; https://www.khronos.org/ .
