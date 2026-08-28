# Requirements: Project Forgewild

**Defined:** 2026-08-29  
**Core Value:** Players should feel that exploration matters because every ecological material and ancient component can change how the tools and weapons they assemble behave.

## User Stories

- As an explorer, I want to gather ecological materials and ancient parts so discoveries immediately expand what I can build.
- As a builder, I want to mine and place persistent world elements so the route and shelter reflect my decisions.
- As an equipment experimenter, I want to combine functional, handling, and core parts so different assemblies change how I play.
- As an action player, I want clear movement, targeting, combat, and threat feedback so the rich 3D scene remains readable.
- As a returning player, I want the game to restore my exact progress so a sandbox session feels dependable.

## v1 Requirements

### Foundation

- [ ] **FND-01**: Developer can open, compile, test, and package the Unreal Engine 5.8 C++ project for Windows from documented setup steps.
- [ ] **FND-02**: Repository tracks Unreal/source-art binary assets through Git LFS and excludes generated engine, build, and cache files.
- [ ] **FND-03**: Packaged Windows build can start a new game and reach the playable slice without editor-only dependencies.

### Movement and Camera

- [ ] **MOVE-01**: Player can move left and right, jump, fall, land, and traverse representative slopes and ledges on the constrained gameplay plane.
- [ ] **MOVE-02**: Camera follows the player with stable side-view composition, look-ahead, bounded depth, and no gameplay-blocking obstruction in the slice.
- [ ] **MOVE-03**: Player can use the mouse to select an in-range cell or interactable on the gameplay plane, with a visible valid or invalid target state.

### World Interaction

- [ ] **WRLD-01**: Player can travel through one authored nature-fantasy surface route into a luminous lost-technology cave and return.
- [ ] **WRLD-02**: Player can mine at least three readable resource material families, each with defined mining resistance and drop results.
- [ ] **WRLD-03**: A successfully mined cell changes the logical world, updates the visible chunk, produces the configured drop, and cannot be collected twice.
- [ ] **WRLD-04**: Player can place at least one structural cell or placeable object only where range, occupancy, support, inventory, and protected-zone rules allow it.
- [ ] **WRLD-05**: World transitions between day and night, and night creates an observable change in lighting and surface threat.

### Inventory

- [ ] **INV-01**: Player can collect dropped resources into stable, stackable inventory entries and receives clear pickup feedback.
- [ ] **INV-02**: Player can inspect inventory quantities, move supported items between inventory and hotbar, and select a hotbar item for use.
- [ ] **INV-03**: Mining, placement, assembly, and disassembly change inventory through validated transactions that cannot create or consume duplicate items.

### Modular Equipment

- [ ] **EQP-01**: Player can discover and retain authored parts in three classes: functional head or blade, handling component, and effect core.
- [ ] **EQP-02**: Player can preview whether three selected parts are compatible and see the resulting primary attributes and granted capabilities before assembly.
- [ ] **EQP-03**: Player can assemble a compatible part set into a stable equipment instance, equip it, and later disassemble it without losing its constituent part identities.
- [ ] **EQP-04**: Changing the functional part produces an observable change to attack or tool function such as damage type, reach, or attack shape.
- [ ] **EQP-05**: Changing the handling part produces an observable change to tempo or control such as attack speed, recovery, movement commitment, or reach handling.
- [ ] **EQP-06**: Changing the core produces an observable special behavior tied to ecological or lost-technology tags.
- [ ] **EQP-07**: Slice contains at least one useful hybrid assembly combining an ecological part with a lost-technology part.

### Combat and Threat

- [ ] **CMB-01**: Player can damage enemies with equipped assemblies and receives synchronized animation, hit, sound, health, and knockback feedback.
- [ ] **CMB-02**: Slice includes one surface or night pursuer and one cave defender with observably different movement or attack behavior.
- [ ] **CMB-03**: Player can take damage, be defeated, recover at a defined point, and continue without corrupting inventory or world state.
- [ ] **CMB-04**: At least two valid equipment assemblies create meaningfully different effective approaches to one slice enemy or obstacle.

### Persistence

- [ ] **SAVE-01**: Player can save, quit, relaunch, and continue from a selected save slot in the packaged Windows build.
- [ ] **SAVE-02**: Loading restores player location, attributes, inventory stacks, hotbar, assembled equipment, equipped item, world-cell edits, placed objects, and time of day.
- [ ] **SAVE-03**: Save data contains an explicit schema version and unsupported or corrupted data fails safely without overwriting the last known valid save.
- [ ] **SAVE-04**: Normal saves are written asynchronously and do not cause a visible gameplay freeze on target-class hardware.

### Presentation and Slice Completion

- [ ] **PRES-01**: Surface and cave demonstrate an original, cohesive nature-fantasy and lost-technology visual language using 3D depth, materials, lighting, VFX, animation, and audio.
- [ ] **PRES-02**: Mineable cells, valid targets, pickups, enemies, hazards, and the player remain readable against foreground, midground, and background detail during play.
- [ ] **PRES-03**: Player can complete a discoverable 20–30 minute loop of gathering, mining, first assembly, shelter or placement, cave exploration, combat, a meaningful part upgrade, and return or save.
- [ ] **PRES-04**: Game exposes graphics quality settings that preserve interaction readability and supports a documented minimum and target Windows hardware profile.
- [ ] **PRES-05**: Representative packaged-build profiling records frame time, memory, chunk-update latency, and save duration, and all approved slice budgets pass.

### Architecture Readiness

- [ ] **ARCH-01**: World cells, inventory, equipment assemblies, and player progression use stable serializable IDs and domain state independent of transient presentation Actors.
- [ ] **ARCH-02**: Mining, placement, inventory transfer, assembly, equip, damage, and recovery cross explicit request-validation-commit boundaries that can later be owned by a server.
- [ ] **ARCH-03**: Automated tests cover equipment compatibility and calculation, inventory transaction conservation, world edit persistence, and save-schema migration behavior.

## v2 Requirements

### Cooperative Play

- **NET-01**: Two players can host and join a listen-server session.
- **NET-02**: Players observe authoritative world edits, inventory outcomes, equipment assemblies, enemies, and time state consistently.
- **NET-03**: A reconnecting player recovers valid persistent character and world state.

### World Expansion

- **EXP-01**: Player can create and explore a seeded world larger than the authored vertical slice.
- **EXP-02**: World contains multiple ecological regions and lost-technology site families with distinct resources and threats.
- **EXP-03**: Progression includes broader crafting, equipment, enemy, and boss content.

### Release Systems

- **REL-01**: Player can configure accessibility, audio, controls, display, and localization-ready text settings required for public release.
- **REL-02**: Game supports achievements, crash reporting, analytics consent, and storefront packaging selected for the commercial milestone.

## Out of Scope

| Feature | Reason |
|---------|--------|
| Online co-op in the vertical slice | Core loop and authority boundaries are validated before transport and session work |
| Large procedural world | Authored scope gives faster evidence on gameplay and visual quality |
| Multiple complete biomes | One cohesive surface-and-cave route is sufficient to validate the slice |
| Boss progression ladder | Two enemy archetypes test combat and equipment differentiation first |
| NPC settlements, quests, farming, wiring, and vehicles | Content breadth follows proof of the signature loop |
| Arbitrary runtime terrain sculpting | The first slice uses deterministic cell edits to protect performance, save integrity, and readability |
| User-drawn equipment geometry | Authored modular parts preserve animation, collision, balance, and visual cohesion |
| Production networking backend | Sessions, services, prediction, and optimization begin in the co-op milestone |
| Copied reference-game content | Characters, assets, layouts, story, naming, and exact mechanics must be original |

## Acceptance Criteria

- A new player can complete the 20–30 minute loop in a packaged Windows build without developer intervention.
- The loop exposes gathering, mining, placement, assembly, combat, a meaningful equipment upgrade, day-night pressure, and persistence.
- At least two equipment assemblies produce an observable strategy or control difference.
- A save/load round trip restores every listed persistent state category exactly.
- Interaction remains readable and approved performance budgets pass on the documented target profile.
- Automated domain tests and packaged-build smoke tests pass from a clean checkout with required LFS assets.

## Definition of Done

- All v1 requirement checkboxes are implemented, verified, and mapped to completed roadmap phases.
- Required automated tests, functional tests, save recovery tests, and packaged-build smoke tests pass.
- Performance evidence and known limitations are documented.
- All committed binary assets have recorded source/license provenance and an original art-direction review.
- The vertical slice is tagged and recoverable from GitHub with its LFS objects.

## Traceability

| Requirement | Phase | Status |
|-------------|-------|--------|
| FND-01 | Phase 1 | Pending |
| FND-02 | Phase 1 | Pending |
| FND-03 | Phase 1 | Pending |
| MOVE-01 | Phase 1 | Pending |
| MOVE-02 | Phase 1 | Pending |
| MOVE-03 | Phase 1 | Pending |
| WRLD-02 | Phase 2 | Pending |
| WRLD-03 | Phase 2 | Pending |
| WRLD-04 | Phase 2 | Pending |
| INV-01 | Phase 2 | Pending |
| INV-02 | Phase 2 | Pending |
| INV-03 | Phase 2 | Pending |
| ARCH-01 | Phase 2 | Pending |
| ARCH-02 | Phase 2 | Pending |
| EQP-01 | Phase 3 | Pending |
| EQP-02 | Phase 3 | Pending |
| EQP-03 | Phase 3 | Pending |
| EQP-04 | Phase 3 | Pending |
| EQP-05 | Phase 3 | Pending |
| EQP-06 | Phase 3 | Pending |
| EQP-07 | Phase 3 | Pending |
| WRLD-01 | Phase 4 | Pending |
| WRLD-05 | Phase 4 | Pending |
| CMB-01 | Phase 4 | Pending |
| CMB-02 | Phase 4 | Pending |
| CMB-03 | Phase 4 | Pending |
| CMB-04 | Phase 4 | Pending |
| PRES-03 | Phase 4 | Pending |
| SAVE-01 | Phase 5 | Pending |
| SAVE-02 | Phase 5 | Pending |
| SAVE-03 | Phase 5 | Pending |
| SAVE-04 | Phase 5 | Pending |
| ARCH-03 | Phase 5 | Pending |
| PRES-01 | Phase 6 | Pending |
| PRES-02 | Phase 6 | Pending |
| PRES-04 | Phase 6 | Pending |
| PRES-05 | Phase 6 | Pending |

**Coverage:**
- v1 requirements: 37 total
- Mapped to phases: 37
- Unmapped: 0 ✓

---
*Requirements defined: 2026-08-29*  
*Last updated: 2026-08-29 after roadmap creation*
