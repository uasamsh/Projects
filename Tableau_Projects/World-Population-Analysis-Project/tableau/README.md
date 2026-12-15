# Tableau Workbook

`World_population_Data.twbx` is a packaged workbook (the data is included). Open it with Tableau Public (free) or Tableau Desktop.

![World Population Dashboard](../images/08_world_population_dashboard.png)

## Dashboard

`World Population Dashboard` (`1200 × 800`) combines the headline KPIs (`7.97B` 2022 total, `+115.8%` growth since 1970, `35.65%` China & India share, `57.30%` Top 10 share) with `World Map`, `Global Trend`, `Top 10 Countries`, `China vs India`, `Top 10 Density`, and `Population Tiers`.

## Sheets

| Sheet | Question answered | Python chart |
|---|---|---|
| Global Trend | How did the world population grow from 1970 to 2022? | `01_global_population_trend.png` |
| Top 10 Countries | Which 10 countries are the most populous in 2022? | `02_top_10_countries_2022.png` |
| China vs India | How did China and India compare over time? | `03_china_vs_india_trend.png` |
| Population Tiers | How many countries fall into each size tier? | `04_population_tiers.png` |
| Top 10 Density | Which countries/territories are the most densely populated? | `05_top_10_density.png` |
| Area vs Population | How do land area, population and growth status relate? | `06_area_vs_population.png` |
| World Map | Where do the people live? | `07_world_map.png` |

Colors: blue `#4E79A7`, orange `#F28E2B`, green `#59A14F`, grey `#9AA0A6`. The Python charts in `../images/` use the same colors.

## Data source

`../data/processed/world_population_cleaned.csv` (234 rows, 24 columns, no missing values). The workbook stores a data extract, so it opens on any computer.

## How it was built

Step-by-step instructions are in [the Tableau guide](../docs/tableau_guide.md).
