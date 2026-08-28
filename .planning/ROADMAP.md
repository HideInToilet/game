# Roadmap: Project Forgewild

## Overview

The vertical-slice roadmap grows one continuously playable Windows build. It begins with a packaged 2.5D movement and targeting proof, adds a persistent logical world and resource loop, proves modular equipment as the signature choice, turns those systems into a threatened surface-to-cave expedition, makes the session dependable through versioned persistence, and finally applies the original high-quality visual target under measured performance budgets.

## Phases

**Phase Numbering:**
- Integer phases are planned milestone work.
- Decimal phases are urgent insertions and appear between surrounding integers.

- [ ] **Phase 1: Packaged 2.5D Technical Proof** - A Windows build proves movement, camera, targeting, toolchain, and iteration path.
- [ ] **Phase 2: Mine, Collect, and Build** - The player can change a logical world, collect resources, manage items, and place structures.
- [ ] **Phase 3: Forge a Distinct Tool** - Exploration rewards become compatible parts that assemble into visibly different equipment.
- [ ] **Phase 4: Survive the Surface-to-Cave Expedition** - The equipment and world systems form a discoverable day-night combat loop.
- [ ] **Phase 5: Leave and Reliably Return** - The packaged game safely restores the complete sandbox session and guards its data rules.
- [ ] **Phase 6: Visual Slice Release Candidate** - Original art, readability, quality tiers, and performance turn the loop into a polished slice.

## Phase Details

### Phase 1: Packaged 2.5D Technical Proof
**Goal:** Deliver a packaged Windows build in which the player can move and accurately target a representative 2.5D scene.
**Mode:** mvp
**Depends on:** Nothing
**Requirements:** FND-01, FND-02, FND-03, MOVE-01, MOVE-02, MOVE-03
**Success Criteria:**
1. A clean checkout with required LFS assets can be compiled, tested, and packaged from documented steps.
2. The packaged build starts a playable map without editor-only content or dependencies.
3. The player moves, jumps, lands, and crosses representative ledges and slopes on a constrained plane.
4. Camera composition remains stable and mouse targeting resolves the intended valid or invalid gameplay-plane target.
**Plans:** 3 plans

Plans:
**Wave 1**
- [ ] 01-01: Bootstrap Unreal 5.8 C++ project, Git LFS policy, generated-file exclusions, and clean-build documentation.

**Wave 2** *(blocked on Wave 1 completion)*
- [ ] 01-02: Implement plane-constrained character movement, side-view camera, and Enhanced Input actions.

**Wave 3** *(blocked on Wave 2 completion)*
- [ ] 01-03: Implement mouse-to-plane targeting, target feedback, automated smoke coverage, and first packaged build.

### Phase 2: Mine, Collect, and Build
**Goal:** Let the player mine a deterministic world segment, collect resources, manage a hotbar, and place structures.
**Mode:** mvp
**Depends on:** Phase 1
**Requirements:** WRLD-02, WRLD-03, WRLD-04, INV-01, INV-02, INV-03, ARCH-01, ARCH-02
**Success Criteria:**
1. The player mines three readable material families and each valid edit updates the correct visible cell exactly once.
2. Drops enter stable stackable inventory entries with clear feedback, and the player can organize and select hotbar items.
3. Placement succeeds only when range, occupancy, support, protected-zone, and inventory rules pass.
4. Mining, pickup, inventory movement, and placement conserve item quantities through explicit request-validation-commit paths.
5. World, inventory, and player state exist as serializable domain data rather than only as presentation Actors.
**Plans:** 3 plans

Plans:
- [ ] 02-01: Build stable IDs, chunked logical grid state, authored 3D cell rendering, and dirty-chunk updates.
- [ ] 02-02: Add mining resistance, drops, pickups, stackable inventory, hotbar, and interaction feedback.
- [ ] 02-03: Add validated placement, protected zones, transaction conservation tests, and packaged-loop verification.

### Phase 3: Forge a Distinct Tool
**Goal:** Let the player discover, preview, assemble, equip, compare, and disassemble meaningful three-part equipment.
**Mode:** mvp
**Depends on:** Phase 2
**Requirements:** EQP-01, EQP-02, EQP-03, EQP-04, EQP-05, EQP-06, EQP-07
**Success Criteria:**
1. The player obtains authored functional, handling, and core parts with stable identities and understandable compatibility.
2. Assembly preview explains validity, calculated attributes, and granted capabilities before inventory changes occur.
3. A valid assembly can be equipped and disassembled without losing or duplicating constituent parts.
4. Swapping each of the three part classes creates an observable difference in function, tempo/control, or special behavior.
5. At least one useful hybrid combines an ecological part with a lost-technology part.
**Plans:** 3 plans

Plans:
- [ ] 03-01: Define Primary Data Assets, Gameplay Tags, part schemas, compatibility rules, and starter part catalog.
- [ ] 03-02: Implement deterministic assembly resolver, preview UI, inventory transaction, equip, and disassembly.
- [ ] 03-03: Implement modular visuals and distinct functional, handling, core, and hybrid behavior tests.

### Phase 4: Survive the Surface-to-Cave Expedition
**Goal:** Turn mining, building, and equipment choice into a discoverable 20–30 minute day-night combat expedition.
**Mode:** mvp
**Depends on:** Phase 3
**Requirements:** WRLD-01, WRLD-05, CMB-01, CMB-02, CMB-03, CMB-04, PRES-03
**Success Criteria:**
1. A new player can travel from the surface into the luminous cave, acquire a meaningful upgrade, and return without developer instruction.
2. Day becomes night with an observable lighting and threat change that affects surface preparation.
3. A night pursuer and cave defender apply distinct movement or attack pressure with clear combat feedback.
4. Defeat and recovery preserve valid inventory and world state and allow the expedition to continue.
5. Two equipment assemblies produce meaningfully different effective approaches to an enemy or obstacle.
**Plans:** 3 plans

Plans:
- [ ] 04-01: Author the greybox surface-to-cave route, progression beats, day-night clock, and discoverable guidance.
- [ ] 04-02: Implement health, damage, attack timing, hits, knockback, defeat/recovery, and audiovisual combat feedback.
- [ ] 04-03: Implement two enemy archetypes, tune equipment counterplay, and verify the complete timed expedition loop.

### Phase 5: Leave and Reliably Return
**Goal:** Make the sandbox session safely persistent and protect its core domain invariants with automated tests.
**Mode:** mvp
**Depends on:** Phase 4
**Requirements:** SAVE-01, SAVE-02, SAVE-03, SAVE-04, ARCH-03
**Success Criteria:**
1. The player saves, quits, relaunches, selects a slot, and resumes in the packaged build.
2. Player, inventory, hotbar, equipment, world edits, placed objects, and time state survive an exact round trip.
3. Unsupported or corrupted data fails safely without replacing the last known valid save.
4. Asynchronous normal saves stay within the approved hitch budget on target-class hardware.
5. Automated tests protect equipment calculation, inventory conservation, world-edit persistence, and save migrations.
**Plans:** 3 plans

Plans:
- [ ] 05-01: Define versioned snapshots, stable references, migrations, slot metadata, and atomic save policy.
- [ ] 05-02: Implement asynchronous save/load orchestration, exact restoration, corruption recovery, and UI flow.
- [ ] 05-03: Complete domain automation, functional round-trip tests, packaged recovery tests, and save profiling.

### Phase 6: Visual Slice Release Candidate
**Goal:** Deliver an original, readable, scalable, and measured visual-quality release candidate of the complete slice.
**Mode:** mvp
**Depends on:** Phase 5
**Requirements:** PRES-01, PRES-02, PRES-04, PRES-05
**Success Criteria:**
1. Surface and cave communicate a cohesive original nature-fantasy and lost-technology identity through scene depth, materials, light, animation, VFX, and audio.
2. Player, enemies, mineable cells, targets, pickups, and hazards remain readable through the full loop at every supported quality tier.
3. The packaged build exposes documented graphics settings and runs on the approved minimum and target Windows profiles.
4. Frame time, memory, chunk-update latency, save duration, smoke tests, and known limitations are recorded and all release budgets pass.
**Plans:** 3 plans

Plans:
- [ ] 06-01: Establish original art-direction bible, asset provenance, target scene, character/part silhouettes, and environment kit.
- [ ] 06-02: Apply production lighting, materials, set dressing, animation, VFX, audio, UI, and readability passes to the full route.
- [ ] 06-03: Implement quality tiers, optimize and profile packaged builds, close verification findings, and tag the release candidate.

## Progress

**Execution Order:** 1 → 2 → 3 → 4 → 5 → 6

| Phase | Plans Complete | Status | Completed |
|-------|----------------|--------|-----------|
| 1. Packaged 2.5D Technical Proof | 0/3 | Not started | - |
| 2. Mine, Collect, and Build | 0/3 | Not started | - |
| 3. Forge a Distinct Tool | 0/3 | Not started | - |
| 4. Survive the Surface-to-Cave Expedition | 0/3 | Not started | - |
| 5. Leave and Reliably Return | 0/3 | Not started | - |
| 6. Visual Slice Release Candidate | 0/3 | Not started | - |

