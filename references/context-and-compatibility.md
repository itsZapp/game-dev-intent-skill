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

## Rank after screening
1. Remove irrelevant candidates. Distinguish a measurement, symptom, concept, diagnostic, technique and implementation. An umbra names a region. It is not a quality control.
2. Eliminate conflicts with active hard constraints. Report incompatible requested methods with the evidence. Mark unverified platform support pending. With missing data make prerequisites explicit. Do not rank pending or unverified implementations preferred.
3. Compare expected outcome fit and evidence for the cause, then preserved art direction, existing systems and measured budget. Break ties by complexity, maintainability, reversibility and relevant scale. Prefer the least complex adequate intervention. Explain important trade-offs without invented scores.
4. Preferred means best supported for this scope. Compatible means feasible alternative. Conditional requires a named condition. Not recommended means feasible but a poor fit. Incompatible means a verified conflict. List required inputs, complementary methods, conflicting alternatives and rejected choices separately. Never silently substitute for a mandatory method.
5. Use stable knowledge for fundamentals. For new terminology or version claims verify authoritative documentation for the exact target when available, record the source and rationale. Otherwise label external terms unverified and support pending. Never assign arbitrary confidence percentages.
6. Validate against the same camera, input trace, network conditions or playtest task before and after. Define both success and what must not regress. Use the user's thresholds when available. Do not invent benchmark numbers.

## Evidence by environment
| Target | Inspect before selecting features |
|---|---|
| Unreal | Project and plugin descriptors, renderer settings, device profiles, scalability and per-level overrides |
| Unity | Editor version, package manifest, active pipeline asset per quality tier and camera overrides |
| Godot | Project settings, rendering method, per-platform overrides and environment resources |
| Blender | Active render engine, modifiers, evaluated geometry and exported runtime result |
| Roblox | Place settings, streaming, client quality, ownership and device measurements |
| Custom | Backend capabilities, shader permutations, asset formats and actual runtime captures |

## Relationships
- Static lightmaps require a baking workflow. Check moving receivers separately. Contact shading complements direct shadows. Verify placement first.
- Check local input and prediction separately from remote snapshot timing. Prediction may require reconciliation. Interpolation trades delay for smoothness.
- Separate a geometry problem from a surface cue. Instancing can reduce submission work but cannot guarantee less pixel overdraw.
- Compare a jump input trace with ground contact. Coyote time covers late presses, buffering covers early presses. Either may coexist with unchanged gravity.
- For generated levels validate reachability before decoration. Reject or repair invalid seeds and replay the failing seed.
