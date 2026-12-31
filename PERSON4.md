# Person 4 · D | Interface, users and acceptance

[Open my notebook](notebooks/D_demo.ipynb) · [My tests](tests/test_presenter.py) · [Team contacts](COLLABORATORS.md) · [Merge guide](docs/merge.md)

## My first change

Run a USD 200 search, reduce the budget and decline indoor backups. Record the expected outcomes before wiring a real table.

Example branch — `feat/d1-2-query-controls`

Start with [fixtures](climatewise/demo.py) and [the presenter](app/presenter.py). You can build the controls, screenshots and feedback sequence while data and scoring are in progress.

Start from the [app brief](app/README.md), [demo notebook](notebooks/D_demo.ipynb) and [user journey](presentation/README.md). Call C’s recommend(query) in both clients. Keep filtering, scoring and ranking in C’s engine. Preserve order and values when drawing charts.

## What I deliver

Demonstrate both clients. Give A a runnable app with entry point and dependencies. A deploys it. Check the link, compare clients, report failures and retest. Organize the user study, check interface clarity, prepare charts and verify staff-facing links.

## My 14 tasks

Update progress in the private tracker using the linked task ID. See [team milestones and official dates](docs/milestones.md).

| Task | Done when |
|---|---|
| [D1.1](docs/issues/D1.md) | Design controls, result cards, invalid inputs, no-match messages and feedback using the supplied examples. Keep the returned ranking unchanged. |
| [D1.2](docs/issues/D1.md) | Build the first search screen. Design controls for destination, dates, budget, weather and activity preferences. Label any fixed example fields. Demonstrate a budget change. |
| [D1.3](docs/issues/D1.md) | Demonstrate the interactive notebook with a fresh Run all. Use widgets to change the budget, reject a fallback and reach an empty state. |
| [D1.4](docs/issues/D1.md) | Show both clients on the same request, feedback and empty case. Use the fixture if needed and label it. Keep the working client revision as a fallback. Use C’s actual engine for release. |
| [D2.3](docs/issues/D2.md) | Recruit friends and students who plan trips, outside the project group. Aim for 10–15 volunteers. Record preferences first, then randomize and blind alternative ratings. |
| [D4.1](docs/issues/D4.md) | Give A the runnable app, launch instructions, pinned dependencies and acceptance cases. Keep the data source explicit. Rehearse with the example, then verify the real engine before release. |
| [D2.1](docs/issues/D2.md) | Open the link from A as a staff-like user. Verify the deployed app calls C’s engine on saved data. Report failures and document any UI sample and its limitations. |
| [D2.2](docs/issues/D2.md) | Run all on the full dataset with ipywidgets. Compare both clients on identical inputs and matching data. Verify ranking, scores and estimated costs directly against C. Repeat before release. |
| [D3.2](docs/issues/D3.md) | Check both clients for readable units, total price, headings, long labels and an actionable empty state. Fix unclear wording or layout and save before-and-after evidence privately. Use examples if necessary. |
| [D2.4](docs/issues/D2.md) | Summarize ratings from 1 to 5 with reasons, recruitment, actual sample size and limitations. Report usability and changes separately. Share the summary with A and B. |
| [D3.1](docs/issues/D3.md) | Measure end-to-end response time. Send B charts based on real measurements and clean backup screenshots. B adds them to the slides. |
| [D4.2](docs/issues/D4.md) | After every release compare clients on matching inputs, budget, feedback and empty states. Report failures to A and retest after recovery. Save the tested revision and outcomes privately. |
| [D3.3](docs/issues/D3.md) | Verify clean notebook sources and separate complete staff-facing exports. |
| [D3.4](docs/issues/D3.md) | Ask someone outside the team to open all four links with appropriate access. Before the Zoom rehearsal, recheck the PDF, English, AI statement, video, exports and Moodle updates. Report to A. B provides backup. |

## Report and live pitch

Give B the demo steps, feedback summary, charts and screenshots by Jan 19. Write and revise my part directly in [REPORT.md](REPORT.md) with results and references by Jan 19. Demonstrate a preference change. B prepares all slides. Meet on Zoom on Jan 22 to rehearse the full pitch and demo and flag any corrections.

## Before I merge

- Add or update a test. Run the shared suite and any affected notebook or user flow on the current branch in Databricks.
- Check the diff and remove any outputs, data or private details. Report the tested commit on the PR.
- Wait for a current green check and no conflicts. Merge my own change. Keep the evidence and AI record privately.
