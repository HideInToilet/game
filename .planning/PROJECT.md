# Project Forgewild (Working Title)

## What This Is

Project Forgewild is a Windows PC 2.5D sandbox action-adventure with stylized, high-quality 3D characters, lighting, and environments. It combines a Terraria-like loop of gathering, mining, crafting, building, exploration, combat, and progression with a signature modular equipment system set in a nature-fantasy world shaped by lost technology.

The first release target is single-player. World, inventory, equipment, and character state should be structured so that two-player online co-op can be added in a later milestone without redesigning the game model.

## Core Value

Players should feel that exploration matters because every ecological material and ancient component can change how the tools and weapons they assemble behave.

## Requirements

### Validated

(None yet — ship to validate)

### Active

- [ ] Deliver a polished 30-minute vertical slice on Windows PC.
- [ ] Present a high-quality stylized 3D nature-fantasy surface and luminous cave in a 2.5D side-view format.
- [ ] Let the player move, jump, gather, mine, collect resources, and place world objects with keyboard and mouse.
- [ ] Let the player assemble usable equipment from three component classes such as head or blade, handle, and core.
- [ ] Make equipment components visibly and mechanically affect damage, speed, reach, and special effects.
- [ ] Include a compact surface-to-cave exploration route containing natural resources and lost-technology components.
- [ ] Include basic building, a day-night transition, two enemy types, combat, and player progression.
- [ ] Save and restore the world, player, inventory, placed objects, and assembled equipment.
- [ ] Keep authoritative gameplay state serializable and separable from presentation so future co-op remains feasible.

### Out of Scope

- Online multiplayer in the first vertical slice — state boundaries are prepared now; networking follows after the core loop is proven.
- A large procedurally generated world in the first vertical slice — a compact authored test area gives faster feedback on play and visual quality.
- Multiple complete biomes and large content catalogs in the first vertical slice — the first milestone validates one cohesive surface-and-cave experience.
- Production-scale boss progression — early combat uses two enemy archetypes to validate equipment feel and threat pressure.
- User-generated equipment geometry — equipment uses authored modular parts so combinations remain readable, animatable, and balanceable.

## Context

- The project starts from an empty Git repository connected to GitHub.
- The intended audience is Windows PC players who enjoy exploration, survival preparation, creative building, and equipment experimentation.
- The experience begins with a balanced adventure rhythm: gather and prepare during safer periods, build shelter, explore underground, and face increased danger at night.
- The primary differentiator is equipment construction. A part-slot model is the initial direction: a head or blade defines the main function, a handle shapes speed and feel, and a core supplies special behavior.
- Living ecology and ancient underground civilization support the equipment system by supplying distinct material families, component effects, discoveries, and progression gates.
- The visual reference is the colorful, cinematic, stylized 3D scene quality of Split Fiction, applied to an original nature-fantasy and lost-technology identity rather than copied characters, assets, environments, or story material.
- The first playable milestone is a polished vertical slice of roughly 30 minutes, not a breadth-first content prototype.

## Constraints

- **Platform**: Windows PC first — initial controls target keyboard and mouse.
- **Presentation**: 2.5D side-view gameplay using 3D assets, lighting, particles, and scene depth — gameplay readability must survive visual richness.
- **Product intent**: Long-term commercial-quality development — systems should support iteration, testing, and content growth.
- **Milestone scope**: First delivery is one small surface-and-cave route with three equipment component classes, two enemy types, building, day-night change, and persistence.
- **Multiplayer evolution**: First milestone is single-player — gameplay data must remain serializable and presentation-independent to preserve a future co-op path.
- **Originality**: References define quality and genre expectations, not reusable content — all art direction, lore, assets, naming, and exact mechanics must establish an original identity.
- **Performance**: Destructible and placeable world elements must be bounded and profiled early because high-fidelity 3D presentation and mutable terrain compete for frame time and memory.

## Key Decisions

| Decision | Rationale | Outcome |
|----------|-----------|---------|
| Build for Windows PC first | Keyboard and mouse suit precise mining, placement, inventory, and equipment assembly | — Pending |
| Use a 2.5D side-view format with 3D presentation | Preserves sandbox readability while supporting richer lighting, depth, and scene composition | — Pending |
| Make modular equipment assembly the primary differentiator | Gives every material and exploration reward a direct role in player expression and progression | — Pending |
| Use nature fantasy and lost technology as the first world theme | Unifies living ecology, luminous caves, ruins, and modular equipment components | — Pending |
| Ship single-player before co-op | Validates the core loop while allowing state and architecture to prepare for later networking | — Pending |
| Start with a polished 30-minute vertical slice | Tests visual target, world interaction, equipment feel, combat, building, and persistence in one playable experience | — Pending |
| Use authored equipment parts | Keeps combinations visually coherent and technically achievable while retaining meaningful customization | — Pending |

## Evolution

This document evolves at phase transitions and milestone boundaries.

**After each phase transition:**
1. Requirements invalidated? Move them to Out of Scope with a reason.
2. Requirements validated? Move them to Validated with a phase reference.
3. New requirements emerged? Add them to Active.
4. Decisions to log? Add them to Key Decisions.
5. "What This Is" still accurate? Update it if the project has drifted.

**After each milestone:**
1. Review every section.
2. Confirm the Core Value is still the right priority.
3. Audit Out of Scope and its rationale.
4. Update Context with the current product state and feedback.

---
*Last updated: 2026-08-29 after initialization*
