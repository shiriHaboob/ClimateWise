# Person 2 · B | Activities, pitch and narrated demo

[Open my notebook](notebooks/B_activities.ipynb) · [My tests](tests/test_activities.py) · [Team contacts](COLLABORATORS.md) · [Merge guide](docs/merge.md)

## My first change

Build two days of requested activities. Check that one indoor option can cover only one interruption.

Example branch — `feat/b1-4-daily-plan`

Use example_query and examples from the [fixtures](climatewise/demo.py). Build the POI mapping before A publishes coordinates.

Start from [the planner](climatewise/activities/planner.py). Define the fair-weather plan independently of future weather. Use the same requested activities across listings. Record unsupported requests and allowed substitutes explicitly. Open the [pitch kit](presentation/README.md).

## What I deliver

Give C the plan and substitution logic. Give D the categories and examples for the user study. Give A deduplicated POI counts and static ranking. Write and design the entire slide deck. Own the required narrated demo from script to final link. See the [recording plan](presentation/DEMO.md). Check Moodle for a separate poster and prepare it if required. All four present.

## My 14 tasks

Update progress in the private tracker using the linked task ID. See [team milestones and official dates](docs/milestones.md).

| Task | Done when |
|---|---|
| [B1.1](docs/issues/B1.md) | Agree on activity families, subtypes and indoor, outdoor or unknown labels. |
| [B1.2](docs/issues/B1.md) | Ingest Places, save stages and audit confidence and classification manually. |
| [B1.3](docs/issues/B1.md) | Use H3 and exact distances for the 3 km venue search. Check boundary cases and duplicate joins manually. |
| [B4.1](docs/issues/B4.md) | Own activity regression cases for repeated rain, no eligible backup, unmet requests and reset between trips. |
| [B1.4](docs/issues/B1.md) | Build one daily request by cycling through ranked categories available at the destination. Use the same requests for every stay. Rank venues by fit, distance and ID. Keep misses and send C a one-city example. |
| [B2.1](docs/issues/B2.md) | Deliver unique linked venue counts across five countries to A before the scale check. Audit categories, distance and sample matches. |
| [B2.2](docs/issues/B2.md) | For each weather disruption select an approved, compatible alternative using similarity, preference and distance. Protect later reservations. Test two rainy days without reuse and reset for each scenario. |
| [B2.3](docs/issues/B2.md) | Implement static preference ranking and switches for removing venues or substitution. |
| [B4.2](docs/issues/B4.md) | Audit real cross-country joins, daily request denominators and substitution fairness across methods. |
| [B2.4](docs/issues/B2.md) | Trace a plan and substitutions by hand. Send A the substitution rate and average fit of fulfilled activities, including substitutes. Document the case where no request is met. |
| [B3.1](docs/issues/B3.md) | Check Moodle and prepare a poster only if required. B outlines the pitch, collects notes and sources and writes and designs all slides. Cover the problem, value, data, methods, diagram, UI and evidence. |
| [B3.2](docs/issues/B3.md) | B writes the script, captures both working clients directly, narrates and edits one English demo lasting 2–6 minutes. Check audio and access and send A the link. A verifies the link for the report. A second narrated slide video of up to seven minutes is optional. |
| [B3.3](docs/issues/B3.md) | Lead the full Zoom rehearsal with all four speakers. Note what needs fixing. Time the 5–7 minute pitch including the demo and plan for questions. Verify at least 80% readiness. After checking any corrections, submit the slides if open and confirm receipt. Follow the official slide deadline for the assigned session. Follow any separate poster instructions. |
| [B3.4](docs/issues/B3.md) | Ensure all four attend and present at the assigned session. |

## Report and live pitch

Collect talking points, sources and charts by Jan 19. Write and design the full presentation by Jan 20. Record and deliver the video by Jan 21. Write and revise my part directly in [REPORT.md](REPORT.md) with results and references by Jan 19. Present the daily plan and substitutions. Meet on Zoom on Jan 22 to rehearse the full pitch and demo and flag any corrections.

## Before I merge

- Add or update a test. Run the shared suite and any affected notebook or user flow on the current branch in Databricks.
- Check the diff and remove any outputs, data or private details. Report the tested commit on the PR.
- Wait for a current green check and no conflicts. Merge my own change. Keep the evidence and AI record privately.
