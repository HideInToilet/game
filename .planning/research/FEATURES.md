# Feature Research: Project Forgewild

**Scope:** A polished 30-minute 2.5D vertical slice

## Table Stakes for the Slice

### Character and Camera

- Responsive horizontal movement, jump, fall, landing, and slope handling
- Stable side-view camera with authored depth, look-ahead, and obstruction handling
- Mouse targeting projected onto the gameplay plane
- Clear state feedback for interaction range, selected cell, damage, and pickup

### Mutable World

- Deterministic cell selection, mining time, break result, pickup spawn, and placement validation
- At least three resource cell/material families with distinct readability
- A compact surface-to-cave route with one safe return path
- Player-placed structural cells or objects that persist after reload

### Inventory and Equipment

- Stackable resources with stable item IDs
- Hotbar selection and a compact inventory
- Three part classes: functional head or blade, handling component, and effect core
- Compatibility rules, calculated attributes, preview, assembly, equip, and disassembly
- At least several combinations that feel mechanically different, not merely numerically different

### Survival and Combat

- Health, damage, knockback, defeat, and recovery loop
- Two enemy archetypes with distinct pressure: one surface/night pursuer and one cave defender
- Day-night transition that changes threat or opportunity
- Basic resource progression that leads the player from gathering tool to assembled combat tool

### Persistence and Delivery

- New game, save, quit, load, and continue
- Persist player state, inventory, equipment assembly, world-cell deltas, placed objects, and time of day
- Windows packaged build with configurable graphics quality and controls
- A guided but non-modal first-play path that lets a new player discover the core loop

## Differentiators to Prove Early

### Modular Equipment Identity

- Parts have visual sockets and silhouettes that remain readable during play
- Each part contributes tagged capabilities, attributes, and effects
- The assembled item has a deterministic identity derived from part IDs and versioned rules
- One ecological material family and one lost-technology family produce a meaningful hybrid build

### World-to-Equipment Causality

- Resource location and environmental context forecast what a component can do
- Mining and exploration rewards immediately expand equipment choices
- The cave contains a component that changes how the player approaches a previously seen obstacle or enemy

### High-Quality 2.5D Presentation

- Rich static scene depth and lighting frame a readable mutable gameplay plane
- Mining, assembly, combat, and nightfall each have a distinct audiovisual signature
- The authored slice demonstrates a coherent original nature-fantasy and lost-technology art language

## Deferred Capabilities

- Online co-op and session services
- Large procedural world generation
- Broad biome catalog and production-scale content progression
- Boss ladder, quests, NPC settlements, farming, wiring, vehicles, and mod support
- Arbitrary geometry carving or user-drawn equipment meshes
- Final commercial economy, achievements, localization breadth, and platform expansion

## Feature Dependencies

1. Stable IDs and domain structs precede inventory, save, and equipment.
2. The logical grid precedes mining, placement, persistence, and later replication.
3. Input projection and camera rules precede interaction tuning and combat feel.
4. Equipment resolution precedes final animation, VFX, enemy balance, and progression.
5. A greybox loop precedes high-cost environment art.
6. Save/load and packaged-build checks begin before content polish, not after it.

