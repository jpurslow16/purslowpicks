# Purslow Picks

Equity research reports by Jared Purslow.

- `index.html`: the site's home page, with a link to LinkedIn, a short bio and the table of reports.
- `reports/`: the report PDFs that the table links to.

## Updating a report

1. Replace the PDF in `reports/` with the new version, keeping the same file name.
2. If the rating, price, target, upside or market cap changed, edit that row in `index.html`.

## Adding a report

Add the PDF to `reports/`, then copy one of the `<tr>` rows in `index.html` and change its values and links.

## Publishing

Turn on GitHub Pages under Settings > Pages, with the source set to the `main` branch and the root folder.
