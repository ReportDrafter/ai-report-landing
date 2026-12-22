# Linear and GitHub workflow

Create or select a Linear issue before starting work. Use its identifier in
the source branch and at the start of the pull request title.

| Item | Example |
| --- | --- |
| Linear issue | `REP-3` |
| Codex branch | `codex/rep-3-enforce-issue-ids` |
| Human branch | `rep-3-enforce-issue-ids` |
| PR title | `REP-3: Require Linear issue IDs` |
| PR description | `Part of REP-3` |

Use the same issue ID for related App, Backend and Landing PRs. Use `Part of`
for work that is still in progress. Use `Fixes` when the issue should close on
merge, or close the issue after deployment verification when appropriate.
Linear links PRs using these identifiers. The check validates the format and
matching IDs, not whether the issue exists. Verify the issue in Linear.

The **Linear Issue Traceability** workflow runs on PRs targeting `main`,
including title edits. It checks the source branch and title. Changes to the
workflow and its validator require independent review under the normal PR policy.

## Require the check on main

After the workflow has run successfully, add
`linear-issue-traceability` to the required status checks in the GitHub ruleset
or branch protection for `main`. Preserve existing required checks and review
rules. Confirm a deliberately mismatched draft PR fails and a corrected title
passes. Existing PRs may need their titles updated or their branches renamed.

GitHub availability depends on the repository visibility and plan. If private
repository protection is unavailable on the current plan, the workflow reports
failures but GitHub cannot enforce the merge gate. Use a plan supporting private
repository protection to make the check mandatory at merge time.

## ReportDrafter setup

Landing's existing `main` ruleset requires `linear-issue-traceability` alongside
`landing-tests`. The workflow becomes available to all branches once this change
is merged. GitHub currently rejects protection settings for the private App and
Backend repositories on their plan. Once the plan supports private repository
protection, add the same required check to each repository's `main` rules.
