# Tests and expected results

Run [00_contract_check](../notebooks/00_contract_check.ipynb) on a fresh course session. The 23 initial tests cover only the small example. Every new component needs matching tests.

| Test file | Lead | What a failure can mean |
|---|---|---|
| [Listings](test_listings.py) | A | Overspending, invalid stay or denominator error |
| [Activities](test_activities.py) | B | A reused venue or lost request |
| [Weather](test_weather.py) | C | Incorrect risk weight, tail size or empty input |
| [Service compatibility](test_service.py) | C | A previous client lost the example entry point |
| [Engine](test_engine.py) | C | Changed destination, tie-breaking, limits or preferences handled incorrectly |
| [Presenter](test_presenter.py) | D | A view sorted or altered results, or hid a missing backup |
| [Integration](test_integration.py) | Author of the change | State leakage, a missing day, split crossing or incorrect aggregate |

## Two-day acceptance check

Use the interactive notebook with the default example. Repeat in the app once D has connected it. These values apply to the example configuration only.

| Total lodging budget | Indoor backups | Expected |
|---|---|---|
| USD 200 | Yes | B scores 100, followed by A at 62.5 |
| USD 160 | Yes | A costs exactly 160 and is the only result |
| USD 200 | No | Neither listing offers an indoor backup |
| USD 99 | Either | No eligible stay |
| USD 200 again | Yes | The original results return with no state carried over |

## Before a release

Check a real-data path, a known unsuitable alternative, two consecutive disruptions, a tied ranking and an empty result. Log input version, settings, elapsed time, expected and actual outcome privately. D compares the same queries on matching data in both clients. C reruns the full notebook independently. A keeps the correct revision available for recovery.
