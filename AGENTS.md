
# Git integration policy

- Require a Linear issue ID in the source branch and at the start of the PR title. Use the same ID in both, following [the workflow](docs/LINEAR_GITHUB_WORKFLOW.md).

- Use the canonical checkout at `/Users/murat/Projects/ai-report-landing`. Keep one active checkout per repository and do not create worktrees without explicit user approval.
- Start changes from an up-to-date `main` on a short-lived branch. Use `codex/` for Codex branches and a descriptive branch name for human contributors.
- Validate changes before committing. Push the branch and open a pull request targeting `main`. Codex opens draft pull requests by default.
- Request review from another contributor. Resolve review conversations and require at least one approval from someone other than the author and passing CI before merging. Changes after approval need another review.
- Do not push directly to `main` or bypass review. Return the canonical checkout to `main` after merging. Production deployment remains restricted to clean, committed `main` revisions under the deployment policy above.
