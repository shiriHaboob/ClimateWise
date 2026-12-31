# ClimateWise

> **Shared working draft.** By Jan 19, edit your own paragraphs here in English, including results and citations. Use a short branch from the latest `main` and [merge your pull request](docs/merge.md) after the checks pass. Keep other contributors’ text intact. Send presentation material to B separately.
>
> Replace the prompts as you write. Keep the headings stable while others are editing. A reviews the full draft on Jan 20 and prepares one private PDF by Jan 21 using the [release checklist](docs/release.md). Remove drafting notes and role labels from that PDF. Keep personal details, private links, datasets and individual responses out of Git.

## 1. TL;DR

*A — In two or three sentences, name the traveler’s decision, what the tool does and the main verified result.*

## 2. Introduction

*A — Explain why weather disruptions matter to travelers on a budget. Compare existing approaches, state the approved research question and explain the contribution.*

## 3. Methodology

### 3.1 Offline preparation

*A — Describe the saved tables connecting stays, venues and weather stations. Explain what is precomputed and why.*

### 3.2 Daily plans and substitutions

*B — Explain how preferences and distance determine the fair-weather plan. Give a two-day disruption example, including the rule against reusing venues. Define activity fit.*

### 3.3 Simulation and ranking

*C — Explain when a stay is selected, how historical sequences are sampled, how amenities affect daily utility and how the lower tail enters the score. Include the key equations and a pipeline diagram or a reference to it.*

### 3.4 Search and feedback

*D — Describe the request, ranked output and effect of rejecting a substitute or changing a preference in both interfaces.*

## 4. Experimental setup

### 4.1 Data

*A — Describe the Airbnb records, scope, coverage and counts at each filter.*

*B — Describe the source, collection and grouping of places, the unit of observation and filter counts.*

*C — Describe station observations, collection, units, coverage and counts before and after filtering.*

### 4.2 Data integration

*A — Explain how the joins were verified and account for listings lost or duplicated.*

*B — Describe venue matching, radii and boundary checks.*

*C — Describe station selection, seasonal coverage and distance checks.*

### 4.3 Analysis and preprocessing

*A — Summarize final counts, distributions, missing fields, outliers and the decisions they informed.*

*B — Explain the treatment of ambiguous categories and missing opening information.*

*C — Explain how gaps and quality flags affect valid weather windows.*

### 4.4 Evaluation setup

*A — Justify queries, splits, metrics, paired comparisons and the conventional ranking baseline.*

*B — Specify the preference baseline and the tests without attractions or substitution.*

*C — Specify the mean-weather baseline, risk and amenity tests, sensitivity checks and runtime measurements.*

*D — Describe recruitment, actual sample size, blinded ratings and usability tasks separately.*

## 5. Evaluation and results

### 5.1 Recommendation quality

*A — Show measured differences in retention, including consecutive disruptions, budget checks and a failure case.*

### 5.2 Substitutions

*B — Report substitution rates and preference fit. Trace a manually verified example.*

### 5.3 Robustness and performance

*C — Show score distributions within cities, ties, sensitivity, lower-tail results and runtime as the number of stays grows.*

### 5.4 User experience

*D — Summarize ratings, response times, observed difficulties and changes made after feedback. Use aggregates only.*

## 6. Conclusion, limitations and future work

*A — Answer the research question using the results. Explain how limitations affect the conclusion and what to test next.*

## 7. References

*A — Add the sources you cited, using distinct citation keys.*

*B — Add the sources you cited, using distinct citation keys.*

*C — Add the sources you cited, using distinct citation keys.*

*D — Add the sources you cited, using distinct citation keys.*

## 8. Appendix

### 8.1 Links

*Complete and test these links in the private submission copy, in this order.*

1. GitHub repository with the demo notebook
2. Deployed application
3. Narrated demo video and any optional video
4. Collected data and any application sample

### 8.2 AI Use Statement

*Each contributor verifies their actual use privately. Complete the course statement in the submission copy, including the tools, five rows with percentages and the required responsibility paragraph.*

| Part | What the team did | What AI tools did | Team (%) | AI (%) |
|---|---|---|---|---|
| Data collection and integration | | | | |
| Methods | | | | |
| UI and notebook | | | | |
| Evaluation | | | | |
| Report | | | | |

### 8.3 Supporting details

*A — Document saved stages and data locations in the private copy. Cite each appendix from the main text.*

*D — Specify what each client loads and how any application sample was selected and differs from the full data.*

*B and C — Add supporting checks, equations or figures referenced in the main text. Keep the main findings in Section 5.*
