# Contract v1

Keep the example objects small. The tables below describe the proposed real
data boundary. Bind logical names to workspace storage in configuration.
Each owner saves raw, cleaned and ready stages with versions, filters, units,
counts, keys and missingness. No data or credentials in this repository.

| Lead | Logical table or call | Grain and required fields |
|---|---|---|
| A | listings | listing_id (string), destination, country, lat, lon, nightly_usd, rating, ac and heating (nullable booleans), available pricing terms |
| B | venues | venue_id, family, subtype, indoor (nullable), confidence, lat, lon |
| B | nearby | one row per listing_id and venue_id, distance_km |
| C | stations | one eligible station_id per listing_id, distance_km, source, development coverage |
| C | weather | unique station_id and date, temp_c, rain_mm, wind_ms, quality flags, split |
| C | windows | station_id, start_date, length, start_season, split, valid consecutive days |
| C | recommend(query) | destination, dates, USD lodging budget, ordered daily activity requests, accepted backups, weather tolerances |
| C | result | ranked listing IDs, estimated lodging totals, VRS, alternatives, explanation or reason for no matches |
| D | result_cards(rows) | preserve listing IDs, order, raw scores and costs. Format explanations and backups for both clients |
| A | evaluation | query_id, method, scenario_id, listing_id, requested, met, replaced, quality, comfort, utility, cost, duration, diagnostics |

A publishes listing coordinates first. B and C join them independently.
C delivers the [independent engine](../climatewise/engine.py) to A and D. D displays the returned results and sends edited preferences back as a fresh query. Use [example inputs](../climatewise/demo.py) until the real adapter is available. Use IDs, not row positions. Flag missing links, check
duplicate keys and review distance boundaries by hand. Dates are calendar
dates with exclusive checkout for costs. The example uses one activity day per
night. For the first version plan one main activity per activity day. Document
the check-in and check-out convention and use it across all methods. Store money in USD,
distances in km and wind in m/s after conversion. Do not infer opening hours.

## Selection and evaluation

- Filter before ranking. Fix the daily requests once across all candidates.
  Rank eligible original venues by fit then distance then stable ID. Reserve
  future choices. Missing slots stay in the denominator. On disruption, use an
  acceptable unused backup based on similarity, fit and distance, without
  seeing future weather. Reset used venues for each new path.
- Development 2015–21, validation 2022, test 2023–24. Select stations using
  development coverage. Use contiguous blocks in the start season. Share
  paths per station, length and season. Align dates across methods and
  candidate comparisons. Choose stays before revealing test weather.
- Combine mean quality over all requests and mean daily amenity suitability
  with nonnegative weights totaling one. Both lie in [0,1]. VRS equals 100
  times the weighted combination of mean utility and the mean of the worst
  10% of utilities. Choose the risk weight on validation. Never use VRS alone
  as the outcome. Example defaults are provisional.
- Pair against price/rating (A), static preferences (B) and average weather (C).
  Hold requests, candidates, budgets, test dates and replay rules constant.
  Compare retention overall and on the same trips with consecutive adverse
  days. Record sample sizes, failures and runtime. Verify with hand examples.

## From category choices to daily plans

These rules describe the full system each team member will build. The two-night
example already has fixed requests and supports rain only.

- D shows categories and subcategories with coverage at the destination. Collect the traveler's ranked preferences and acceptable substitutes separately.
- B cycles through the selected categories in order before looking at weather. Choosing nature first and culture second gives nature, culture, nature on a three-day plan. Assign that sequence once per query.
- B checks season, opening hours and visit duration when known. Flag unknowns. Among unused eligible places choose the best fit, then the nearer place, then the stable ID. Keep a record of each unfilled request. Never drop it to improve a score.
- On a disruption, B uses only approved, compatible places. Rank by similarity to the original activity, personal fit and distance. Reserve places planned for later days. Send C the daily plan, the chosen backup, the reason for it and the fit score from 0 to 1. D shows the plan, score and explanation.
- A checks joins for the US, France, Italy, Spain and the UK. B checks Overture Places families, confidence and the 3 km venue radius. C checks NOAA GSOD station-day keys, units and coverage within 30 km and evaluates ERA5-Land if coverage is inadequate. Keep each filtering stage and record exclusions. Never count repeated joins as distinct items.

## Evaluation checks

- A compares the same budgets, dates, cases, substitution rules and candidates across methods. A and C use a common weather reference per destination to identify trips with at least two consecutive days outside the user's tolerances. Report results for all trips and for that shared subset. Select the accommodation before revealing the test weather.
- A reports retention as fulfilled requests divided by all requests. Include qualifying substitutes. Show paired differences in percentage points, sample sizes, budget violations and searches without results. If there are enough independent observations, report a confidence interval for the mean paired difference. Include failure examples.
- B reports the substitution rate over all requests. For retained activity quality, average the fit scores only over fulfilled requests, including accepted alternatives. If none are fulfilled, mark quality as unavailable. For trip utility, all original requests remain in the denominator and every miss contributes zero.
- C changes one weather threshold at a time in 2022, holding queries and sampled paths constant. A records changes in the winning stay and in retention. Freeze choices before testing on 2023–2024. C reports VRS, utility in the worst 10%, compatible days and runtime. B and C also run the four separate removal tests named in their personal guides.
- D asks each participant about preferences before showing alternatives in random order with the method hidden. Ask for a 1–5 rating and a short reason. Separately observe the participant changing a preference or rejecting a backup. Summarize recruitment, sample size, limits and design changes without publishing individual responses.
