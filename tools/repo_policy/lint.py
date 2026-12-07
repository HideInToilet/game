"""Executable lint rules enforcing Forgewild (game) repository, toolchain, and GSD handoff contracts."""

from __future__ import annotations

import ast
import json
import re
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from .policy import POLICY, GameRepoPolicy

MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
CODE_FENCE_RE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`]*`")
SECRET_PATTERNS = (
    ("private-key", re.compile(r"-----BEGIN (?:RSA |OPENSSH |EC |DSA )?PRIVATE KEY-----")),
    ("github-pat", re.compile(r"\b(?:ghp_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{20,})\b")),
    ("aws-key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
)


@dataclass(frozen=True)
class Violation:
    rule: str
    path: str
    message: str

    def format(self) -> str:
        return f"[{self.rule}] {self.path}: {self.message}"


def _git_tracked_files(repo_root: Path) -> list[str]:
    proc = subprocess.run(
        ["git", "ls-files"],
        cwd=str(repo_root),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if proc.returncode == 0 and proc.stdout.strip():
        return [line.strip().replace("\\", "/") for line in proc.stdout.splitlines() if line.strip()]
    results: list[str] = []
    for item in repo_root.rglob("*"):
        if item.is_file() and ".git" not in item.parts:
            results.append(item.relative_to(repo_root).as_posix())
    return sorted(results)


def _git_dirty_paths(repo_root: Path) -> set[str] | None:
    proc = subprocess.run(
        ["git", "status", "--porcelain"],
        cwd=str(repo_root),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if proc.returncode != 0:
        return None
    dirty: set[str] = set()
    for line in proc.stdout.splitlines():
        if len(line) >= 4:
            dirty.add(line[3:].strip().strip('"').replace("\\", "/"))
    return dirty


def check_stale_urls_and_secrets(
    repo_root: Path, tracked_files: Iterable[str], policy: GameRepoPolicy = POLICY
) -> list[Violation]:
    """LINT-01 & LINT-04: Ban deprecated GitHub owners, secrets, UE generated dirs, and un-LFS'd UE binaries."""
    violations: list[Violation] = []
    banned_owner_re = re.compile(
        r"github\.com[:/](?:" + "|".join(re.escape(o) for o in policy.banned_owners) + r")/",
        re.IGNORECASE,
    )
    forbidden_dirs = {d.lower() for d in policy.forbidden_ue_build_dirs}
    gitattributes = repo_root / ".gitattributes"
    gitattributes_text = gitattributes.read_text(encoding="utf-8-sig", errors="replace") if gitattributes.is_file() else ""

    for rel in tracked_files:
        parts = rel.split("/")
        if any(part.lower() in forbidden_dirs for part in parts[:-1]):
            violations.append(Violation("LINT-04", rel, "generated Unreal build directory must not be committed"))
            continue

        lower = rel.lower()
        if any(lower.endswith(sfx) for sfx in policy.forbidden_secret_suffixes):
            violations.append(Violation("LINT-04", rel, "sensitive credential/env suffix must not be tracked"))
            continue

        for sfx in policy.lfs_required_suffixes:
            if lower.endswith(sfx) and f"*{sfx}" not in gitattributes_text:
                violations.append(
                    Violation("LINT-04", rel, f"binary asset '{sfx}' committed without Git LFS rule in .gitattributes")
                )

        full = repo_root / rel
        if not full.is_file():
            continue
        if full.suffix.lower() in {".md", ".ps1", ".py", ".json", ".yml", ".yaml", ".txt"}:
            text = full.read_text(encoding="utf-8-sig", errors="replace")
            if banned_owner_re.search(text):
                violations.append(Violation("LINT-01", rel, "contains deprecated GitHub owner URL (use HideInToilet)"))
            if not rel.startswith("tests/"):
                for label, pat in SECRET_PATTERNS:
                    if pat.search(text):
                        violations.append(Violation("LINT-04", rel, f"potential secret detected ({label})"))
    return violations


def check_json_configs_and_handoff(
    repo_root: Path, tracked_files: Iterable[str], policy: GameRepoPolicy = POLICY
) -> list[Violation]:
    """LINT-02: Validate .vsconfig, .planning/config.json, and .planning/HANDOFF.json schema & freshness."""
    violations: list[Violation] = []
    tracked_set = set(tracked_files)

    vsconfig_path = repo_root / ".vsconfig"
    if not vsconfig_path.is_file():
        violations.append(Violation("LINT-02", ".vsconfig", "missing .vsconfig"))
    else:
        try:
            vs = json.loads(vsconfig_path.read_text(encoding="utf-8-sig"))
            components = set(vs.get("components", []))
            for req in policy.required_vs_components:
                if req not in components:
                    violations.append(Violation("LINT-02", ".vsconfig", f"missing required VS component '{req}'"))
        except Exception as exc:
            violations.append(Violation("LINT-02", ".vsconfig", f"invalid JSON: {exc}"))

    config_path = repo_root / ".planning/config.json"
    if config_path.is_file():
        try:
            json.loads(config_path.read_text(encoding="utf-8-sig"))
        except Exception as exc:
            violations.append(Violation("LINT-02", ".planning/config.json", f"invalid JSON: {exc}"))

    handoff_path = repo_root / ".planning/HANDOFF.json"
    if handoff_path.is_file():
        try:
            handoff = json.loads(handoff_path.read_text(encoding="utf-8-sig"))
            for key in policy.required_handoff_keys:
                if key not in handoff:
                    violations.append(Violation("LINT-02", ".planning/HANDOFF.json", f"missing required key '{key}'"))
            dirty = _git_dirty_paths(repo_root)
            uncommitted = handoff.get("uncommitted_files", [])
            if isinstance(uncommitted, list) and dirty is not None:
                for entry in uncommitted:
                    norm = str(entry).replace("\\", "/")
                    if norm in tracked_set and norm not in dirty:
                        violations.append(
                            Violation(
                                "LINT-02",
                                ".planning/HANDOFF.json",
                                f"stale uncommitted_files entry '{norm}' is already cleanly committed in Git",
                            )
                        )
        except Exception as exc:
            violations.append(Violation("LINT-02", ".planning/HANDOFF.json", f"invalid JSON: {exc}"))
    return violations


def check_toolchain_contract_sync(repo_root: Path, policy: GameRepoPolicy = POLICY) -> list[Violation]:
    """LINT-03: Ensure Docs/SETUP.md and PowerShell toolchain scripts agree on UE 5.8 and minimum versions."""
    violations: list[Violation] = []
    setup_path = repo_root / "Docs/SETUP.md"
    resolve_path = repo_root / "Scripts/Resolve-UnrealEngine.ps1"
    verify_path = repo_root / "Scripts/VerifyToolchain.ps1"
    repo_gate_path = repo_root / "Scripts/VerifyRepository.ps1"

    for p in (setup_path, resolve_path, verify_path, repo_gate_path):
        if not p.is_file():
            violations.append(Violation("LINT-03", p.relative_to(repo_root).as_posix(), "missing required file"))
    if violations:
        return violations

    setup_text = setup_path.read_text(encoding="utf-8-sig")
    resolve_text = resolve_path.read_text(encoding="utf-8-sig")
    verify_text = verify_path.read_text(encoding="utf-8-sig")

    for token in (
        f"Unreal Engine {policy.ue_major}.{policy.ue_minor}",
        policy.ue_env_var,
        policy.ue_default_root,
        policy.min_msvc,
        policy.min_git_lfs,
        f"github.com:{policy.repo_owner}/{policy.repo_name}.git",
    ):
        if token not in setup_text:
            violations.append(Violation("LINT-03", "Docs/SETUP.md", f"missing contract token '{token}'"))

    for token in (policy.ue_env_var, policy.ue_default_root, f"-ne {policy.ue_major}", f"-ne {policy.ue_minor}"):
        if token not in resolve_text:
            violations.append(Violation("LINT-03", "Scripts/Resolve-UnrealEngine.ps1", f"missing contract token '{token}'"))

    for token in (policy.min_msvc, policy.min_windows_sdk, policy.min_git_lfs):
        if token not in verify_text:
            violations.append(Violation("LINT-03", "Scripts/VerifyToolchain.ps1", f"missing contract token '{token}'"))
    return violations


def check_script_syntax(repo_root: Path, tracked_files: Iterable[str]) -> list[Violation]:
    """LINT-05: Parse-check all Python files and PowerShell scripts."""
    violations: list[Violation] = []
    ps_files: list[str] = []

    for rel in tracked_files:
        full = repo_root / rel
        if not full.is_file():
            continue
        if rel.endswith(".py"):
            try:
                ast.parse(full.read_text(encoding="utf-8-sig"), filename=rel)
            except SyntaxError as exc:
                violations.append(Violation("LINT-05", rel, f"Python syntax error at line {exc.lineno}: {exc.msg}"))
        elif rel.endswith(".ps1"):
            ps_files.append(rel)

    ps_exe = shutil.which("pwsh") or shutil.which("powershell")
    if ps_exe and ps_files:
        for rel in ps_files:
            full = repo_root / rel
            script = (
                "$tokens=$null; $errs=$null; "
                f"[void][System.Management.Automation.Language.Parser]::ParseFile('{str(full)}',[ref]$tokens,[ref]$errs); "
                "if ($errs.Count -gt 0) { $errs | ForEach-Object { Write-Output $_.Message }; exit 1 }"
            )
            proc = subprocess.run(
                [ps_exe, "-NoProfile", "-Command", script],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
            )
            if proc.returncode != 0:
                msg = (proc.stdout or proc.stderr).strip() or "PowerShell parse error"
                violations.append(Violation("LINT-05", rel, msg))
    return violations


def check_markdown_links(repo_root: Path, tracked_files: Iterable[str]) -> list[Violation]:
    """LINT-06: Verify relative markdown links in root docs and Docs/ resolve."""
    violations: list[Violation] = []
    for rel in tracked_files:
        if not rel.lower().endswith(".md"):
            continue
        if rel.startswith(".planning/"):
            continue
        full = repo_root / rel
        if not full.is_file():
            continue
        text = full.read_text(encoding="utf-8-sig", errors="replace")
        cleaned = CODE_FENCE_RE.sub("", text)
        cleaned = INLINE_CODE_RE.sub("", cleaned)
        for match in MD_LINK_RE.finditer(cleaned):
            raw_target = match.group(1).strip().strip("<>")
            if not raw_target or raw_target.startswith(("#", "http://", "https://", "mailto:", "file://")):
                continue
            target_no_anchor = raw_target.split("#", 1)[0].split("?", 1)[0]
            if not target_no_anchor:
                continue
            resolved = (full.parent / target_no_anchor).resolve()
            if not resolved.exists():
                violations.append(Violation("LINT-06", rel, f"broken relative link '{raw_target}'"))
    return violations


def check_agents_md(repo_root: Path, strict_docs: bool, policy: GameRepoPolicy = POLICY) -> list[Violation]:
    """LINT-07: Keep root AGENTS.md concise and free of empty GSD placeholder sections."""
    agents_path = repo_root / "AGENTS.md"
    if not agents_path.is_file():
        return [Violation("LINT-07", "AGENTS.md", "missing minimal root AGENTS.md")]
    violations: list[Violation] = []
    text = agents_path.read_text(encoding="utf-8-sig")
    for marker in policy.banned_agents_placeholders:
        if marker in text:
            violations.append(Violation("LINT-07", "AGENTS.md", f"contains empty placeholder '{marker}'"))
    size = agents_path.stat().st_size
    if strict_docs and size > policy.max_agents_md_bytes:
        violations.append(
            Violation(
                "LINT-07",
                "AGENTS.md",
                f"AGENTS.md is {size} bytes (cap {policy.max_agents_md_bytes} bytes); keep rules in lints/tests",
            )
        )
    return violations


def run_all_checks(
    repo_root: Path,
    *,
    strict_docs: bool = False,
    policy: GameRepoPolicy = POLICY,
) -> list[Violation]:
    tracked = _git_tracked_files(repo_root)
    violations: list[Violation] = []
    violations.extend(check_stale_urls_and_secrets(repo_root, tracked, policy))
    violations.extend(check_json_configs_and_handoff(repo_root, tracked, policy))
    violations.extend(check_toolchain_contract_sync(repo_root, policy))
    violations.extend(check_script_syntax(repo_root, tracked))
    violations.extend(check_markdown_links(repo_root, tracked))
    violations.extend(check_agents_md(repo_root, strict_docs, policy))
    return violations
