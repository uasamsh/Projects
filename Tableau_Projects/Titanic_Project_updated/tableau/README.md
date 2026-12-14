# Tableau Dashboard

This folder holds the Tableau workbook for the project: `Titanic_Survival_Dashboard.twbx`
(a packaged workbook, so the data is included).

![Tableau Dashboard](../images/tableau_dashboard.png)

## What the dashboard shows

| Sheet | Question answered |
|---|---|
| Survival by Sex | Did men and women survive at different rates? |
| Survival by Class | Did ticket class affect survival? |
| Class and Sex | Was the class effect the same for men and women? |
| Survival by Age Group | Were children more likely to survive? |
| Survival by Family | Did family size change the chances? |
| Age vs Fare | How are age, fare and sex spread across passengers? |

Colors: Female = blue (`#4E79A7`), Male = orange (`#F28E2B`). The Python charts in `../images/` use the same colors.

## Data source

`../data/processed/titanic_cleaned.csv` (891 rows, 22 columns, no missing values).

## How it was built

Step-by-step instructions are in [the Tableau guide](../docs/tableau_guide.md).

## Open the workbook

Open `Titanic_Survival_Dashboard.twbx` with Tableau Public (free) or Tableau Desktop.
