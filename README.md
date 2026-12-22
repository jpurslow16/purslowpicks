# Purslow Research

Equity research reports by Jared Purslow.

- `index.html`: the site's home page, with a link to LinkedIn, a short bio and the table of reports.
- `reports/`: the report PDFs that the table links to.

## Updating a report

1. Add the new PDF to `reports/` (for example `ONON-Report-2026-12-19.pdf`) and point the links for that report in `index.html` to it.
2. If the rating, price, target, upside or market cap changed, edit that row in `index.html`.

## Adding a report

Add the PDF to `reports/`, then copy one of the `<tr>` rows in `index.html` and change its values and links.

## Publishing

Turn on GitHub Pages under Settings > Pages, with the source set to the `main` branch and the root folder.

## Live prices

A GitHub Actions workflow (`.github/workflows/update-prices.yml`) runs after each weekday close. It pulls prices from Yahoo Finance with `scripts/update_prices.py` and writes `data/performance.json`, which the page reads to fill the current price and return columns.

- Run it by hand from the Actions tab: Update prices > Run workflow.
- When you add a report, add it to `data/reports.json` (ticker, rating, report price, the date of that price and target) and give its table row cells with a matching `data-ticker`.
