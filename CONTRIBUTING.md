# Contributing to Report Drafter

## Pull requests

1. Update `main` and create a short-lived branch for your change.
2. Make the change and run the relevant local checks. Link the Linear issue when available.
3. Push the branch and open a pull request into `main`. Use a draft while work is in progress.
4. Request review from another contributor. Address feedback and resolve review conversations.
5. Merge only after another contributor has approved the latest changes and all required checks pass. Ask for a fresh review after further changes.

This repository runs Landing Checks on pull requests. Check the landing-tests job in GitHub Actions.

## Releases

Deploy only from clean, committed `main` revisions using the documented release process. Follow `DEPLOYMENT.md` and the canonical release process in the App repository. A merged pull request does not authorize a production deployment.
