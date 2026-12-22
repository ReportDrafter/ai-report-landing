"""Validate the issue identifier in a pull request title and source branch."""

import os
import re
import sys
from typing import Optional


TITLE = re.compile(r"^([A-Z][A-Z0-9]{1,9}-[1-9][0-9]*):\s+\S")
BRANCH = re.compile(r"(?:^|/)([a-z][a-z0-9]{1,9}-[1-9][0-9]*)(?=-|/|$)", re.IGNORECASE)


def validation_error(title: str, branch: str) -> Optional[str]:
    title_match = TITLE.match(title)
    if not title_match:
        return "Start the PR title with an issue ID and a colon, for example REP-3: Description."
    branch_match = BRANCH.search(branch)
    if not branch_match:
        return "Include the issue ID in the source branch, for example codex/rep-3-description."
    if title_match.group(1) != branch_match.group(1).upper():
        return "The PR title and source branch must reference the same issue ID."
    return None


if __name__ == "__main__":
    error = validation_error(os.environ.get("PR_TITLE", ""), os.environ.get("PR_HEAD", ""))
    if error:
        print(error, file=sys.stderr)
        sys.exit(1)
    print("The PR title and source branch reference the same issue ID.")
