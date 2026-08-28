# Pitfall Research: Project Forgewild

## 1. Treating High-Fidelity Scenery and Mutable Terrain as the Same Renderer

**Warning signs:** arbitrary mesh booleans, long rebuild stalls, broken lighting, collision recooks, or visual assets blocked by terrain code.  
**Prevention:** separate the logical diggable plane from rich static foreground/midground/background sets. Use a bounded grid and authored cell meshes for the slice.  
**Address in:** engine spike and first playable grid phase.

## 2. Using Runtime Dynamic Mesh as the Production Terrain Foundation

**Warning signs:** reliance on Beta APIs, loss of Nanite/Lumen, growing level data, or one giant mutable mesh.  
**Prevention:** use Geometry Scripting only for isolated experiments or tooling. Preserve a renderer interface so another chunk implementation can replace the slice renderer later.  
**Evidence:** Epic states runtime edits are possible, but Geometry Scripting is Beta and `UDynamicMeshComponent` does not support Nanite or Lumen.  
**Address in:** technical spike.

## 3. Building Content Before the Equipment Resolver Is Fun

**Warning signs:** dozens of materials and parts whose combinations only change small numbers.  
**Prevention:** build a tiny matrix of parts that changes reach, tempo, attack shape, mobility, or interaction capability; test blind preference before expanding the catalog.  
**Address in:** modular equipment phase.

## 4. Visual Richness Obscuring the Gameplay Plane

**Warning signs:** the cursor selects unexpected depth, mineable cells blend into scenery, enemies disappear in foliage, or parallax causes aiming errors.  
**Prevention:** formalize depth layers, silhouette/contrast budgets, target highlights, cursor projection rules, and camera tests at the greybox stage.  
**Address in:** movement/camera phase and visual target phase.

## 5. Simulating Multiplayer Architecture Instead of Designing Authority Boundaries

**Warning signs:** networking abstractions everywhere, replicated flags in a single-player slice, or gameplay functions that mutate state from arbitrary presentation objects.  
**Prevention:** keep command/validation/state boundaries clean and serializable, but defer transport, sessions, prediction, and network optimization until the core loop is proven.  
**Address in:** every domain-system review.

## 6. Saving Actors Instead of Saving Game State

**Warning signs:** save files contain class paths and transforms for every transient Actor, reload depends on spawn order, or renamed assets corrupt saves.  
**Prevention:** save stable IDs, coordinates, compact deltas, version numbers, and explicit migrations; use asynchronous atomic writes.  
**Address in:** domain foundation and persistence phase.

## 7. Letting the Art Reference Become the Product Identity

**Warning signs:** copied silhouettes, color scripts, scene layouts, naming, characters, or recognizable set pieces.  
**Prevention:** create an original visual language brief for nature fantasy and lost technology; references express quality, color energy, and scene depth only. Maintain provenance and licenses for every asset.  
**Address in:** art direction before production assets.

## 8. Missing Binary Asset Version-Control Policy

**Warning signs:** rejected pushes, huge clones, unreviewable binary churn, or LFS quota surprises.  
**Prevention:** install Git LFS before the first Unreal asset commit, track Unreal and source-art binaries intentionally, exclude generated caches/builds, and monitor storage/bandwidth.  
**Address in:** repository bootstrap.

## 9. Deferring Packaged Builds and Performance Checks

**Warning signs:** the editor works but packaged builds fail, shaders stall, save paths differ, or the target GPU misses frame time.  
**Prevention:** package from the first engine phase, maintain representative quality tiers, profile CPU/GPU/memory after every major visual or grid addition, and test on target-class hardware.  
**Address in:** every phase verification.

## 10. Expanding the World Before Completing the 30-Minute Loop

**Warning signs:** multiple incomplete biomes, procedural generation work, large crafting tables, or environment art without a full save/load loop.  
**Prevention:** one authored surface-and-cave route must prove movement, mining, placement, assembly, combat, night pressure, return, and persistence before breadth is added.  
**Address in:** roadmap scope gates.

