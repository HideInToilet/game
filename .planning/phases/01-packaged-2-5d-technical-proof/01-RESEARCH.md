# Phase 1 Research: Packaged 2.5D Technical Proof

**Researched:** 2026-08-29  
**Status:** Complete  
**Confidence:** High for the engine/toolchain and gameplay-framework choices; medium for initial feel values until hands-on tuning

## Research Question

What is the smallest Unreal Engine 5.8 implementation that proves the Windows toolchain, a responsive plane-constrained character, a stable perspective side camera, mouse targeting on the gameplay plane, clear target feedback, automated checks, and a self-contained packaged build?

## Recommendation

Build a blank Unreal Engine 5.8 C++ game named `Forgewild`, using one runtime module and a deliberately small authored proof map. Put durable behavior in C++ and use Blueprint/assets only for input mappings, presentation wiring, placeholder meshes/materials, and the proof-map composition.

The end-to-end capability for this phase is:

> A player launches a packaged Windows executable, moves and variable-jumps through a short 2.5D route, and uses the mouse to receive an unambiguous valid, invalid, or out-of-range target on the fixed gameplay plane.

## Local Environment Findings

The repository currently contains planning documents only. A read-only workstation audit on 2026-08-29 found:

| Dependency | Current state | Planning consequence |
|---|---|---|
| Unreal Engine 5.8 | Not detected in the normal Epic installation locations | Plan 01-01 begins with a toolchain gate before project generation |
| Visual Studio / MSBuild | Not detected in the normal installation locations | Install a supported C++ workload before compiling the project |
| Git LFS | Not installed | Install and initialize LFS before the first `.uasset` or `.umap` commit |
| C: free space | About 11 GB | Do not place the engine, project cache, or package output on C: |
| D: free space | About 411 GB | Use D: for UE 5.8, the repository, Derived Data Cache where configurable, and build/package output |

Epic's installer allows choosing the engine location and shows component storage before installation. Install the binary engine on D:, keep only Windows target support and the components needed for this slice, and re-check free space before downloading. The project already resides on D:.

## Supported Toolchain Baseline

Unreal Engine 5.8's release notes and Visual Studio setup guide establish this Windows baseline:

| Tool | Phase baseline |
|---|---|
| Engine | Unreal Engine 5.8 binary build from Epic Games Launcher |
| IDE | Visual Studio 2026 18.0+ preferred; Visual Studio 2022 17.14+ supported fallback |
| MSVC | 14.50 recommended; 14.38 minimum |
| Windows SDK | 10.0.26100 recommended; 10.0.22621 minimum |
| VS workload | Game development with C++ |
| VS optional tools | Visual Studio Tools for Unreal Engine, Blueprint debugger tools, Unreal Engine Test Adapter |
| Git LFS | 3.7.1 or newer, followed by one-time `git lfs install` for the user account |

For repeatability, commit a `.vsconfig` that requests the native game workload and Unreal integrations. Do not commit generated solution, build, cache, or packaged-output files.

## Implementation Pattern

### Project and class seams

Use one module (`Forgewild`) with these initial runtime classes:

| Class / asset | Responsibility |
|---|---|
| `AForgewildCharacter` | Own movement intent, variable jump, coyote/buffer timing, facing, and corner-correction requests |
| `UForgewildMovementTuning` | Centralize feel-critical values as project-owned tuning data; C++ defaults remain usable without an asset |
| `AForgewildPlayerController` | Own cursor visibility, deprojection, cursor ray/gameplay-plane intersection, and target-state publication |
| `UForgewildTargetingComponent` | Resolve one candidate against range and targetable geometry; expose state independent of the visual actors |
| `AForgewildCameraRig` or character camera components | Perspective spring arm/camera, soft look-ahead, damped follow, fixed orientation, bounded depth |
| `AForgewildTargetIndicator` | World reticle plus color-and-shape state presentation; never owns target truth |
| `AForgewildGameMode` | Select the phase character/controller and start the proof map |
| `L_TechnicalProof` | Short movement/targeting route and one compact nature-fantasy/lost-tech style corner |

Keep target resolution as a value result such as `FTargetingResult { State, WorldPoint, HitActor, Distance }`. Phase 2 can replace the representative targetable surfaces with logical grid cells without moving cursor math or feedback ownership into the renderer.

### Plane-constrained movement

`UCharacterMovementComponent` already exposes planar constraints. Enable the constraint, set a custom plane normal for the depth axis, and snap the updated component to the plane at initialization. Keep all locomotion on the remaining horizontal/vertical axes.

Start with Unreal's `ACharacter` rather than the experimental Mover system. The mature Character Movement component is enough for the phase goal and reduces toolchain and behavior risk.

Implement the agreed feel as small, testable additions around Character Movement:

- Rapid but progressive ground acceleration and strong braking.
- Strong air control with a short reversal transition.
- Variable jump by cutting upward velocity on early release.
- Coyote and jump-buffer timers owned by the character.
- Faster fall than rise through a bounded fall-gravity multiplier.
- A small swept corner-correction attempt only when upward movement is blocked near a ledge.

Every feel value must be editor-visible and have a safe C++ default. Initial numbers are tuning hypotheses, not acceptance criteria; the acceptance criteria are observable behaviors and bounded ranges.

### Input

Enhanced Input is enabled by default in current UE5 projects and provides Input Actions, Mapping Contexts, Modifiers, and Triggers. Create actions for horizontal movement and jump, plus a default keyboard/mouse mapping context. Bind action semantics in C++; keep device mappings in assets so later rebinding does not require rewriting movement code.

### Camera

Use a perspective `UCameraComponent` behind a `USpringArmComponent` or equivalent camera rig. The spring arm provides collision probing and camera-lag controls. Lock yaw/roll, use a modest downward pitch, and calculate a bounded horizontal look-ahead from facing/input rather than exposing free rotation.

Use camera lag conservatively because too much lag works against precise targeting. Expose arm length, field of view, pitch, vertical offset, look-ahead distance, follow interpolation, and maximum lag distance. The proof route must include foreground/occlusion geometry that verifies camera collision or composition is non-blocking.

### Mouse-to-plane targeting

`APlayerController::DeprojectScreenPositionToWorld` turns the cursor position into a world-space ray origin and direction. Intersect that ray analytically with the same fixed plane used by movement. Reject a near-parallel ray, non-forward intersection, or point beyond the configured interaction range.

After the plane point is known, resolve exactly one representative target using a short trace/snap rule around that point. Target truth must not depend on which decorative depth-layer mesh happened to be under the cursor. This avoids the common 2.5D failure where foreground or background scenery steals selection.

Return three states:

- `Valid`: candidate exists and is within range.
- `Invalid`: plane point resolves but the surface/cell is not interactable.
- `OutOfRange`: candidate or plane point exceeds the allowed range.

Show a world-space reticle in every resolvable case and add a face/cell highlight for the selected candidate. Differentiate states by both color and geometry/icon. Use a simple material/mesh indicator first; only add Custom Depth/Stencil outline if the face highlight needs it. Epic recommends post-process materials sparingly, and enabling a custom depth/stencil buffer adds a renderer setting and cost.

## Proof Map and Visual Scope

The map is a verification instrument, not a production level. It should contain:

- A flat start, a low ledge, a higher ledge, a ceiling corner, a slope, a small gap, and a landing area.
- Target surfaces at different screen positions, heights, and distances.
- Foreground and background blockers that test depth ambiguity without controlling gameplay truth.
- One compact style corner using project-created primitive materials, lights, emissive accents, and clearly licensed placeholder assets if any are introduced.
- A fixed player start and deterministic lighting so screenshots and manual checks remain comparable.

## Repository and Asset Policy

Install Git LFS before creating binary Unreal assets. Commit `.gitattributes`; GitHub explicitly recommends repository-local LFS rules. Track Unreal packages and likely source-art binaries, including at minimum `*.uasset`, `*.umap`, and common DCC/audio texture sources used by this project. Verify with `git lfs track` and `git lfs ls-files`.

Base `.gitignore` on GitHub's maintained Unreal template, then preserve project-owned source and configuration while excluding `Binaries/`, `DerivedDataCache/`, `Intermediate/`, `Saved/`, generated IDE files, and package output.

No third-party asset enters the repository without a provenance/license note. Phase 1 should prefer engine primitives and project-authored materials to keep the initial LFS footprint small.

## Packaging Path

Use Unreal Automation Tool (`RunUAT.bat BuildCookRun`) so the packaged build is reproducible outside the editor. Package Development/Win64 to an ignored D:-drive output directory. The documented command must:

1. Build the game target.
2. Cook the selected proof map.
3. Stage and package the output.
4. Produce a launchable `.exe` with no editor-only content dependency.

The packaged smoke check launches the executable, reaches `L_TechnicalProof`, and exits cleanly. A human pass then verifies movement feel, camera composition, cursor states, and representative route traversal.

## Validation Architecture

Use three verification layers:

| Layer | Purpose | Mechanism |
|---|---|---|
| Static/repository | Catch malformed project metadata, missing LFS rules, generated-file leakage, and missing expected files quickly | PowerShell/Bash checks plus `git check-ignore`, `git lfs track`, `git diff --check` |
| C++ automation | Verify plane math, target-state classification, tuning invariants, and jump timing helpers without relying on visual judgment | Unreal Automation Tests declared with `IMPLEMENT_SIMPLE_AUTOMATION_TEST` |
| Runtime/package | Prove map load, actor wiring, editor-independent launch, and Windows packaging | Editor command-line automation/functional test, UAT `BuildCookRun`, packaged boot smoke, manual feel/readability UAT |

Recommended test names:

- `Forgewild.Targeting.RayPlaneIntersection`
- `Forgewild.Targeting.StateClassification`
- `Forgewild.Movement.TuningInvariants`
- `Forgewild.Smoke.TechnicalProofMap`

The quick loop after code changes is a headless Editor automation filter for `Forgewild.Targeting` or `Forgewild.Movement`. The full phase loop runs all `Forgewild.*` automation, packages Win64, and performs a packaged boot smoke. Visual feel remains manual because acceleration, camera language, target readability, and obstruction quality cannot be established reliably by unit assertions alone.

## Threat Model

This offline single-player proof has a narrow security surface, but phase foundations must avoid avoidable supply-chain and path risks.

| ID | Threat | Mitigation in Phase 1 | Verification |
|---|---|---|---|
| T-01 | Untrusted binary assets or plugins enter the repository | No third-party plugins; record provenance/license for every non-engine asset | Asset provenance file contains every committed binary path |
| T-02 | Generated or local-machine files leak paths/secrets into Git | Strict ignore rules; inspect staged paths before commit | `git status --short --ignored` and tracked-file audit |
| T-03 | LFS pointer/object mismatch makes clean clones unusable | Commit repository-local LFS rules and verify pointer-backed assets | `git lfs ls-files`, clean-checkout/package gate |
| T-04 | Packaging scripts accept unsafe or ambiguous project/output paths | Checked-in scripts resolve repository root, quote paths, and restrict output to a named project directory | Script review plus successful path-with-spaces invocation |

No credentials, network listeners, user data, or save-file parsing are introduced in this phase.

## Risks and Plan Consequences

| Risk | Consequence |
|---|---|
| Engine/toolchain download cannot fit on C: | Installation and cache locations are an explicit gate; D: is mandatory for large artifacts |
| Blueprint-only feel logic becomes opaque and untestable | Core movement/targeting math lives in C++; Blueprint is presentation/configuration only |
| Camera lag creates aiming mismatch | Targeting always uses the current rendered view and fixed plane; lag values remain bounded and test route includes motion targeting |
| Decorative depth geometry steals the cursor | Cursor ray is intersected with the gameplay plane before candidate resolution |
| Target outline causes unnecessary renderer complexity | Start with mesh/material indicators; stencil is conditional, not required architecture |
| Editor success hides packaged failure | Package and launch in Phase 1; do not defer UAT to a later milestone |

## Primary Sources

- [Unreal Engine 5.8 release notes](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-8-release-notes)
- [Install Unreal Engine](https://dev.epicgames.com/documentation/unreal-engine/install-unreal-engine)
- [UE 5.8 hardware and software specifications](https://dev.epicgames.com/documentation/en-us/unreal-engine/hardware-and-software-specifications-for-unreal-engine)
- [Visual Studio setup for Unreal Engine 5.8](https://dev.epicgames.com/documentation/unreal-engine/setting-up-visual-studio-development-environment-for-cplusplus-projects-in-unreal-engine)
- [Microsoft: Install Visual Studio Tools for Unreal Engine](https://learn.microsoft.com/en-us/visualstudio/gamedev/unreal/get-started/vs-tools-unreal-install)
- [Enhanced Input](https://dev.epicgames.com/documentation/en-us/unreal-engine/enhanced-input-in-unreal-engine)
- [`UMovementComponent::SetPlaneConstraintNormal`](https://dev.epicgames.com/documentation/en-us/unreal-engine/API/Runtime/Engine/UMovementComponent/SetPlaneConstraintNormal)
- [`APlayerController::DeprojectScreenPositionToWorld`](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/APlayerController/DeprojectScreenPositionToWorld)
- [`USpringArmComponent`](https://dev.epicgames.com/documentation/en-us/unreal-engine/API/Runtime/Engine/USpringArmComponent)
- [Rendering project settings: Custom Depth-Stencil](https://dev.epicgames.com/documentation/unreal-engine/rendering-settings-in-the-unreal-engine-project-settings)
- [Write C++ tests](https://dev.epicgames.com/documentation/en-us/unreal-engine/write-cplusplus-tests-in-unreal-engine)
- [Functional testing](https://dev.epicgames.com/documentation/unreal-engine/functional-testing-in-unreal-engine)
- [Run Automation Tests](https://dev.epicgames.com/documentation/unreal-engine/run-automation-tests-in-unreal-engine)
- [Build, cook, package, deploy, and run](https://dev.epicgames.com/documentation/unreal-engine/build-operations-cooking-packaging-deploying-and-running-projects-in-unreal-engine)
- [Packaging Unreal Engine projects](https://dev.epicgames.com/documentation/unreal-engine/packaging-your-project)
- [Git LFS](https://git-lfs.com/)
- [GitHub: Install Git LFS](https://docs.github.com/en/repositories/working-with-files/managing-large-files/installing-git-large-file-storage?platform=windows)
- [GitHub: Configure Git LFS](https://docs.github.com/en/repositories/working-with-files/managing-large-files/configuring-git-large-file-storage)
- [GitHub UnrealEngine `.gitignore`](https://github.com/github/gitignore/blob/main/UnrealEngine.gitignore)

---

*Phase: 01-packaged-2-5d-technical-proof*  
*Research completed: 2026-08-29*
