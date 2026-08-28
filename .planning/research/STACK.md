# Stack Research: Project Forgewild

**Researched:** 2026-08-29  
**Decision horizon:** First 30-minute vertical slice, with a path to a commercial Windows release

## Recommendation

Use **Unreal Engine 5.8** with a hybrid C++ and Blueprint architecture. Unreal is the best fit for the chosen combination of stylized high-end 3D presentation, constrained side-view play, data-driven equipment, Windows delivery, and a future authoritative multiplayer model.

Godot 4.7.2 and Unity 6.3 LTS are credible engines, but they do not reduce the project's hardest risk: reconciling mutable terrain with the desired visual quality. Unreal provides the strongest out-of-box rendering and mature gameplay/network primitives for this particular target. The engine choice should therefore optimize the visual target and long-term architecture, while the world-interaction design is deliberately bounded.

## Production Stack

| Area | Choice | Why |
|------|--------|-----|
| Engine | Unreal Engine 5.8 binary build | Current official documentation; strong stylized 3D rendering, Windows tooling, Gameplay Framework, replication, SaveGame, Niagara, UMG/CommonUI |
| Gameplay code | C++ for domain state and performance-sensitive systems; Blueprint for presentation and content wiring | Keeps inventory, grid, equipment, save schema, and authoritative actions testable while retaining fast art iteration |
| Rendering | Deferred renderer, Lumen, Nanite where assets are static, Virtual Shadow Maps, TSR | Supports the intended rich lighting and scene depth; quality tiers must be designed from the first slice |
| Mutable world | 2D logical cell grid rendered with authored 3D cells and chunked ISM/HISM-style presentation | Makes mining, placement, save deltas, targeting, and future replication deterministic without relying on arbitrary runtime mesh booleans |
| Static scene | Authored foreground framing, midground, and background 3D sets; Nanite for suitable static assets | Concentrates visual richness where it does not conflict with mutable gameplay state |
| Input | Enhanced Input | Asset-based actions, contexts, remapping path, and clean separation between commands and device bindings |
| Content data | Primary Data Assets plus Gameplay Tags | Stable IDs for materials, parts, recipes, enemies, and effects; hierarchical tags support compatibility and effect queries |
| Effects | Niagara plus material parameter collections | Stylized impacts, spores, dust, sparks, mining feedback, and day-night/environment parameters |
| UI | UMG; adopt CommonUI only if menu/input complexity warrants it | UMG is sufficient for the slice; avoid importing a large framework before the UX requires it |
| Save | Versioned USaveGame snapshots with asynchronous writes | Official asynchronous save path avoids frame hitches; versioning is required for a long-lived sandbox save |
| Networking seam | Server-authoritative command boundaries using the generic replication model when co-op begins | Epic advises planning for multiplayer early; the generic system is the shipping default while Iris remains opt-in and experimental |
| Art | Blender 5.2.1 LTS, authored PBR materials, Unreal material instances | Current Blender LTS is supported through July 2028 and suits a long production |
| IDE/toolchain | Visual Studio 2026 preferred; Visual Studio 2022 17.14+ supported | Matches Unreal 5.8's official Windows toolchain guidance |
| Version control | Git, GitHub, Git LFS 3.7.1+ for binary assets | Unreal assets are binary and quickly exceed ordinary Git/GitHub file limits |
| Testing | Unreal Automation Tests for pure domain logic; functional tests for map interactions; packaged-build smoke checks | Equipment resolution, save migration, and grid edits should be testable without visual inspection alone |

## Engine Alternatives

### Unity 6.3 LTS

Unity remains a reasonable second choice, especially for a team already fluent in C# and custom rendering/tooling. It would require more assembly of the high-end scene pipeline and network-ready gameplay architecture, so it offers no decisive advantage for this project's selected visual target.

### Godot 4.7.2

Godot is MIT-licensed and has a compact, productive workflow. It is attractive for smaller 2D/3D games, but reaching the selected cinematic 3D art target while also building mutable terrain would move more rendering and tooling risk into the project. It is not the recommended engine for this vision.

## Important Constraints

- `UDynamicMeshComponent` can be edited at runtime, but Epic's Geometry Scripting guide marks the feature Beta and states that the component does not support Nanite or Lumen. It is suitable for experiments and bounded props, not the slice's core terrain renderer.
- Lumen hardware ray tracing and Nanite require modern DirectX 12/Shader Model hardware. The project needs a software-Lumen or reduced-quality tier and an explicit minimum GPU target before public release.
- Start from a clean C++ game project, not the full Lyra project. Lyra is valuable reference material for inventory, equipment, interaction, modularity, and online patterns, but copying its entire architecture would burden a small vertical slice.
- Use stable asset identifiers and pure data structs from the first commit. Presentation actors must not be the only source of inventory, equipment, or cell state.

## Primary Sources

- [Unreal Engine 5.8 release notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-8-release-notes)
- [Unreal Engine hardware and rendering requirements](https://dev.epicgames.com/documentation/en-us/unreal-engine/hardware-and-software-specifications-for-unreal-engine)
- [Gameplay Framework](https://dev.epicgames.com/documentation/en-us/unreal-engine/gameplay-framework-in-unreal-engine)
- [Enhanced Input](https://dev.epicgames.com/documentation/unreal-engine/enhanced-input-in-unreal-engine)
- [Data Assets](https://dev.epicgames.com/documentation/en-us/unreal-engine/data-assets-in-unreal-engine)
- [Gameplay Tags](https://dev.epicgames.com/documentation/unreal-engine/using-gameplay-tags-in-unreal-engine)
- [Saving and loading](https://dev.epicgames.com/documentation/unreal-engine/saving-and-loading-your-game-in-unreal-engine)
- [Networking overview](https://dev.epicgames.com/documentation/unreal-engine/networking-overview-for-unreal-engine)
- [Geometry Scripting user guide](https://dev.epicgames.com/documentation/unreal-engine/geometry-scripting-users-guide-in-unreal-engine)
- [Lyra Sample Game](https://dev.epicgames.com/documentation/unreal-engine/lyra-sample-game-in-unreal-engine)
- [Visual Studio setup for Unreal Engine 5.8](https://dev.epicgames.com/documentation/unreal-engine/setting-up-visual-studio-development-environment-for-cplusplus-projects-in-unreal-engine)
- [Blender 5.2 LTS](https://www.blender.org/releases/5-2/)
- [Git LFS](https://git-lfs.com/)
- [GitHub large-file guidance](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage)
- [Unreal Engine licensing](https://www.unrealengine.com/license)

