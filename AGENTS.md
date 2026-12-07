# Forgewild (`game`) — Agent Entry Point

Single sources of truth:
- Active GSD phase state & handoff: `.planning/STATE.md`, `.planning/HANDOFF.json`, `.planning/ROADMAP.md`
- Windows UE 5.8 toolchain contract: `Docs/SETUP.md`, `.vsconfig`, `Scripts/Resolve-UnrealEngine.ps1`, `Scripts/VerifyToolchain.ps1`
- Repository policy gate: `Scripts/VerifyRepository.ps1` (`tools/repo_policy/`)

Verify before finishing:
```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File Scripts\VerifyRepository.ps1
python -m unittest discover -s tests -v
```
After installing or updating UE 5.8 on Windows, also run `Scripts\VerifyToolchain.ps1`.

Non-negotiable operational guards:
- Keep UE 5.8, repo files, and packaged builds on `D:` (not `C:`).
- Never commit Epic/GitHub credentials, UE generated folders (`Binaries/`, `Intermediate/`, `Saved/`, `DerivedDataCache/`), or binary UE assets outside Git LFS.
- Do not mark Phase 01 Plan 01 Task 1 complete until `Scripts/VerifyToolchain.ps1` passes every check.
