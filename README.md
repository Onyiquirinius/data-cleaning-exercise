# Data Cleaning Exercise

A practical data cleaning exercise in Python, built by **Francis Onyeji**, Operations & Expansion Manager.

## The problem

Operational data rarely arrives clean. This sample file has the usual problems:

- The same customer written three ways (`Adebayo T.`, `adebayo t`, `ADEBAYO T.`)
- Inconsistent city capitalisation (`Lagos`, `lagos`, `LAGOS`)
- Amounts in mixed formats (`1,200`, `₦1,200`, `1200.00`, ` 1200`)
- Four different date formats in one column

## What the script does

`clean data.py` standardises names and cities, converts every amount to a plain number, parses all dates to ISO format, removes exact duplicates, and writes `clean sales data.csv` with a short cleaning report.

## How to run

```bash
python "clean data.py"
```

## Why it matters

Every operations dashboard is only as good as the data under it. In my roles I maintained 200+ patient records a month with full accuracy and ran daily delivery tracking checks. This exercise shows the same discipline applied to messy business data: standardise first, analyse second.
