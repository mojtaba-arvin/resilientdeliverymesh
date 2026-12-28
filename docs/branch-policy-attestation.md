# Destination Branch-Policy Attestation Maintenance

The root `branch-policy.json` is a destination-owned, hash-bound contract used by the shared Bootstrap Template Update planner. It makes this repository's effective branch policy explicit without requiring the planner to execute repository Python, shell, workflow, or hook code.

## Ownership and integrity

- Keep `branch-policy.json` outside Bootstrap-managed paths. It is repository-owned.
- The attestation declares one full-string branch pattern, one deterministic preferred branch template, one selected validator path and digest, and SHA-256 bindings for every other present branch-policy support/enforcement/hook/Skill/governance file.
- The planner reads all files from one immutable default-branch tree and fails closed if any bound file changes, a path is missing or added, the validator digest differs, or the schema is invalid.
- Generic Template Updates must never overwrite this attestation.

## Refresh procedure

After any change to a bound branch-policy file:

1. Run `python scripts/refresh_branch_policy_attestation.py --write`.
2. Review the complete `branch-policy.json` diff and confirm the selected validator, pattern, and preferred template still represent the intended policy.
3. Run the repository's complete policy/test suite, including `tests/test_branch_policy_attestation.py`.
4. Submit the attestation refresh as a separate PR. Do not combine a policy change and a stale attestation.
5. Merge only after exact-head checks pass.

The refresh utility contains a path inventory aligned with the Bootstrap Template Update v1 contract. Review that inventory against the current contract whenever the shared Bootstrap version changes. New or removed policy paths must be reflected in the utility and attestation.

## Current policy

- Preferred branch template: `chore/issue-{issue_number}`
- The declared pattern is the same full-string shape used by the canonical validator.
- Issue-title/branch-type linkage continues to be enforced by the existing canonical branch-name workflow; this attestation does not replace or relax that check.

The attestation is not a product feature or an authorization to change branch-protection settings. It exists only to make the repository's current branch policy verifiable by the shared update planner.
