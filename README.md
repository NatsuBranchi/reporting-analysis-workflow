# Reporting & Analysis Workflow

**From raw support and inventory records to a report you can reproduce and challenge.**

[Read the generated report](sample-report.md) · [Support input](data/support.csv) · [Inventory input](data/buying.csv)

## What the sample demonstrates

- **Customer operations:** summarize response timing and escalation categories across 12 fictional tickets.
- **Buying:** identify products with less than 10 days of stock coverage at the illustrative sales rate.
- **Data QA:** reject duplicate IDs, missing columns, invalid categories, and negative numeric values before generating the report.

An escalation count helps decide what to inspect; it does not explain why a ticket was escalated. A stock flag starts a review; it does not create a purchase. All inputs are synthetic, and the sample reports no client or business outcomes.

## Run locally

Requires Python 3 only. No installation, accounts, API credentials or network.

```sh
python -B report.py
python -B -m unittest discover -s tests -v
```

To see a rejected run, copy the `data` folder, duplicate one ticket row in that copy, and call `report()` with the copied folder from Python. The test suite reproduces this case without changing any source file.

## Source and limits

The prior project included customer-care and buying analysis, a filterable buying workbook, and a review of AI-generated replies. This repository is a small standalone reconstruction using fictional data and deterministic checks, not a copy of that workbook or an AI forecast.
