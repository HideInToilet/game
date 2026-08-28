# Phase 1: Packaged 2.5D Technical Proof - Discussion Log

> **Audit trail only.** Do not use as input to planning, research, or execution agents.
> Decisions are captured in CONTEXT.md — this log preserves the alternatives considered.

**Date:** 2026-08-29  
**Phase:** 1-Packaged 2.5D Technical Proof  
**Areas discussed:** Character movement feel, camera language, mouse targeting feedback, prototype visual finish

---

## Character Movement Feel

### Overall Direction

| Option | Description | Selected |
|--------|-------------|----------|
| Agile | Responsive movement suited to exploration and platforming | ✓ |
| Weighty | Stronger momentum and longer commitment | |

**User's choice:** Agile.  
**Notes:** Feel-critical values should remain easy to tune after playtesting.

### Ground Acceleration and Stopping

| Option | Description | Selected |
|--------|-------------|----------|
| Rapid progressive | Quickly reaches speed and stops over a short controlled distance | ✓ |
| Instant response | Full speed and full stop immediately | |
| Momentum movement | Longer acceleration and braking distance | |

**User's choice:** Rapid progressive.  
**Notes:** Preserve visual weight without weakening input response.

### Air Control

| Option | Description | Selected |
|--------|-------------|----------|
| Strong control | Meaningful correction with brief reversal transition | ✓ |
| Fully free | Air movement nearly identical to ground control | |
| Limited control | Jump direction largely committed at takeoff | |

**User's choice:** Strong control.  
**Notes:** Supports exploration, building, and later platform traversal.

### Jump Forgiveness

| Option | Description | Selected |
|--------|-------------|----------|
| Variable plus forgiveness | Low/high jump, coyote time, buffer, and corner correction | ✓ |
| Fixed plus forgiveness | One jump height with timing assists | |
| Fixed strict | One jump height without timing assists | |

**User's choice:** Use the recommended option.  
**Notes:** User approved recommended defaults and will revise after hands-on play.

---

## Camera Language

| Option | Description | Selected |
|--------|-------------|----------|
| Perspective cinematic 2.5D | Scene depth, mild downward angle, damping, and restrained dynamic framing | ✓ |
| Orthographic diorama | Flat scale and minimal perspective depth | |
| Free dynamic camera | Larger rotation and zoom changes | |

**User's choice:** Reference Split Fiction's camera language.  
**Notes:** Adapt cinematic perspective and layered composition to a stable side-view gameplay plane.

---

## Mouse Targeting Feedback

| Option | Description | Selected |
|--------|-------------|----------|
| Plane projection plus dual feedback | World reticle and target highlight with color and shape states | ✓ |
| Cursor-only | Screen cursor without explicit world reticle | |
| Free-depth ray target | Select arbitrary scene depth | |

**User's choice:** Delegated to the agent's recommendation.  
**Notes:** Target resolution must remain unambiguous despite perspective depth.

---

## Prototype Visual Finish

| Option | Description | Selected |
|--------|-------------|----------|
| Graybox plus style corner | Readable test route with one small visual-target sample | ✓ |
| Pure graybox | Functional geometry only | |
| Production art pass | Broad final-quality assets during Phase 1 | |

**User's choice:** Delegated to the agent's recommendation.  
**Notes:** Production visual work remains in Phase 6.

## the agent's Discretion

- Initial movement, jump, camera, and targeting tuning values.
- Exact placeholder assets, highlight implementation, and style-corner composition.
- Unreal project/module organization within the approved architecture.

## Deferred Ideas

None.

