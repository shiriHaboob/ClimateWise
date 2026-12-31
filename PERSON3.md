# Person 3 · C | Recommendation engine, weather and risk

[Open my notebook](notebooks/C_weather.ipynb) · [My tests](tests/test_weather.py) · [Team contacts](COLLABORATORS.md) · [Merge guide](docs/merge.md)

## My first change

Run [C_engine_check](notebooks/C_engine_check.ipynb) without an app. Publish the input and output contract and verify the worst 10 percent by hand.

Example branch — `feat/c1-3-consecutive-days`

Use generated station-day sequences and the sample queries until A publishes coordinates and B supplies venue links.

You own [recommend(query)](climatewise/engine.py) and [its tests](tests/test_engine.py). Integrate A’s filters and B’s planner. Start from [complete windows](climatewise/weather/windows.py) and [risk scoring](climatewise/weather/scoring.py). Precompute seasonal paths and measure performance with increasing candidates. Check within-city score distributions before fixing weights.

## What I deliver

Give A a direct call for evaluation. Supply D with the same call returning final ranked results. Send A the scenario IDs and mean-weather baseline. Audit the frozen version and reproduce the notebook without help from its author.

## My 14 tasks

Update progress in the private tracker using the linked task ID. See [team milestones and official dates](docs/milestones.md).

| Task | Done when |
|---|---|
| [C1.1](docs/issues/C1.md) | Own the query and result contract. Confirm station keys, units, dates and missing values with A and B. Send D a sample request, ordered results and an empty case. |
| [C1.2](docs/issues/C1.md) | Audit station days, precipitation flags, units and missing dates. Save stages. |
| [C1.3](docs/issues/C1.md) | Build contiguous seasonal windows without crossing a time split. |
| [C1.4](docs/issues/C1.md) | Select the nearest eligible station using development coverage and audit matches. |
| [C4.1](docs/issues/C4.md) | Run the engine independently in C_engine_check. Start with fixtures and show the city pilot on a fixed path. Check budget, sort order, partial tails, missing days and chronological isolation. Add tests for every regression. |
| [C2.1](docs/issues/C2.md) | Count distinct usable linked station-days by destination and season for A. Expand station coverage or validate and document a fallback as needed. |
| [C2.2](docs/issues/C2.md) | Own recommend(query). Combine A’s eligibility and B’s plan and substitutions with shared Monte Carlo blocks. Check amenity utility, tail risk and weights by hand. Return ranked stays, costs, scores, alternatives and explanations. |
| [C2.3](docs/issues/C2.md) | Implement the mean-weather baseline and separate amenity and risk ablations. |
| [C3.1](docs/issues/C3.md) | Run the full engine without either UI. Measure median and p95 by stage, candidate count and simulation count before and after optimization. Repeat after freezing. D measures the user-facing time separately. |
| [C2.4](docs/issues/C2.md) | In 2022 validation, vary rain, wind and temperature thresholds one at a time. Send A paired choices and retention. Freeze scoring settings before the held-out test. |
| [C3.3](docs/issues/C3.md) | Supply the method diagram, formulas and rationale for the report and pitch. |
| [C3.2](docs/issues/C3.md) | Review within-city score distributions on validation first. Report ties, rank changes, VRS, lower-tail utility and weather-compatible days by destination, season and profile. Never tune on the test period. |
| [C4.2](docs/issues/C4.md) | Independently verify pre-reveal choices, paired baselines, budgets, score variation and runtime evidence. |
| [C3.4](docs/issues/C3.md) | Reproduce from the README in the course workspace and compare outputs. |

## Report and live pitch

Give B the method diagram, verified results, sources and charts by Jan 19. Write and revise my part directly in [REPORT.md](REPORT.md) with results and references by Jan 19. Present the method and evidence. B prepares all slides. Meet on Zoom on Jan 22 to rehearse the full pitch and demo and flag any corrections.

## Before I merge

- Add or update a test. Run the shared suite and any affected notebook or user flow on the current branch in Databricks.
- Check the diff and remove any outputs, data or private details. Report the tested commit on the PR.
- Wait for a current green check and no conflicts. Merge my own change. Keep the evidence and AI record privately.
