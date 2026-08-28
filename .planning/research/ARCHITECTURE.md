# Architecture Research: Project Forgewild

## Architectural Principle

Treat the game as a deterministic 2D sandbox simulation presented through a high-quality 3D scene. Gameplay truth lives in serializable domain state; Unreal Actors, meshes, animation, VFX, UI, and audio visualize or request changes to that truth.

## Major Components

| Component | Responsibility | Must not own exclusively |
|-----------|----------------|--------------------------|
| `ForgewildGameInstance` and subsystems | Save orchestration, profile/session lifetime services, data catalogs | Per-level mutable cell state |
| `WorldGridSubsystem` | Cell coordinates, chunk lookup, material IDs, integrity, edit commands, deltas | Render components or transient effects |
| `WorldGridRenderer` | Converts visible chunk state into authored 3D cell instances and updates dirty chunks | Authoritative cell contents |
| `InteractionTargetingComponent` | Projects mouse input to the gameplay plane, resolves target cell/actor, validates range and line of sight | Mining results or inventory mutation |
| `InventoryComponent` | Item stacks, capacity rules, stable item instances, add/remove transactions | UI widget state |
| `EquipmentAssemblyComponent` | Part compatibility, assembly recipe, calculated attributes/effects, equipped loadout | Mesh socket transforms as gameplay truth |
| `CombatComponent` | Damage requests, attack timing, hit resolution, knockback and status hooks | Animation-only event state |
| `TimeAndThreatSubsystem` | Day-night clock and threat schedule for the active world | Lighting implementation details |
| `SaveSubsystem` | Versioned snapshots, asynchronous writes, migration, atomic slot replacement | Raw Actor serialization |
| Presentation layer | Character animation, camera, meshes, materials, lighting, Niagara, UI, audio | Persistent item/world identity |

## Authoritative Data Model

```text
WorldSnapshot
├── SchemaVersion
├── WorldSeed / SliceId
├── TimeState
├── ChangedChunks[]
│   └── CellDelta[] {Coordinate, MaterialId, Health/Variant}
├── PlacedObjects[] {StableId, TransformOnPlane, ObjectType, State}
└── PlayerSnapshot
    ├── TransformOnPlane / SpawnId
    ├── Attributes
    ├── InventoryStacks[] {ItemId, Quantity, InstanceData}
    └── EquipmentAssemblies[] {AssemblyId, PartIds[], Durability, RolledState}
```

Use explicit schema versions and migration functions. Store asset references as stable primary asset IDs or project-owned IDs, not raw object pointers or display names.

## Mutable World Strategy

### Slice implementation

- Gameplay topology is a bounded 2D grid partitioned into small chunks.
- Each cell references a material definition and compact mutable state.
- Visible cells use authored 3D meshes through chunked instancing; cell variants hide the repeated-grid look.
- Midground/background scenery, foliage, ruins, and lighting are authored 3D layers and are not part of the diggable grid.
- Mining updates one logical cell, marks its chunk dirty, emits drops/effects, and records a save delta.
- Placement performs support, occupancy, reach, and protected-zone checks before committing a cell or placeable object.

### Evolution path

- Profile chunk rebuild time, memory, collision, navigation, lighting, and save-delta size before increasing world dimensions.
- If the slice proves the core loop, evaluate a specialized voxel/chunk renderer behind the same grid interface.
- Keep world commands independent of the renderer so future replication sends compact edits rather than mesh data.

## Equipment Composition

Each authored part is a Primary Data Asset containing:

- Stable part ID and part class
- Compatible socket and required/blocked tags
- Mesh and attachment metadata
- Base attribute contributions and modifiers
- Granted capability/effect tags
- Optional attack profile, VFX, audio, and animation references

The assembly resolver validates `Head/Blade + Handle + Core`, calculates a deterministic result, and produces an immutable runtime descriptor. Presentation builds the visible item from the same descriptor. Inventory stores part instances separately from assembled item identity so disassembly and persistence remain lossless.

## Future Co-op Seam

- Player input becomes intent commands such as `RequestMineCell`, `RequestPlaceCell`, and `RequestAssembleEquipment`.
- Authority validates distance, resources, compatibility, cooldown, and world state before applying commands.
- World edits use chunk/cell coordinates and compact material IDs; inventory uses transactional deltas.
- The first slice runs authority locally. A later listen server can own the same command path.
- Use Unreal's generic replication model first when networking begins. Re-evaluate Iris after it is no longer experimental for the selected shipping engine version.

## Build Order

1. Toolchain, repository/LFS policy, blank C++ project, automated smoke test
2. 2.5D movement, camera, input projection, and a greybox gameplay plane
3. Domain IDs, grid state, cell renderer, mining, pickup, inventory, placement
4. Equipment data, assembly resolver, preview/equip, attack profiles
5. Enemy/combat loop, day-night threat, progression route
6. Versioned save/load and packaged-build recovery tests
7. Visual target scene, authored assets, lighting, VFX, audio, UI, onboarding
8. Performance, accessibility, defect closure, and release-candidate packaging

