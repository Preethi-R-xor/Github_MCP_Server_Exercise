---
name: workflow
description: Diagnose and fix requested bugs, run relevant validation, create a commit, and open a pull request for the changes.
---

# Bug-fix, commit, and pull-request workflow

Use this workflow when the user asks to fix a bug and wants the completed changes committed and submitted as a pull request.

## Rules

- Work only on the bug and scope the user requested. Do not treat intentionally buggy examples or exercises as bugs unless the user asks to fix them.
- Preserve unrelated edits. Never discard user changes, stage unrelated files, commit secrets, or use force-push.
- Do not commit or open a pull request if relevant validation fails. Report the failure and stop before publishing.
- The user has authorized the normal commit and pull-request steps by invoking this workflow; do not ask for routine confirmation.
- Be explicit about blockers. Never claim a commit or pull request was created unless the operation succeeded.

## Steps

1. Inspect the repository root, current branch, working-tree status, remotes, and recent history. Read the relevant source and tests before editing.
2. Confirm this is a Git repository and that Git is available. If not, explain the blocker; do not initialize a repository or invent a remote.
3. Check for pre-existing changes. Keep them intact and stage only files changed for this bug. If the requested changes cannot be isolated safely, stop and explain why.
4. Reproduce the bug when practical, then make the smallest complete fix. Add or update focused tests for the behavior being fixed.
5. Run the relevant tests, lint, and/or type checks. Review the final diff for correctness, accidental changes, and secrets. If validation fails, report the failure and do not commit or publish.
6. Confirm a usable remote and GitHub authentication are available. Create a descriptive fix branch from the repository's default branch without overwriting existing branches or user work. If the branch or remote setup is unclear, stop and report the blocker.
7. Stage only the fix and its focused tests, then create a concise commit message describing the bug fix.
8. Push the new branch and create a pull request targeting the repository's default branch. Include a short summary, the bug addressed, and the validation performed. Use the repository's available GitHub integration or authenticated GitHub CLI; never expose tokens or credentials.
9. Verify the commit and pull-request result. Report the files changed, checks run, commit, and pull-request URL. If any publishing step fails, report what succeeded and the exact remaining blocker.