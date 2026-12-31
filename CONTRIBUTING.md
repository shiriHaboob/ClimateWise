# Working together

The owner creates an empty GitHub repository. From inside the extracted folder
with this README, use the following once. Substitute the actual remote URL.

```sh
git init -b main
git add .
git add --chmod=+x .githooks/pre-commit .githooks/pre-push scripts/setup-hooks.sh
git diff --cached --stat
git status
git commit -m "Set up ClimateWise interfaces and synthetic checks"
git remote add origin https://github.com/OWNER/ClimateWise.git
git push -u origin main
```

Review the staged list **before** committing. If the remote already contains
files, clone it first and copy the starter contents into the clone, including
the dot files, into a new branch and review the diff. Preserve existing work and merge updates through a PR. Never overwrite remote history. Invite the other members with
write access. Each person uses their own account and Databricks Git folder.

### Before development

Open [your personal guide](GETTING_STARTED.md). After the initial push, local Git users may install the source guards from Git Bash with `sh scripts/setup-hooks.sh`. Databricks Git folders use the shared notebook and PR workflow. A owns CI/CD and deployment. D checks each released app.

A coordinates the one-time [main branch settings](docs/merge.md) with the
repository admin. Use the work plan for assignment. Task files are checklists.
There is no bulk Issue creation. Open an Issue only to resolve a blocker or
coordinate an incompatible change. Use GitHub's Issue template if needed.
There is no automatic spreadsheet sync.

### Day to day

1. Update main and open a short branch for one change. With the Git folder UI
   use pull, create branch, review changes, commit and push. Equivalent Git steps
   after a clean checkout are shown below.
2. Author and check your own code. Keep the four notebooks separate. Clear
   every notebook output and inspect metadata before staging. Ignore rules are
   only a guardrail. Store data, exports and participant details outside Git.
3. Run the [pre-merge checks](docs/merge.md) on the updated branch, update
   the PR body and merge it yourself after all required checks pass. When
   another contributor merges first, update your branch again and retest.

```sh
git switch main
git pull --ff-only
git switch -c feat/b1-4-daily-plan
# After editing and testing in the course workspace
git add climatewise/activities/planner.py tests/test_activities.py
git diff --cached
git commit -m "B1.4 Preserve missing requests in the fair-weather plan"
git push -u origin feat/b1-4-daily-plan
```

A maintains shared configuration and contracts. For an interface change, open a
short separate pull request with an example, compatibility test and a heads-up to
the consumer if a change affects them. Keep old fields working until callers migrate. Do not work in a
single shared live notebook. Protect main where available and keep meaningful
commit history for all four members.
