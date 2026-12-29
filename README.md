# Reporting & Analysis Workflow

A Python workflow that turns synthetic support and inventory CSVs into a review report. In the example, 12 tickets yield a median first reply of 10.5 minutes. Two products fall below the stock coverage threshold of 10 days. A duplicate ticket stops the run instead of skewing the report.

[Support CSV](data/support.csv) · [Inventory CSV](data/buying.csv) · [Expected report](sample-report.md) · [Python implementation](report.py) · [Tests](tests/test_report.py)

## Verify locally

Python 3 only. No packages, credentials or network.

```sh
python -B report.py
python -B -m unittest discover -s tests -v
```

The [regression tests](tests/test_report.py) cover the generated output matching the committed report, rejecting a duplicate ticket, and rejecting a negative inventory value. The script also checks for required columns, missing IDs and unsupported categories.

**Known edge case:** a product with zero recorded sales is not flagged by the coverage rule, because estimating days of cover would require dividing by zero. A production report should list those items separately as missing or zero demand, not silently treat them as safe.

**Scope:** standalone reconstruction of the reporting and data-validation decisions from a broader operations project. It is not the original workbook or a production integration.

## What the reviewer can decide

| Input | Signal | Next step for a person |
| --- | --- | --- |
| 12 fictional support tickets | Median time to first reply and escalations by category | Inspect the listed categories before deciding what to change. Counts do not tell you why customers escalated. |
| Fictional sales and stock records | Estimated stock coverage below 10 days | Review the flagged items. A flag never places a purchase order. |

## What I chose and why

- **Reject invalid input instead of quietly dropping rows.** A duplicated ticket can distort the reported count; the workflow stops rather than publishing a plausible but wrong figure.
- **Keep calculations deterministic.** The same inputs produce the same Markdown output. A language model does not calculate the numbers or authorize decisions.
- **Make results inspectable.** The inputs, script and generated report are all here. The data are synthetic; no client outcomes, forecast accuracy, or savings are claimed.

Code and synthetic data: [MIT](LICENSE).
