---
phase: 01
slug: packaged-2-5d-technical-proof
status: draft
nyquist_compliant: true
wave_0_complete: false
created: 2026-08-29
---

# Phase 1 — Validation Strategy

> Per-phase validation contract for fast feedback during execution and a packaged-build quality gate at phase completion.

## Test Infrastructure

| Property | Value |
|---|---|
| **Framework** | Unreal Engine 5.8 Automation Test Framework plus UAT BuildCookRun |
| **Config file** | `Config/DefaultEngine.ini` and test sources created in Wave 1 |
| **Quick run command** | `Scripts/RunAutomationTests.ps1 -Filter 'Forgewild.Targeting|Forgewild.Movement'` |
| **Full suite command** | `Scripts/RunPhase1Verification.ps1` |
| **Estimated runtime** | Quick: ~1–3 minutes after editor binaries exist; full: ~10–30 minutes depending on shader/DDC state |

Commands are defined as PowerShell entry points because the supported build target is Windows. Scripts must quote paths and accept an explicit or documented D:-drive engine location.

## Sampling Rate

- **After every task commit:** Run the task's static check or focused `Scripts/RunAutomationTests.ps1` filter.
- **After every plan wave:** Run all automation available at that wave; run `Scripts/RunPhase1Verification.ps1` after Wave 3.
- **Before `$gsd-verify-work`:** All `Forgewild.*` tests, UAT packaging, packaged boot, and manual UAT must be green.
- **Max feedback latency:** 3 minutes for focused automation; package feedback is the explicit end-of-wave exception.

## Per-Task Verification Map

| Task ID | Plan | Wave | Requirement | Threat Ref | Secure Behavior | Test Type | Automated Command | File Exists | Status |
|---|---:|---:|---|---|---|---|---|---|---|
| 01-01-01 | 01 | 1 | FND-01 | T-04 | Scripts use quoted, resolved project/output paths | static/toolchain | `Scripts/VerifyRepository.ps1` | ❌ W1 | ⬜ pending |
| 01-01-02 | 01 | 1 | FND-02 | T-01/T-02/T-03 | Only provenance-known LFS assets are tracked; generated files stay untracked | repository | `Scripts/VerifyRepository.ps1` | ❌ W1 | ⬜ pending |
| 01-01-03 | 01 | 1 | FND-01 | T-04 | Clean project compiles with documented supported toolchain | compile/smoke | `Scripts/BuildEditor.ps1` | ❌ W1 | ⬜ pending |
| 01-02-01 | 02 | 2 | MOVE-01 | — | N/A | C++ automation | `Scripts/RunAutomationTests.ps1 -Filter 'Forgewild.Movement'` | ❌ W2 | ⬜ pending |
| 01-02-02 | 02 | 2 | MOVE-01 | — | N/A | functional/manual | `Scripts/RunAutomationTests.ps1 -Filter 'Forgewild.Smoke.TechnicalProofMap'` | ❌ W2 | ⬜ pending |
| 01-02-03 | 02 | 2 | MOVE-02 | — | N/A | map smoke/manual | `Scripts/RunAutomationTests.ps1 -Filter 'Forgewild.Smoke.TechnicalProofMap'` | ❌ W2 | ⬜ pending |
| 01-03-01 | 03 | 3 | MOVE-03 | — | N/A | C++ automation | `Scripts/RunAutomationTests.ps1 -Filter 'Forgewild.Targeting'` | ❌ W3 | ⬜ pending |
| 01-03-02 | 03 | 3 | MOVE-03 | — | N/A | functional/manual | `Scripts/RunAutomationTests.ps1 -Filter 'Forgewild.Smoke.TechnicalProofMap'` | ❌ W3 | ⬜ pending |
| 01-03-03 | 03 | 3 | FND-03 | T-01/T-03/T-04 | Package contains only expected project/LFS content and launches without editor dependency | package/boot | `Scripts/RunPhase1Verification.ps1` | ❌ W3 | ⬜ pending |

## Wave 0 Requirements

Wave 1 is the infrastructure wave because no Unreal project or test runner exists yet:

- [ ] `Scripts/VerifyToolchain.ps1` — confirms UE 5.8, supported VS/MSVC/SDK, Git LFS, and usable D:-drive locations.
- [ ] `Scripts/VerifyRepository.ps1` — checks required LFS patterns, ignored generated paths, provenance coverage, and project metadata.
- [ ] `Scripts/BuildEditor.ps1` — builds the editor target from a clean command entry point.
- [ ] `Scripts/RunAutomationTests.ps1` — runs a non-watch Unreal automation filter and returns a failing process status on test failure.
- [ ] `Source/Forgewild/Tests/ForgewildFoundationTests.cpp` — initial tuning/project smoke tests.

## Manual-Only Verifications

| Behavior | Requirement | Why Manual | Test Instructions |
|---|---|---|---|
| Agile ground/air control and variable jump feel | MOVE-01 | Feel quality and animation/physics coherence require human judgment | In packaged build, traverse flat, slope, gap, low/high ledges; compare tap/held jumps; deliberately use coyote, buffered jump, reversal, and ceiling corner cases |
| Stable Split Fiction-inspired side-view composition | MOVE-02 | Composition, motion comfort, anticipation, and obstruction are perceptual | Traverse route both directions at varied speeds; confirm soft look-ahead, mild downward perspective, no free rotation/roll/abrupt zoom, and no gameplay-blocking foreground obstruction |
| Target feedback readability | MOVE-03 | Color-plus-shape clarity and perceived cursor/target agreement are visual | While stationary and moving camera, sweep every target class across ledges, slope, depth scenery, and occluders; confirm one state/target and distinguish all three states without relying on color |
| Original style-corner direction | Phase context D-17/D-18 | Originality and visual-language fit are art-direction judgments | Confirm the corner suggests nature fantasy plus lost technology through project-owned primitives/materials and does not reproduce a recognizable reference-game scene |

## Validation Sign-Off

- [x] All planned tasks have an automated verification or an explicit Wave 1 infrastructure dependency.
- [x] Sampling continuity: no three consecutive tasks lack automated verification.
- [x] Wave 1 covers every currently missing test/build entry point.
- [x] No watch-mode flags are used.
- [x] Focused feedback target is under three minutes after engine warm-up.
- [x] `nyquist_compliant: true` is set in frontmatter.

**Approval:** Planning-approved 2026-08-29; execution sign-off pending.
