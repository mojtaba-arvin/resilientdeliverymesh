from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "scripts/github-repository-bootstrap/manifest_state.py"
MANIFEST = ROOT / "bootstrap-manifest.json"


class RepositoryAdministrationContractTests(unittest.TestCase):
    def validate(self, document: dict) -> subprocess.CompletedProcess[str]:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "manifest.json"
            path.write_text(json.dumps(document), encoding="utf-8")
            return subprocess.run(
                [sys.executable, str(CLI), "validate", "--manifest", str(path)],
                cwd=ROOT, capture_output=True, text=True, check=False,
            )

    def test_current_manifest_declares_separate_admin_desired_and_observed_state(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        admin = manifest["repository_administration"]
        self.assertEqual(admin["contract_version"], 1)
        self.assertIs(admin["desired"]["allow_auto_merge"], True)
        self.assertIs(admin["desired"]["delete_branch_on_merge"], False)
        self.assertEqual(admin["desired"]["merge_methods"], "PRESERVE_EXISTING")
        self.assertEqual(admin["desired"]["rulesets"], "PRESERVE_EXISTING")
        observed = admin["observed"]
        self.assertIn(observed["status"], {"NOT_OBSERVED", "OBSERVED"})
        self.assertEqual(admin["reconciliation"]["status"], "NOT_REQUESTED")
        if observed["status"] == "OBSERVED":
            self.assertEqual(observed["settings"], {
                "allow_auto_merge": True,
                "delete_branch_on_merge": False,
                "allow_merge_commit": True,
                "allow_rebase_merge": True,
                "allow_squash_merge": True,
            })
            self.assertEqual(observed["rulesets"], "PRESERVED")
            evidence = observed["evidence"]
            self.assertEqual(evidence["source_merged_pr_number"], 17)
            self.assertEqual(evidence["source_merge_sha"], "3cafe76553b25e3a9c3716d6130038654c2294d5")
            self.assertEqual(evidence["audit_request_id"], "resilientdeliverymesh-admin-audit-20261229-03")
            self.assertEqual(evidence["target_repository_id"], 1511054022)
            self.assertEqual(evidence["branch_protection_state"], "NOT_CONFIGURED")
            self.assertEqual(admin["reconciliation"]["gateway_operation"], "NOT_APPLICABLE")
            self.assertEqual(admin["reconciliation"]["readback"], "MATCH")
            terminal = admin["reconciliation"]["terminal_evidence"]
            self.assertEqual(terminal["terminal_status"], "NOT_REQUESTED")
            self.assertIs(terminal["readback_value"], True)
            self.assertEqual(terminal["readback_at"], observed["observed_at"])

    def test_manifest_validation_accepts_admin_contract(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        result = self.validate(manifest)
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_admin_contract_rejects_disabled_auto_merge_desired_state(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        manifest["repository_administration"]["desired"]["allow_auto_merge"] = False
        result = self.validate(manifest)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("repository_administration", result.stderr)

    def test_legacy_manifest_without_admin_contract_remains_valid(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        manifest.pop("repository_administration")
        result = self.validate(manifest)
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
