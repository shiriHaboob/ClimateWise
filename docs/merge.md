# Merge your own change safely

All four members can merge their own passing pull requests. A maintains CI/CD and
deploys the app. D verifies the deployed app. Neither is a standing approver. Each author fixes their
failures. An Issue is optional for an unresolved problem or a cross-module decision.

## A and the repository administrator | one-time setup

1. Give all four members write access. Each member connects a personal Git folder
   to the repository in the course Databricks workspace, attaches authorized
   compute, checks access to the required shared tables and opens the test notebook.
   Never share a token. Record compute type, runtime and dependencies privately.
2. Push the starter to `main` and confirm Actions runs **ClimateWise pre-merge**.
   Only repository checks and packaging use the GitHub runner. No project data,
   workspace keys or project test runs belong on that runner.
3. Where supported, open Settings → Branches → Add classic branch protection rule.
   Target `main`. Require a pull request, leave approval requirements **off**, and
   require the unique status check **ClimateWise pre-merge** from GitHub Actions.
   Require branches to be up to date and all conversations resolved. Apply the rule
   to administrators too. Leave force pushes, deletion and bypasses disabled.
   Avoid overlapping rules requiring a review if the team wants self-merging.
   Until the server rule is active, a failed run alone does not enforce anything.
4. Test the rule on a harmless code PR. With no test line the check must fail.
   Confirm merging is blocked. Supply the fresh line and confirm the author can
   merge. Close the trial without merging if no change is wanted.
   If protection is unavailable, keep the same process manually. Treat it as a
   team agreement, not technical enforcement.

## Every contributor | one change

1. Work on your own short branch. Commit and push source only. Update your branch
   from current `main`. Check the final diff, especially shared fields and tests.
2. On conflict, stay on your branch. Compare both versions with the owners if
   necessary. Preserve both intended changes, stage just the resolved files and
   commit. If uncertain, stop and ask on the PR. Never resolve by force-pushing.
   For an unresolved conflict GitHub may not start the PR workflow at all.
3. In your course Git folder, make sure the current branch and commit are selected,
   restart Python and **Run all** in `notebooks/00_contract_check.ipynb`. Review
   all results. Independently run any changed notebook or affected screen and
   test the relevant real-data path. Do not commit test outputs.
4. Open or edit your pull request to `main`. Copy the final line printed by the
   suite into the PR description and append a space and the first 7 or more
   characters of the latest commit ID on your branch (not the merge commit).
   The format is `CW-PASS <20-character fingerprint> <short commit ID>`.
   Use a single plain line. Markdown-only edits need no line. Save the description.
5. Wait for the current green **ClimateWise pre-merge** and for GitHub to report
   no conflicts. Any member with write access can merge. No separate Issue,
   approval or check-in with A or D is required. If main advanced, update and
   rerun the tests. Replace the previous line after a new commit.

If using Git rather than the Git folder UI, these commands are for a **clean
feature branch**. Finish a conflicted merge before pushing.

```sh
git status
git fetch origin
git merge origin/main
git diff --check
git diff origin/main...HEAD --stat
git push
git rev-parse --short=12 HEAD
```

## Scope of the check

The action inspects the combined Git tree for required files, conflict markers,
Python syntax, notebook outputs, attachments and common accidental data files.
It checks that the branch includes the PR base. It compares a source fingerprint
and the declared commit prefix with the author’s test line. This is a consistency
check on self-reported results, not independent proof of execution. The fingerprint
covers selected source files in climatewise, tests, checks, app and dependency
files. The commit ID also changes for notebooks. Never skip a test by reusing an
old report. The notebook runs 23 starter checks against invented examples. Add
regressions for new production features. The CI gate cannot establish scientific
validity, real data coverage, performance, app behavior or absence of all secrets.
Review what you stage before pushing.

## A and D | delivery and recovery

A green push to main prepares a source ZIP and REVISION.txt in the workflow
artifacts. This is a delivery handoff, not a deployed Databricks App. No workspace
credential is needed by GitHub. A records the last good app source and matching
data and configuration versions, selects the checked revision in the course
workspace, verifies the source revision and deploys through the course app option
when a runnable app exists. Test in a non-production copy where available.

D follows [the acceptance checklist](DEPLOY.md). Run the full interactive notebook from restart. Open the app with a staff-like
account. Compare matching queries on the shared data subset, lower the budget,
reject a backup, test no results and recheck explanations. Record duration,
revision, result, limitations and rollback target privately. On failure, alert A. A pauses
delivery and restores the prior working app source and compatible data snapshot.
Recheck both clients. For a first deployment keep it unpublished if broken.
Repair main through a normal fix or revert PR. Do not rewrite Git history.

## Official GitHub references

- [Branch settings](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/managing-a-branch-protection-rule)
- [Protection and plan availability](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches)
- [Pull request workflow behavior](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#pull_request)
