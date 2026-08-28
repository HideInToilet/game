# Phase 1: Packaged 2.5D Technical Proof - Context

**Gathered:** 2026-08-29  
**Status:** Ready for planning

<domain>
## Phase Boundary

Create the Unreal Engine 5.8 C++ project and deliver a self-contained packaged Windows technical proof. The proof includes plane-constrained character movement, a stable perspective side-view camera, mouse projection onto the gameplay plane, and clear target feedback in a representative 2.5D scene. Mining, inventory, equipment, combat, persistence, and production visual polish remain outside this phase.

</domain>

<decisions>
## Implementation Decisions

### Character Movement Feel

- **D-01:** Movement should feel agile and responsive rather than heavy or momentum-driven.
- **D-02:** Ground movement uses rapid progressive acceleration and a short controlled stopping distance, preserving responsiveness without instantaneous visual sliding.
- **D-03:** Air control is strong enough for meaningful correction, with a brief transition when reversing direction.
- **D-04:** Jump height is variable: a short press produces a low jump and a held press produces a higher jump.
- **D-05:** Include coyote time, jump input buffering, and forgiving corner correction in the technical proof.
- **D-06:** Falling should be faster than rising, with restrained apex shaping; all feel-critical values must be centralized for playtest tuning.

### Camera Language

- **D-07:** Use a perspective 2.5D side camera to support scene depth and cinematic composition; do not use a flat orthographic look.
- **D-08:** Adapt the visual energy of Split Fiction's camera language to a stable side-view game: modest perspective depth, a slight downward angle, and layered scene composition.
- **D-09:** Use soft horizontal look-ahead and damped following. Camera response should support movement anticipation without lagging behind the character.
- **D-10:** Contextual framing is restrained. The camera does not freely rotate and avoids abrupt roll, zoom, or angle changes that would undermine targeting.
- **D-11:** Camera distance, field of view, look-ahead, damping, and vertical composition are exposed as tuning data for later playtests.

### Mouse Targeting Feedback

- **D-12:** Project the screen cursor onto the fixed gameplay plane, then resolve a single unambiguous target on that plane.
- **D-13:** Show both a world-space reticle and a target face/cell highlight.
- **D-14:** Valid, invalid, and out-of-range states use both color and shape/icon differences so feedback does not depend on color alone.
- **D-15:** The technical proof validates targeting across representative perspective depth, camera motion, ledges, slopes, and occluding scene elements.

### Prototype Visual Finish

- **D-16:** The playable route is a clean, readable graybox optimized for movement, camera, and targeting evaluation.
- **D-17:** Include one small nature-fantasy and lost-technology style corner demonstrating intended perspective depth, palette, lighting, and material contrast.
- **D-18:** Use placeholders with clear silhouettes; production characters, environment kits, VFX, audio, and final art remain Phase 6 work.

### the agent's Discretion

- Choose initial numeric values for acceleration, braking, air control, gravity, jump timing, camera damping, look-ahead, field of view, targeting colors, and highlight geometry. These values are provisional tuning defaults, not immutable design decisions.
- Choose the exact placeholder meshes, materials, lighting setup, and style-corner composition, provided all assets have clear provenance and do not expand into production art.
- Choose the exact Unreal class and asset organization during planning, while honoring the C++ core / Blueprint presentation split defined by project research.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Scope and Product Direction

- `.planning/PROJECT.md` — Product vision, core value, platform, presentation, originality, and long-term constraints.
- `.planning/ROADMAP.md` — Phase 1 boundary, goal, requirements, success criteria, and planned plan split.
- `.planning/REQUIREMENTS.md` — Locked Phase 1 requirements FND-01 through FND-03 and MOVE-01 through MOVE-03.

### Technical Direction

- `.planning/research/STACK.md` — Unreal Engine 5.8 stack, C++/Blueprint split, Enhanced Input, rendering, toolchain, testing, and Git LFS decisions.
- `.planning/research/ARCHITECTURE.md` — Authoritative data/presentation separation, major components, future integration boundaries, and recommended build order.
- `.planning/research/SUMMARY.md` — Prescriptive engine decision, first technical proof, key constraints, and primary risks.
- `.planning/research/PITFALLS.md` — Visual readability, mutable-world, packaging, binary-asset, and performance failure modes that later phases must avoid.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets

- No game code, Unreal project, source assets, components, or utilities exist yet.
- Planning documents and research are the only reusable project assets.

### Established Patterns

- No code conventions or module patterns exist yet; Phase 1 establishes them.
- Project research locks the engine to Unreal Engine 5.8 and assigns durable domain logic to C++ with Blueprint used for presentation and content wiring.
- Git history is clean and synchronized with GitHub; new binary assets require Git LFS policy before their first commit.

### Integration Points

- Create the Unreal project at repository root so `.uproject`, `Source/`, `Config/`, `Content/`, tests, and packaging scripts share the existing Git repository.
- Extend the existing `AGENTS.md` and planning artifacts only through the active GSD workflow.
- Phase 2 will build the logical world and interactions on top of the movement, camera, input, and targeting seams established here.

</code_context>

<specifics>
## Specific Ideas

- The user explicitly wants the camera language to reference Split Fiction: cinematic perspective, rich scene depth, and dynamic composition.
- The reference applies to camera energy and visual quality. The technical proof must translate it into an original, stable 2.5D side-view language rather than copying scenes, characters, layouts, or story material.
- The user prefers recommended defaults now and expects feel parameters to be adjusted after hands-on playtesting.

</specifics>

<deferred>
## Deferred Ideas

None — discussion stayed within the Phase 1 boundary.

</deferred>

---

*Phase: 1-Packaged 2.5D Technical Proof*  
*Context gathered: 2026-08-29*

