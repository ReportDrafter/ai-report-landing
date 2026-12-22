"""Tests for the Linear issue ID convention enforced on pull requests."""

import unittest

from check_linear_issue import validation_error


class LinearIssuePolicyTests(unittest.TestCase):
    def test_accepts_matching_ids(self):
        for title, branch in [
            ("REP-3: Enforce issue IDs", "codex/rep-3-enforce-issue-ids"),
            ("ENG2-42: Update sign-in", "ENG2-42"),
        ]:
            with self.subTest(title=title, branch=branch):
                self.assertIsNone(validation_error(title, branch))

    def test_rejects_missing_or_malformed_title(self):
        for title in ["Update sign-in", "rep-3: Update", "REP-0: Update", "REP-3:"]:
            with self.subTest(title=title):
                self.assertIsNotNone(validation_error(title, "codex/rep-3-update"))

    def test_rejects_missing_or_mismatched_branch_id(self):
        for branch in ["codex/update", "codex/rep-0-update", "codex/rep-30-update"]:
            with self.subTest(branch=branch):
                self.assertIsNotNone(validation_error("REP-3: Update", branch))

    def test_treats_shell_metacharacters_as_data(self):
        self.assertIsNotNone(validation_error("$(echo REP-3): Update", "codex/rep-3-update"))


if __name__ == "__main__":
    unittest.main()
