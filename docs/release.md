# Release review

Follow the [merge and delivery guide](merge.md). A records the tested revision,
app revision and recovery plan privately. D records acceptance results. The GitHub artifact is source only.

- [ ] A: check binding Moodle updates, the slide slot and staff data handoff.
- [ ] A, B, C: after filtering verify at least 500,000 unique listings and
      100,000 relevant external items in total. Audit joins and save all stages.
- [ ] B, C: justify plan, substitutions, lower-tail scoring and scalability. Show
      coverage by region and score distributions without forcing differences.
- [ ] A: report paired tests, failure examples, thresholds, four separate ablations
      and all proposal metrics. D: report blinded personal fit and UI feedback.
- [ ] C: verify direct results without importing either client. D compares the same request, data and seed in the app and notebook, including an empty result and a preference change.
- [ ] A: [deploy the Databricks App](DEPLOY.md), check permissions, keep the prior working revision and send B and D the link privately.
- [ ] D: test the released app and run the full interactive notebook from
      restart with ipywidgets and saved data. Document any UI sample and test access. Keep staff exports separate.
- [ ] B: share [one narrated 2–6 minute demo](../presentation/DEMO.md) covering both clients by Jan 21. A checks playback with staff-like permissions and includes the link in the appendix.
- [ ] B: four presenters, 5–7 minutes including demo, 2–3 minutes of questions,
      at least 80% ready. Slides due at 23:59 the night before the assigned date.
- [ ] A: final report by 1 February 2027 at 23:59. Five standalone body pages
      maximum. Number sections and include a pipeline diagram. Cite all sources.
      Links first in the appendix in this order — repository with notebook,
      deployed UI, videos, data. AI statement second. Check required declaration.
- [ ] All: English throughout. Every project notebook and all code in the public
      repository, no data, secrets, IDs or private staff links. Include setup,
      dependencies, config, seeds, meaningful personal commits and tests.

## Report and staff handoff

The course project instructions (pages 4–8), syllabus and Moodle notices govern submission. Have all deliverables ready by Jan 22. Rehearse the full pitch and demo together on Zoom that day and check any fixes before uploading. [Official deadlines](milestones.md) depend on the assigned session for slides.

- [ ] Each contributor writes and revises their own part directly in [REPORT.md](../REPORT.md) by Jan 19, checking results, figures, citations and English. Each supplies their own verified AI-use record privately. A checks the whole draft for consistency on Jan 20 and prepares one private PDF by Jan 21. Add staff-only links and identifying details only in the private submission copy.
- [ ] Keep the main report self-contained in at most five pages, excluding references and appendices. For Word use 2.54 cm margins on all sides, Arial at least 12 pt and 1.5 line spacing. An unmodified official conference LaTeX template is another option. Number sections, subsections and appendices. Define abbreviations on first use and cite every source and appendix in the text.
- [ ] Open with two or three sentences covering the product, audience and key result. Include the problem, previous approaches, research question, contribution and reasons for the methods. Distinguish offline and online work. Include core formulas and a pipeline diagram, with supporting details in the appendix if needed.
- [ ] Describe data sources, ethical collection, what a record represents and counts before and after each filter. Justify the subset, show join checks, distributions and final statistics, and explain how missing values and outliers were handled. Justify the test cases. Include comparisons, manual checks, sensitivity, main results, limitations, conclusions and future work.
- [ ] After references, put Links first in the order above. Put the AI Use Statement second. Name tools actually used and follow the course table for data collection and integration, methods, UI and notebook, evaluation and report. Document human and tool contributions. Round shares to the nearest 10% and make each row total 100%. Complete the required responsibility paragraph from page 8 with the actual verification steps.
- [ ] Describe saved locations and what each client loads. For a sampled app, explain the sample construction and differences from the full data. Keep private paths in staff materials only.
- [ ] D checks all outputs in a separate HTML or PDF export alongside the .ipynb notebook. Keep the source copy in Git free of outputs. A confirms staff access to all collected data, saved stages and any app sample following Moodle delivery instructions.
- [ ] A submits the report as `project_final_id1_id2_id3_id4.pdf` with the four IDs substituted privately. B confirms the slide filename and assigned session on Moodle. The project guide uses presentation and the syllabus mentions poster. Only prepare a separate poster if announced. Confirm both uploads and retain receipts outside the public repository.
