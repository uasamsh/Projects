# Tableau Build Guide

Free tool: [Tableau Public](https://public.tableau.com/). Takes about 20-30 minutes.

## 1. Connect the data
1. Open Tableau → **Text file** → choose `data/processed/titanic_cleaned.csv`.
2. Check data types: `Survived`, `Pclass`, `Is_Alone`, `Has_Cabin`, `Age_Imputed` can stay as numbers. Text columns should show **Abc**.

## 2. Create one calculated field
**Analysis → Create Calculated Field**
- Name: `Survival Rate`
- Formula: `AVG([Survived])`
- Right-click it → **Default Properties → Number Format → Percentage, 1 decimal**.

## 3. Build the sheets
Use **Circle**, **Bar**, or **Automatic** marks as stated. Add `Survival Rate` to **Label** on every bar chart.

| Sheet name | Columns | Rows | Color | Notes |
|---|---|---|---|---|
| KPI Overall | (none) | `Survival Rate` | (none) | Marks: Text. Expected value 38.4% |
| Survival by Sex | `Sex` | `Survival Rate` | `Sex` | Female 74.2%, Male 18.9% |
| Survival by Class | `Pclass_Label` | `Survival Rate` | (none) | Sort ascending: 1st, 2nd, 3rd |
| Class and Sex | `Pclass_Label`, `Sex` | `Survival Rate` | `Sex` | 1st-class women 96.8% |
| Survival by Age Group | `Age_Group` | `Survival Rate` | (none) | **Manual sort**: Child, Teen, Adult, Senior |
| Survival by Family | `Family_Group` | `Survival Rate` | (none) | Manual sort: Alone, Small, Large |
| Age vs Fare | `Age` | `Fare` | `Sex` | See scatter notes below |

### Scatter plot notes (Age vs Fare)
- Marks type: **Circle** (not Pie).
- Drag `PassengerId` to **Detail**, otherwise Tableau sums everything into one point.
- Make sure `Age` and `Fare` are used as **continuous, not aggregated**: use **Analysis → Aggregate Measures** (turn it off).
- Optional filter: `Age_Imputed` = 0 to show only real ages.

## 4. Build the dashboard
1. Click **New Dashboard**, set **Size → Fixed size → 1200 x 800**.
2. Layout (tiled): title and KPI at the top; row 1: Sex, Class, Class and Sex; row 2: Age Group, Family, Age vs Fare.
3. Tick **Show dashboard title**: *Titanic Survival Analysis*.
4. Add filters for `Sex` and `Pclass_Label`: in a sheet, drag the field to Filters → Show Filter → dropdown **Apply to Worksheets → All Using This Data Source**.
5. Keep one Sex color legend; delete duplicates.

## 5. Save and export
1. **File → Save As → Tableau Packaged Workbook (.twbx)** and save it in `tableau/`. Use `.twbx`, not `.twb`, because `.twbx` includes the data and works on any computer.
2. **Dashboard → Export Image** → save as `images/tableau_dashboard.png`.
3. Optional: **File → Save to Tableau Public** and add the link to the README.
