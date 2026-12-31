# Person 1 · A | Listings, infrastructure and evaluation

[Open my notebook](notebooks/A_listings.ipynb) · [My tests](tests/test_listings.py) · [Team contacts](COLLABORATORS.md) · [Merge guide](docs/merge.md)

## My first change

Confirm access for all four and run a failing PR followed by a fixed one. Publish the listing key and coordinate schema first.

Example branch — `chore/a4-1-access`

Until B and C deliver real tables, use artificial venue and station mappings to check row counts and budget filters.

Start from [listing filters](climatewise/listings/filters.py) and [evaluation](climatewise/evaluation/metrics.py). You maintain the workflow `.github/workflows/ci.yml`, [repository checks](checks/repository.py) and [deployment process](docs/DEPLOY.md).

## What I deliver

Send stable IDs to B and C, the eligibility filter to C and the tested release link to B and D privately. Check the metrics in the shared English report and collect private links for the final PDF. You own deployment and recovery. Everyone can merge without waiting for you.

## My 14 tasks

Update progress in the private tracker using the linked task ID. See [team milestones and official dates](docs/milestones.md).

| Task | Done when |
|---|---|
| [A1.1](docs/issues/A1.md) | Confirm owners and permissions. Check Moodle notices, forum rulings, pitch slot and data delivery instructions at setup and before submitting. |
| [A1.2](docs/issues/A1.md) | Publish a first ID and location view for B and C. Deduplicate listings and profile geography, price and ratings by stage. |
| [A1.3](docs/issues/A1.md) | Test stay cost, length, budget boundaries and tri-state amenities. |
| [A4.1](docs/issues/A4.md) | Verify all four Git folders, write access, authorized compute and tests. Protect main, require current branches and a green check, then prove a failed PR is blocked and a fixed PR can be self-merged. Maintain CI. |
| [A1.4](docs/issues/A1.md) | Join listings, venues and stations for the pilot city. Audit missing and repeated keys. With C, run a search without the UI. |
| [A2.1](docs/issues/A2.md) | Count at least 500,000 listings and 100,000 distinct external items after filtering. If short, expand coverage, recheck and verify again before release. |
| [A4.2](docs/issues/A4.md) | Maintain CD. Check packaging. Rehearse delivery and recovery. Deploy the tested revision to Databricks Apps. Send B and D the revision and link privately. Own permissions, updates and rollback. |
| [A2.2](docs/issues/A2.md) | Build the price/rating baseline and paired runner. Start with fixtures, then call C directly. The evaluation must run without the app. |
| [A2.3](docs/issues/A2.md) | After C validates on 2022, freeze scenarios, requests, cohorts, metrics, ablations and configuration before test replay. |
| [A2.4](docs/issues/A2.md) | Compare retention overall and on shared trips with consecutive adverse days. Include the three baselines, four separate ablations, threshold effects on top choice and retention, budget breaches, empty searches and hand checks. |
| [A3.1](docs/issues/A3.md) | Review the shared outline. Everyone writes and revises their own part directly in `REPORT.md` with results and references. A checks the full draft for consistency and finalizes formatting and links in the private PDF. |
| [A3.2](docs/issues/A3.md) | Verify all code and notebooks, meaningful contributions by all four, reproducible setup and repository hygiene. |
| [A3.3](docs/issues/A3.md) | Finalize the English PDF and all four links in order. Review access to collected data, required saved stages and any UI sample. |
| [A3.4](docs/issues/A3.md) | Have the full package ready for the Zoom rehearsal. Submit if open after checking any corrections. D checks the links, with B as backup. Save receipt. Follow the official submission deadline. |

Privately give B the tested app link and notebook revision. Check playback of the narrated video from B and add the verified link to the report.

## Report and live pitch

Send B the problem statement, verified counts, sources and relevant charts by Jan 19. Write and revise my part directly in [REPORT.md](REPORT.md) with results and references by Jan 19. Review the full draft for consistency on Jan 20 and prepare the private PDF by Jan 21. Present the problem and data. B prepares all slides. Meet on Zoom on Jan 22 to rehearse the full pitch and demo and flag any corrections.

## Before I merge

- Add or update a test. Run the shared suite and any affected notebook or user flow on the current branch in Databricks.
- Check the diff and remove any outputs, data or private details. Report the tested commit on the PR.
- Wait for a current green check and no conflicts. Merge my own change. Keep the evidence and AI record privately.
