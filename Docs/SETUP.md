# Forgewild Windows Development Setup

## Prerequisites

- Windows 11 is recommended; Windows 10 22H2 64-bit remains the minimum Unreal runtime baseline.
- Unreal Engine 5.8 binary build installed through the Epic Games Launcher.
- Visual Studio 2026 18.0+ preferred, or Visual Studio 2022 17.14+.
- Game development with C++, MSVC 14.38+ (`14.50` recommended), and Windows SDK 10.0.22621+ (`10.0.26100` recommended).
- Visual Studio Tools for Unreal Engine, Blueprint debugger tools, and Unreal Engine Test Adapter.
- Git and Git LFS 3.7.1+.

Epic Games authentication and acceptance of the Unreal Engine license are completed in the official launcher when first installing the engine. Do not store Epic or GitHub credentials in this repository.

## D: Drive Layout

Large artifacts stay on D: because the development workstation has limited C: space.

```text
D:\Epic Games\UE_5.8       Unreal Engine binary installation
D:\CodexProjects\游戏      Git working tree
D:\ForgewildBuilds         Packaged-build output (created in Plan 01-03)
```

If the engine is installed elsewhere, define `FORGEWILD_UE_ROOT` as the directory containing `Engine\Build\Build.version`. The resolver accepts only Unreal Engine 5.8.

## Clean Checkout

```powershell
git clone git@github.com:liylei666-hub/game.git D:\CodexProjects\游戏
Set-Location D:\CodexProjects\游戏
git lfs install
git lfs pull
powershell -NoProfile -ExecutionPolicy Bypass -File Scripts\VerifyToolchain.ps1
```

Install or update Visual Studio from the checked-in `.vsconfig`. Install Unreal Engine through Epic Games Launcher, choose D: as the location, and retain Windows target support.

## Build

After the Phase 1 project scaffold exists:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File Scripts\BuildEditor.ps1
```

## Test

Run a focused Unreal Automation Test filter:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File Scripts\RunAutomationTests.ps1 -Filter Forgewild.Foundation
```

Run the repository policy gate:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File Scripts\VerifyRepository.ps1
```

## Package

The reproducible `BuildCookRun` entry point is added in Plan 01-03. Its default output will be `D:\ForgewildBuilds\Phase1`, outside the repository and outside C:.

## Troubleshooting

- If engine resolution fails, set `FORGEWILD_UE_ROOT` to the UE 5.8 root and open a new PowerShell session.
- If Git LFS is not found after installation, open a new terminal and run `git lfs install`.
- If Visual Studio components are missing, open Visual Studio Installer, import `.vsconfig`, and apply the requested components.
- Run `Scripts\VerifyToolchain.ps1` after every toolchain change; it exits nonzero until every required dependency passes.
