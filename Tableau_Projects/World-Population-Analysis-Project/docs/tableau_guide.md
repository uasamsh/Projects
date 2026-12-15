# Tableau Guide

Goal: rebuild the 7 Python charts as Tableau sheets.
Data source: `data/processed/world_population_cleaned.csv` (234 rows, 24 columns).
Workbook: `tableau/World_population_Data.twbx` (packaged workbook, the data extract is inside).

## 1. Connect
1. Tableau Public / Desktop > Connect > Text file > choose the cleaned CSV.
2. Check that `CCA3` shows Namibia (`NA`) as a text value, not Null.
3. Set `Name` geographic role to Country/Region (for the map).

## 2. Calculated fields (Analysis > Create Calculated Field)
| Name | Formula | Used in |
|---|---|---|
| `Pop 2022 Millions` | `[2022] / 1000` | Area vs Population |
| `Highlight Label` | `IF [Name]="China" OR [Name]="India" OR [Name]="United States" OR [Name]="Russia" OR [Name]="Bangladesh" THEN [Name] ELSE "" END` | Area vs Population (labels) |
| `Top 2 Highlight` | `IF [Name]="China" OR [Name]="India" THEN "Top 2" ELSE "Other" END` | Top 10 Countries (colour) |

## 3. Sheets
Colours are the Tableau 10 colours used in the Python charts: blue `#4E79A7`, orange `#F28E2B`, green `#59A14F`, grey `#9AA0A6`.

| # | Sheet name | Build |
|---|---|---|
| 1 | Global Trend | `Measure Names` on Columns (filter to the 8 years), `Measure Values` twice on Rows. Dual axis, one Area and one Line with markers and labels, axes synchronised. Colour `#4E79A7` (area at 12.5% opacity). Y axis fixed ticks: origin 0, interval 2,000,000, title "Total World Population (Billions)", label format `0,,.00"B"`. Grid lines off. |
| 2 | Top 10 Countries | `Name` on Rows, SUM(`2022`) on Columns, Top 10 filter by SUM(`2022`), sort descending. Colour by `Top 2 Highlight`: Top 2 = orange (China and India), Other = blue. Label: SUM(`2022`) in millions plus SUM(`World Pop Pct`). X axis fixed 0 to 1,750,000, interval 250,000. |
| 3 | China vs India | `Measure Names` on Columns, `Measure Values` on Rows, filter `Name` to China and India, colour by `Name` (China orange, India blue). Y axis fixed 400,000 to 1,600,000, interval 200,000, title "Population (Millions)". |
| 4 | Population Tiers | `Population_Tier` on Columns, COUNT(`Name`) on Rows. Manual sort: Under 1M, 1M - 10M, 10M - 50M, 50M - 100M, 100M+. Y axis fixed 0 to 105, interval 20. |
| 5 | Top 10 Density | `Name` on Rows, AVG(`Density (per km²)`) on Columns, filter `Name` to the 10 densest (Macau, Monaco, Singapore, Hong Kong, Gibraltar, Bahrain, Maldives, Malta, Sint Maarten, Bermuda), sort descending, colour `#59A14F`. X axis fixed 0 to 27,500, interval 5,000. |
| 6 | Area vs Population | `Area (km²)` on Columns, `Pop 2022 Millions` on Rows, both log axes, `Name` on Detail, `Growth_Status` on Colour (Shrinking orange, Stable grey, Moderate blue, Rapid green), `Highlight Label` on Label. |
| 7 | World Map | `Name` (Country) double-click, SUM(`2022`) on Colour (default blue-teal palette, same as `07_world_map.png`). Mark type: Map. Title: World population by country (2022). |

### Known difference: time axis
`Global Trend` and `China vs India` use `Measure Names` on Columns, so Tableau places the 8 year labels at equal distances (2020 and 2022 are as far apart as 2000 and 2010). The Python charts use a true numeric year axis, so their lines look straighter. The numbers are identical. To get the true time axis in Tableau too, duplicate the data source, pivot the 8 year columns (Pivot Field Names = `Year` as a number, Pivot Field Values = `Population`) and put `Year` (continuous) on Columns.

### Map view
The saved view of the `World Map` sheet shows longitude -120 to 245.5, so Alaska is repeated at the right edge. `07_world_map.png` (Python) uses the same area, so both maps look the same. If you pan or zoom the map in Tableau, take the screenshot again after resetting the view.

## 4. Dashboard
The workbook includes `World Population Dashboard` (size Fixed `1200 × 800`). The KPI summary is the dashboard title text (not separate sheets). The dashboard combines the headline KPI summary (`7.97B` 2022 total, `+115.8%` growth since 1970, `35.65%` China & India share, `57.30%` Top 10 share) with `World Map`, `Global Trend`, and `Top 10 Countries` in the top row, and `China vs India`, `Top 10 Density`, and `Population Tiers` in the bottom row.

## 5. Save and check
- Save as `tableau/World_population_Data.twbx` (use `.twbx`, not `.twb`, because it includes the data).
- Tableau Public has no "Export Image": open the dashboard, press **Windows + Shift + S**, select the whole dashboard and save it as `images/08_world_population_dashboard.png`.
- Values in Tableau must match the README: total 2022 = 7.97 B, Top 10 share = 57.30 %, 14 countries above 100 M, Macau density 23,172.
- The workbook was built on a Windows PC and its data connection points to the CSV on that PC. The data extract inside the `.twbx` still opens everywhere; only "Refresh" needs the CSV path to be edited (Data Source tab > Edit Connection).
