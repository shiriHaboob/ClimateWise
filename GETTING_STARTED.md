# Your first ClimateWise change

Use the guide that matches your role. Each person can start with the built-in example before receiving any real tables.

## 1. Connect once

**Creating the repository?** A or the repository owner starts with [the first push](CONTRIBUTING.md), including the hidden folders. Add all four contributors with write access and follow [the branch setup](docs/merge.md).

**Joining an existing repository?** Accept the invitation. In the course Databricks workspace, create a Git folder in your own user area using the repository URL and your personal Git identity. Pull the latest main branch, open the shared notebook and attach authorized compute. Ask A for access if it fails. Each person has a separate checkout.

| Open this guide | Work here | Try this first |
|---|---|---|
| [PERSON1.md](PERSON1.md) | [A_listings](notebooks/A_listings.ipynb) | Test the exact budget boundary |
| [PERSON2.md](PERSON2.md) | [B_activities](notebooks/B_activities.ipynb) | Make sure one venue cannot cover two wet days |
| [PERSON3.md](PERSON3.md) | [C_engine_check](notebooks/C_engine_check.ipynb) and [C_weather](notebooks/C_weather.ipynb) | Run without an app and check the lower tail manually |
| [PERSON4.md](PERSON4.md) | [D_demo](notebooks/D_demo.ipynb) | Reduce the budget and decline indoor alternatives |

## 2. Try the common example

Run [00_contract_check](notebooks/00_contract_check.ipynb) from a fresh session. A successful run prints a count and a line starting with CW-PASS. If imports fail, make sure the notebook is inside the Git folder containing the climatewise directory. For the interactive demo check [dependencies](notebooks/requirements.txt).

At USD 200 with indoor alternatives enabled, listing B should rank ahead of A. At USD 160 only A qualifies. At USD 99 there are no results. These are fictional checks.

## 3. Make a small change

1. Pick an ID from your personal guide. Create a branch from up-to-date main, for example `feat/b1-4-daily-plan`.
2. Write a test for one behavior. Make sure it catches the problem. Implement the change and run the affected notebook. Save data only in the workspace.
3. Commit clean source files and push. Update the branch from main if a teammate merged first. Resolve any conflicts on your branch.
4. In your course Git folder, pull that exact branch, restart Python and run the shared notebook plus the affected flow. Copy the CW-PASS line and append the first 7 or more characters of your current branch commit.
5. Open a PR to main. Fill in the template. When GitHub shows no conflicts, the branch is current and the required check is green, merge it yourself. Changes after testing need a new test run. [Full instructions](docs/merge.md).

## Optional local Git checks

If using PyCharm or a local clone for version control, open Git Bash in the repository on Windows, or a shell on macOS or Linux. Review the hook files, then run once per clone with Python 3.10+ on PATH.

```sh
sh scripts/setup-hooks.sh
```

The hooks inspect staged files and outgoing commits, including unwanted notebook outputs, common data exports and syntax errors. They block local commits and pushes to main. Enable them after the initial push. The installer stops if another hook setup is active. For Databricks Git folders use the notebook and PR flow above. Never depend on local hooks to enforce a server rule.

## If something fails

- **Access or workflow failure** — A checks permissions, compute and CI.
- **An interface changed** — use the [owner list](COLLABORATORS.md), retain compatible fields and add a test.
- **Your code broke a test** — fix it in the same branch. Do not disable the test or force-push.
- **The app fails after deployment** — D records how to reproduce it. A stops the release and restores the last working version if necessary.
