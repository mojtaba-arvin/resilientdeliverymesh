#!/usr/bin/env python3
"""Generate the destination-owned branch-policy attestation v1.

Run this after any change to a bound branch-policy file:
    python scripts/refresh_branch_policy_attestation.py --write

The path inventory intentionally mirrors the Bootstrap Template Update v1
contract. Review it against the current contract whenever Bootstrap changes.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ATTESTATION_PATH = "branch-policy.json"
VALIDATOR_PATH = "scripts/validate_branch_name.py"
BRANCH_PATTERN = (
    r"^(main|(feat|fix|test|docs|refactor|perf|ci|build|chore|audit|quality)/"
    r"issue-[1-9][0-9]*(?:-recovery-[1-9][0-9]*)?)$"
)
PREFERRED_BRANCH_TEMPLATE = "chore/issue-{issue_number}"

BRANCH_POLICY_PATHS = (
    "scripts/check_branch_name.py",
    "scripts/validate_branch_name.py",
    "scripts/branch_name_policy.py",
    "scripts/policy.py",
    "scripts/agent_branch_name_hook.py",
    "scripts/enforce_branch_name.py",
    "scripts/github-repository-bootstrap/pending_actions.py",
    "branch-policy.json",
    ".github/branch-policy.json",
    "docs/branch-naming-policy.md",
    "docs/architecture/branch-naming-agent-enforcement.md",
    "docs/migrations/1.0.0-branch-naming.md",
    ".agents/skills/branch-naming/SKILL.md",
    "docs/governance/branch-naming.md",
    "docs/governance/branch-naming-policy.md",
    "docs/governance/branch-and-commit-policy.md",
    ".github/workflows/branch-name-enforcement.yml",
    ".github/hooks/branch-name-enforcement.json",
    ".codex/hooks.json",
)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def generate_attestation(root: Path = ROOT) -> dict:
    if not re.compile(BRANCH_PATTERN):
        raise ValueError("invalid branch pattern")
    validator = root / VALIDATOR_PATH
    if not validator.is_file():
        raise FileNotFoundError(VALIDATOR_PATH)
    bound_files = {}
    for relative in BRANCH_POLICY_PATHS:
        if relative == ATTESTATION_PATH:
            continue
        path = root / relative
        if path.is_file():
            bound_files[relative] = sha256(path)
    if VALIDATOR_PATH not in bound_files:
        raise ValueError("selected validator is not bound")
    return {
        "schema_version": 1,
        "branch_pattern": BRANCH_PATTERN,
        "preferred_branch_template": PREFERRED_BRANCH_TEMPLATE,
        "validator": {
            "path": VALIDATOR_PATH,
            "sha256": bound_files[VALIDATOR_PATH],
        },
        "bound_files": dict(sorted(bound_files.items())),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="write branch-policy.json")
    args = parser.parse_args()
    payload = json.dumps(generate_attestation(), indent=2, sort_keys=True) + "\n"
    if args.write:
        (ROOT / ATTESTATION_PATH).write_text(payload, encoding="utf-8")
    print(payload, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
