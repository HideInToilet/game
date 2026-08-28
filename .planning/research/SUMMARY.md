# Project Research Summary: Project Forgewild

**Researched:** 2026-08-29  
**Confidence:** High for engine and slice architecture; medium for final world-renderer evolution until a performance spike is measured

## Decision

Build the first vertical slice in **Unreal Engine 5.8** as a C++ project with Blueprint-driven presentation and content. Use a constrained 2.5D gameplay plane, a deterministic 2D cell grid, and authored 3D cell instances for mining and placement. Reserve Nanite/Lumen-heavy scene complexity for static framing, midground, background, ruins, foliage, and characters where it creates visual value without complicating persistence or future replication.

## Why This Fits

- Unreal best matches the selected stylized high-end 3D target and Windows release intent.
- Plane-constrained gameplay keeps aiming, mining, building, combat, camera composition, save deltas, and future network messages tractable.
- Primary Data Assets and Gameplay Tags support a scalable modular equipment catalog.
- Unreal SaveGame and Gameplay Framework provide the right primitives for versioned persistence and later authoritative co-op.
- The architecture proves the signature equipment loop before committing to a large world renderer or content catalog.

## First Technical Proof

Before production art, build a small packaged scene that demonstrates:

1. Responsive plane-constrained movement and mouse-to-cell targeting.
2. A 64×32 representative grid segment rendered in chunks.
3. Mine, drop, collect, place, save, quit, load, and exact restoration.
4. One three-part assembled tool whose component swap visibly changes behavior.
5. A static high-quality background/ruin set with the intended lighting tier.
6. Frame-time, memory, chunk-update, collision, and save-size measurements.

## Requirements Implications

- The vertical slice needs explicit performance, save-integrity, and packaged-build requirements, not only gameplay features.
- Equipment combinations must change observable behavior.
- The mutable world must be defined by logical state and compact deltas.
- Multiplayer transport remains deferred, but all mutations cross an authority/validation boundary.
- Original art direction and asset provenance are part of release quality.

## Primary Risks

1. Mutable terrain eroding the visual target or frame budget.
2. A rich 3D scene reducing interaction readability.
3. Equipment breadth arriving before meaningful combination depth.
4. Save-schema fragility in a long-lived sandbox.
5. Binary asset growth and Git LFS limits.

## Recommended Next Step

Define testable v1 requirements around the 30-minute slice, choose a vertical MVP roadmap, then make the first phase a packaged technical proof rather than a content-production phase.

