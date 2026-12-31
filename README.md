# ClimateWise

**Which stay gives a traveler the best chance of keeping their plans when bad weather lasts several days?**

ClimateWise compares stays within a lodging budget. It builds a daily plan, checks whether nearby alternatives fit the traveler and ranks stays across historical weather sequences.

> **Starter version.** The working example uses fictional stays and two days of rain scenarios. The real ingestion jobs, experiment, full interface and deployment are team milestones. The example scores are test expectations.

[Start here](GETTING_STARTED.md) · [Team responsibilities](COLLABORATORS.md) · [All 56 tasks](docs/roadmap.md) · [How to merge](docs/merge.md) · [Shared report](REPORT.md) · [Release checklist](docs/release.md)

## Open your personal guide

| Role | First contribution | You own |
|---|---|---|
| [Person 1 · A](PERSON1.md) | Verify access and share listing keys | Airbnb, budget, paired evaluation, compute, CI/CD, deployment and submission |
| [Person 2 · B](PERSON2.md) | Choose two activities and handle two rainy days | Places, daily planning, substitution, slides, narrated demo video and any required poster |
| [Person 3 · C](PERSON3.md) | Reject a gap in a weather record | Recommendation engine, station matching, simulation, risk, performance and reproduction |
| [Person 4 · D](PERSON4.md) | Compare a query before and after feedback | App, notebook, charts, user study, clarity and post-deploy checks |

Each person owns 14 tasks and tests their own work. Everyone can merge a passing pull request. Only open an Issue if a blocker or shared decision needs tracking.

## Run the example on course compute

1. Follow [setup](GETTING_STARTED.md) to open this repository in your own Databricks Git folder. Attach approved Python 3.10+ compute. The shared example checks only need the standard library.
2. Run [the shared notebook](notebooks/00_contract_check.ipynb) from a clean Python session. It discovers 23 starter tests. Inspect failures before continuing.
3. Run [the independent ranking check](notebooks/C_engine_check.ipynb) without either client. C owns the ranking. A can evaluate it directly. See [handoffs](docs/HANDOFF.md).
4. With [ipywidgets](notebooks/requirements.txt) available, open [the demo](notebooks/D_demo.ipynb) and choose **Run all**. Compare USD 200 with USD 160 and turn indoor alternatives off. [Expected outcomes](tests/README.md) are independent of the real data.
5. Start your own notebook from your personal guide. Clear outputs before committing.

## Build and release

| I need to… | Open |
|---|---|
| Find the component that produces a field | [Design](docs/DESIGN.md) and [data contracts](docs/contracts.md) |
| Pick a task or check a deadline | [Work plan](docs/roadmap.md) and [milestones](docs/milestones.md) |
| Start a branch or fix a conflict | [Contributing](CONTRIBUTING.md) and [merge checklist](docs/merge.md) |
| Test a release or restore a previous version | [Deployment guide](docs/DEPLOY.md) |
| Prepare the pitch and the narrated user journey | [Presentation kit](presentation/README.md) and [video plan](presentation/DEMO.md) |

The project runs on course Databricks compute. Only source checks and source packaging run in GitHub Actions. Keep data, personal information, private links and credentials outside Git. When the real pipeline is ready, replace the starter instructions with the verified run order, dependency versions, data loading prerequisites, seeds and configuration. Every contributor documents the work they actually completed.
