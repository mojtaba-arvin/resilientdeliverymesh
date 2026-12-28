#!/usr/bin/env python3
"""Expose a static branch-pattern contract to Bootstrap update tooling.

The existing validator remains the runtime source of truth. This adapter makes
its canonical syntax available as a literal pattern without duplicating the
issue-title linkage checks performed by check_branch_name.py --check-issue.
"""
from __future__ import annotations

import re

from check_branch_name import valid_name

# Keep this literal expression aligned with check_branch_name.py::PATTERN.
# Template Update parses this declaration without executing destination code.
PATTERN = re.compile(
    r"^(main|(feat|fix|test|docs|refactor|perf|ci|build|chore|audit|quality)/issue-[1-9][0-9]*(?:-recovery-[1-9][0-9]*)?)$"
)


def is_valid_branch_name(name: str) -> bool:
    """Return the existing canonical validator's result."""
    return valid_name(name)
