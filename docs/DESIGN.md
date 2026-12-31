# What runs when

[Field definitions and scoring](contracts.md) · [Task owners](../COLLABORATORS.md) · [Tests](../tests/README.md)

## Offline preparation in Databricks

A cleans the listing snapshot, publishes stable listing keys and records filtering counts. B and C can start independently with invented records. When A's view is available they join their own data to it. B indexes nearby venues and candidate alternatives. C matches stations and stores eligible continuous windows by season and trip length. Keep raw, processed and ready tables with version and quality checks in the workspace.

## Online recommendation

1. C validates the request even when called directly. D checks form inputs for usability. A's filters keep stays within the destination, duration and lodging budget.
2. B fixes the requested activity slots for the traveler, then picks suitable venues by fit, distance and stable ID. Never give a listing extra credit by deleting unmet requests.
3. C shares historical paths for matching station and trip settings. B replaces disrupted activities with allowed unused alternatives using information available that day. Reset choices for the next path.
4. C aggregates utility and downside risk and returns the ranked results, costs, reasons and fallback examples. D displays these in the app and notebook without reranking. A changed preference creates a fresh request.

## Evaluation

A fixes the candidate set and comparison rules before test replay. Keep the same held-out dates across methods. B checks substitution fairness. C measures latency at several candidate counts and checks score distributions within destinations. D separates blinded alternative ratings from usability feedback. Include adverse sequences, sparse coverage and failure examples. The course notebook must run on the complete eligible data.

## First joint test

Use the two-night fictional case in the [test guide](../tests/README.md). Repeat the flow for one real city on course compute and record the joins, budget, missed activity slots, available substitutes and elapsed time privately. Verify the plan is fixed before weather is revealed. Use the [roadmap](roadmap.md) for remaining requirements.
