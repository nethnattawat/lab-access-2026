# Lab Access 2026

Broadband Access Network Engineering Department — an interactive dashboard of lab site-access requests for 2026.

## What it shows

- Requests, person-days, people, vendors and approval rate
- Monthly trend, vendors, work types, a daily heatmap of people on site, weekdays, visit length and frequent visitors
- A left-hand filter panel (count by, status, month, vendor, work type) and click-to-filter on charts, vendor tags and person names
- English / Thai and light / dark modes

## Files

| File | Purpose |
|---|---|
| `index.html` | The dashboard (single page, no build step) |
| `data.json` | Cleaned 2026 records: every request with at least one access day in 2026. Phone numbers removed, company names merged, work type inferred from the Reason field |
| `scripts/prep.py` | Turns the raw `Site_Access_Record.csv` export into `data.json` (`python3 scripts/prep.py Site_Access_Record.csv data.json`) |

## Run locally

The page loads `data.json` with `fetch`, so open it through a local web server rather than by double-clicking:

```bash
python3 -m http.server 8000
# then open http://localhost:8000
```

## Counting rules

- **Requests** — one row of the access form. Rows that cross 1 Jan 2026 are included.
- **Person-days** — one person on site for one calendar day (weekends included). A person under two overlapping or duplicated requests counts once per day.
- **Work type** — inferred from keywords in the Reason field. ONU · CPE includes Wi‑Fi 6/7, ACS / TR‑069, TR‑398 / longevity and voice.

Source: `Site_Access_Record.csv`, file as of 18 Dec 2026.
