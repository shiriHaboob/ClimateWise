# Databricks App | D builds and tests, A deploys

Build the deployed interface here. The first iteration can call
`climatewise.engine.recommend` and must label the example.
Both clients use [result_cards](presenter.py) to display the results returned by C in their original order. Return feedback as a new query. In the real system both clients must use the same deployed logic and the correct data version. Give A the start command, pinned dependencies and configuration requirements.
Keep shared imports available at the chosen deployment root. See [deployment](../docs/DEPLOY.md). Use workspace storage, with access
tested for course staff. Never put credentials in this folder.

Show destination, dates, estimated total lodging cost in USD excluding fees,
preferences and tolerances. Return ranked listings, explanations, alternatives
and a way to refine the request. Handle empty results and unknown information.
If a sample is needed, document its construction separately. The notebook always
uses the full eligible collection.
