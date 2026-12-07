"""Typed single-source policy invariants for Forgewild (game)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class GameRepoPolicy:
    repo_owner: str = "HideInToilet"
    repo_name: str = "game"
    banned_owners: tuple[str, ...] = ("liylei666-hub", "lylei5")
    ue_major: int = 5
    ue_minor: int = 8
    ue_env_var: str = "FORGEWILD_UE_ROOT"
    ue_default_root: str = r"D:\Epic Games\UE_5.8"
    min_msvc: str = "14.38"
    min_windows_sdk: str = "10.0.22621.0"
    min_git_lfs: str = "3.7.1"
    required_vs_components: tuple[str, ...] = (
        "Microsoft.VisualStudio.Workload.NativeGame",
        "Microsoft.VisualStudio.Component.VC.Tools.x86.x64",
        "Component.Unreal.Ide",
    )
    required_handoff_keys: tuple[str, ...] = (
        "version",
        "phase",
        "status",
        "next_action",
        "uncommitted_files",
    )
    max_agents_md_bytes: int = 1500
    banned_agents_placeholders: tuple[str, ...] = (
        "Conventions not yet established",
        "Architecture not yet mapped",
        "No project skills found",
        "Profile not yet configured",
    )
    forbidden_ue_build_dirs: tuple[str, ...] = (
        "Binaries",
        "Intermediate",
        "Saved",
        "DerivedDataCache",
    )
    lfs_required_suffixes: tuple[str, ...] = (
        ".uasset",
        ".umap",
        ".uexp",
        ".ubulk",
        ".fbx",
        ".wav",
    )
    forbidden_secret_suffixes: tuple[str, ...] = (
        ".env",
        ".pem",
        ".key",
        ".ppk",
        ".p12",
        ".secret",
    )


POLICY = GameRepoPolicy()
