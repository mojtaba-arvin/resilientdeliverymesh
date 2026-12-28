from __future__ import annotations

import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from refresh_branch_policy_attestation import generate_attestation


class DestinationBranchPolicyAttestationTests(unittest.TestCase):
    def test_attestation_matches_exact_current_branch_policy_files(self):
        expected = generate_attestation(ROOT)
        path = ROOT / "branch-policy.json"
        if not path.is_file():
            self.fail(
                "branch-policy.json is missing. Generated attestation for this exact tree:\n"
                + json.dumps(expected, indent=2, sort_keys=True)
            )
        actual = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(actual, expected)

    def test_preferred_branch_template_matches_declared_pattern(self):
        attestation = generate_attestation(ROOT)
        pattern = re.compile(attestation["branch_pattern"])
        template = attestation["preferred_branch_template"]
        for issue_number in (1, 123456):
            with self.subTest(issue_number=issue_number):
                candidate = template.replace("{issue_number}", str(issue_number))
                self.assertIsNotNone(pattern.fullmatch(candidate))

    def test_attestation_binds_the_selected_validator(self):
        attestation = generate_attestation(ROOT)
        validator = attestation["validator"]
        self.assertIn(validator["path"], attestation["bound_files"])
        self.assertEqual(
            validator["sha256"],
            attestation["bound_files"][validator["path"]],
        )


if __name__ == "__main__":
    unittest.main()
