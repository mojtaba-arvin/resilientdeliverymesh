from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from check_branch_name import valid_name
from validate_branch_name import PATTERN, is_valid_branch_name


class StaticBranchValidatorAdapterTests(unittest.TestCase):
    def test_literal_pattern_matches_existing_validator(self):
        cases = (
            "main",
            "fix/issue-5",
            "chore/issue-2",
            "audit/issue-123-recovery-1",
            "",
            "feature/issue-5",
            "fix/issue-0",
            "fix/issue-05",
            "fix/issue-5-slug",
            "fix/issue-5-recovery-0",
            "main/issue-5",
        )
        for name in cases:
            with self.subTest(name=name):
                self.assertEqual(PATTERN.fullmatch(name) is not None, valid_name(name))
                self.assertEqual(is_valid_branch_name(name), valid_name(name))

    def test_adapter_returns_a_boolean(self):
        for name in ("main", "fix/issue-5", "not/a/valid-branch"):
            with self.subTest(name=name):
                self.assertIs(type(is_valid_branch_name(name)), bool)


if __name__ == "__main__":
    unittest.main()
