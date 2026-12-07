"""Unit tests for Forgewild (game) repo policy, handoff freshness, and Antigravity Stop hook."""

from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from tools.repo_policy.lint import (  # noqa: E402
    check_agents_md,
    check_stale_urls_and_secrets,
    run_all_checks,
)


def _load_stop_hook():
    path = REPO_ROOT / ".agents/hooks/verify_on_stop.py"
    spec = importlib.util.spec_from_file_location("game_verify_on_stop", path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules["game_verify_on_stop"] = mod
    spec.loader.exec_module(mod)
    return mod


STOP_HOOK = _load_stop_hook()


class GameRepoPolicyTests(unittest.TestCase):
    def test_repo_passes_strict_policy_checks(self) -> None:
        violations = run_all_checks(REPO_ROOT, strict_docs=True)
        self.assertEqual(violations, [], "\n".join(v.format() for v in violations))

    def test_rejects_deprecated_github_owner_and_ue_build_dir(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "Docs").mkdir()
            stale_owner = "liylei666" + "-hub"
            (root / "Docs/SETUP.md").write_text(f"git@github.com:{stale_owner}/game.git\n", encoding="utf-8")
            (root / "Binaries").mkdir()
            (root / "Binaries/fake.dll").write_bytes(b"bin")
            violations = check_stale_urls_and_secrets(root, ["Docs/SETUP.md", "Binaries/fake.dll"])
            rules = {v.rule for v in violations}
            self.assertEqual(rules, {"LINT-01", "LINT-04"})

    def test_rejects_un_lfs_uasset(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "Content").mkdir()
            (root / "Content/Hero.uasset").write_bytes(b"asset")
            violations = check_stale_urls_and_secrets(root, ["Content/Hero.uasset"])
            self.assertEqual(len(violations), 1)
            self.assertEqual(violations[0].rule, "LINT-04")

    def test_rejects_bloated_or_placeholder_agents_md(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "AGENTS.md").write_text("Conventions not yet established\n" + ("x" * 1600), encoding="utf-8")
            violations = check_agents_md(root, strict_docs=True)
            self.assertEqual(len(violations), 2)
            self.assertTrue(all(v.rule == "LINT-07" for v in violations))


class GameStopHookTests(unittest.TestCase):
    def test_non_no_tool_call_stops_immediately(self) -> None:
        res = STOP_HOOK.evaluate_stop_hook({"terminationReason": "USER_CANCELLED"}, repo_root=REPO_ROOT)
        self.assertEqual(res, {"decision": "stop"})

    def test_continuation_cap_prevents_infinite_loop(self) -> None:
        res = STOP_HOOK.evaluate_stop_hook(
            {"terminationReason": "NO_TOOL_CALL", "continuationActive": True, "executionNum": 2},
            repo_root=REPO_ROOT,
        )
        self.assertEqual(res, {"decision": "stop"})

    def test_hooks_json_valid(self) -> None:
        cfg = json.loads((REPO_ROOT / ".agents/hooks.json").read_text(encoding="utf-8"))
        self.assertIn("game-stop-verify", cfg)
        self.assertIn("Stop", cfg["game-stop-verify"])


if __name__ == "__main__":
    unittest.main()
