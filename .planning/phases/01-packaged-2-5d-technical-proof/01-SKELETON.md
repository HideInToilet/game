# Walking Skeleton — Project Forgewild

**Phase:** 1  
**Generated:** 2026-08-29

## Capability Proven End-to-End

> A player can launch a packaged Windows executable, traverse a short 2.5D route with responsive movement and variable jumping, and use the mouse to read one valid, invalid, or out-of-range target on the gameplay plane.

## Architectural Decisions

| Decision | Choice | Rationale |
|---|---|---|
| Engine | Unreal Engine 5.8 binary build | Matches the 3D visual target and provides the supported Windows gameplay, automation, and packaging pipeline |
| Runtime foundation | One `Forgewild` C++ module using Unreal Gameplay Framework | Keeps the first slice small while establishing durable character, controller, game mode, and component seams |
| Presentation split | C++ behavior and state; Blueprint/assets for input mappings, visual wiring, and map composition | Makes core math testable without sacrificing editor iteration |
| Gameplay topology | Fixed 2.5D plane in a 3D perspective scene | Preserves sandbox readability and deterministic targeting while allowing cinematic depth |
| Input | Enhanced Input actions and a default mapping context | Separates game actions from keyboard/mouse bindings and supports future remapping |
| Camera | Fixed-orientation perspective camera with bounded spring-arm lag and calculated look-ahead | Adapts cinematic depth to precise side-view play |
| Targeting | Cursor deprojection → analytic gameplay-plane intersection → one candidate/state result | Prevents foreground/background art from becoming gameplay truth |
| Test stack | Unreal C++ Automation Tests, one runtime map test, UAT package and boot smoke | Covers pure math, wiring, and the editor-independent delivery path |
| Delivery target | Local Win64 Development package produced by checked-in build instructions/scripts | Proves the actual player entry point before later systems accumulate |
| Repository policy | Project-local Git LFS and generated-file exclusions | Keeps binary assets recoverable while avoiding cache/build churn |
| Directory layout | `Source/Forgewild`, `Content/Forgewild`, `Config`, `Scripts`, `Docs` | Establishes project-owned boundaries that later vertical slices extend |

## Stack Touched in Phase 1

- [ ] Project scaffold — `.uproject`, C++ module, game/editor targets, configs, build and test entry points
- [ ] Player route — packaged executable starts directly in `L_TechnicalProof`
- [ ] Real input interaction — keyboard movement/jump and mouse cursor targeting reach C++ gameplay behavior
- [ ] Runtime state path — player controller publishes a real `FTargetingResult` consumed by target presentation
- [ ] Rendered feedback — camera, world reticle, face/cell highlight, and three target states are visible in the map
- [ ] Delivery — documented clean build plus reproducible Win64 package and boot smoke

## Out of Scope (Deferred to Later Slices)

- Logical mineable world grid, mining, drops, inventory, hotbar, and placement
- Modular equipment data, assembly, visuals, and effects
- Enemies, combat, day-night threat, defeat, and recovery
- Save slots, schema migration, world-state restoration, and networking transport
- Production characters, environment kits, VFX, audio, menus, and final visual polish

## Subsequent Slice Plan

Each later phase adds a player-facing vertical slice without replacing this phase's project, input, camera, targeting, test, or packaging seams:

- Phase 2: Mine, collect, organize, and place against a logical world state.
- Phase 3: Discover, assemble, equip, compare, and disassemble a distinctive modular tool.
- Phase 4: Complete a threatened day-night surface-to-cave expedition.
- Phase 5: Save, quit, relaunch, and restore the exact sandbox session.
- Phase 6: Apply the original production visual language and meet measured release budgets.
