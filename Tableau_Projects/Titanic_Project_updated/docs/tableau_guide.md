# Tableau Build Guide

Free tool: [Tableau Public](https://public.tableau.com/). These are the steps used to build `tableau/Titanic_Survival_Dashboard.twbx`.

## 1. Connect the data
1. Open Tableau → **Text file** → choose `data/processed/titanic_cleaned.csv`.
2. The data source shows 22 fields and 891 rows.

## 2. Create one calculated field
**Analysis → Create Calculated Field**
- Name: `Survival Rate`
- Formula: `AVG([Survived])`
- Right-click it → **Default Properties → Number Format → Percentage, 1 decimal**.

## 3. Build the sheets
Add `Survival Rate` to **Label** on every bar chart.

| Sheet name | Columns | Rows | Color | Notes |
|---|---|---|---|---|
| Survival by Sex | `Sex` | `Survival Rate` | `Sex` | Female 74.2%, Male 18.9% |
| Survival by Class | `Pclass Label` | `Survival Rate` | (none) | 63.0%, 47.3%, 24.2% |
| Class and Sex | `Pclass Label`, `Sex` | `Survival Rate` | `Sex` | 1st-class women 96.8% |
| Survival by Age Group | `Age Group` | `Survival Rate` | (none) | **Manual sort**: Child, Teen, Adult, Senior |
| Survival by Family | `Family Group` | `Survival Rate` | (none) | Manual sort: Alone, Small, Large |
| Age vs Fare | `Age` | `Fare` | `Sex` | Scatter plot, see notes below |

### Scatter plot notes (Age vs Fare)
- Turn off **Analysis → Aggregate Measures** so every passenger is one point.
- Marks type: **Circle**.
- Colors: Female = blue (`#4E79A7`), Male = orange (`#F28E2B`). In the dashboard the blue (Female) points are drawn on top of the orange (Male) points.
- The Python version (`images/06_age_vs_fare.png`, notebook 02 and `scripts/analysis.py`) uses the same two colors and the same drawing order, so both scatter plots look alike.

## 4. Build the dashboard
1. Click **New Dashboard**, name it `Titanic Dashboard`, set **Size → Fixed size → 1200 x 800**.
2. Drag the sheets in (tiled): row 1: Sex, Class, Class and Sex; row 2: Age Group, Family, Age vs Fare.
3. Tick **Show dashboard title** and set it to `Titanic Survival Analysis`.

## 5. Save and export
1. **File → Save As → Tableau Packaged Workbook (.twbx)** and save it in `tableau/`. Use `.twbx` (not `.twb`) because it includes the data.
2. Tableau Public has no "Export Image". Open the dashboard tab, press **Windows + Shift + S**, select the dashboard, and save it as `images/tableau_dashboard.png`.
