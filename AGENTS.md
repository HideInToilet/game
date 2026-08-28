<!-- GSD:project-start source:PROJECT.md -->
## Project

**Project Forgewild (Working Title)**

Project Forgewild is a Windows PC 2.5D sandbox action-adventure with stylized, high-quality 3D characters, lighting, and environments. It combines a Terraria-like loop of gathering, mining, crafting, building, exploration, combat, and progression with a signature modular equipment system set in a nature-fantasy world shaped by lost technology.

The first release target is single-player. World, inventory, equipment, and character state should be structured so that two-player online co-op can be added in a later milestone without redesigning the game model.

**Core Value:** Players should feel that exploration matters because every ecological material and ancient component can change how the tools and weapons they assemble behave.

### Constraints

- **Platform**: Windows PC first — initial controls target keyboard and mouse.
- **Presentation**: 2.5D side-view gameplay using 3D assets, lighting, particles, and scene depth — gameplay readability must survive visual richness.
- **Product intent**: Long-term commercial-quality development — systems should support iteration, testing, and content growth.
- **Milestone scope**: First delivery is one small surface-and-cave route with three equipment component classes, two enemy types, building, day-night change, and persistence.
- **Multiplayer evolution**: First milestone is single-player — gameplay data must remain serializable and presentation-independent to preserve a future co-op path.
- **Originality**: References define quality and genre expectations, not reusable content — all art direction, lore, assets, naming, and exact mechanics must establish an original identity.
- **Performance**: Destructible and placeable world elements must be bounded and profiled early because high-fidelity 3D presentation and mutable terrain compete for frame time and memory.
<!-- GSD:project-end -->

<!-- GSD:stack-start source:research/STACK.md -->
## Technology Stack

## Recommendation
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
### Godot 4.7.2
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
<!-- GSD:stack-end -->

<!-- GSD:conventions-start source:CONVENTIONS.md -->
## Conventions

Conventions not yet established. Will populate as patterns emerge during development.
<!-- GSD:conventions-end -->

<!-- GSD:architecture-start source:ARCHITECTURE.md -->
## Architecture

Architecture not yet mapped. Follow existing patterns found in the codebase.
<!-- GSD:architecture-end -->

<!-- GSD:skills-start source:skills/ -->
## Project Skills

No project skills found. Add skills to any of: `.claude/skills/`, `.agents/skills/`, `.cursor/skills/`, `.github/skills/`, or `.codex/skills/` with a `SKILL.md` index file.
<!-- GSD:skills-end -->

<!-- GSD:workflow-start source:GSD defaults -->
## GSD Workflow Enforcement

Before using Edit, Write, or other file-changing tools, start work through a GSD command so planning artifacts and execution context stay in sync.

Use these entry points:
- `/gsd-quick` for small fixes, doc updates, and ad-hoc tasks
- `/gsd-debug` for investigation and bug fixing
- `/gsd-execute-phase` for planned phase work

Do not make direct repo edits outside a GSD workflow unless the user explicitly asks to bypass it.
<!-- GSD:workflow-end -->



<!-- GSD:profile-start -->
## Developer Profile

> Profile not yet configured. Run `/gsd-profile-user` to generate your developer profile.
> This section is managed by `generate-claude-profile` -- do not edit manually.
<!-- GSD:profile-end -->
