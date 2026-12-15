# World Population Analysis (Python + Tableau)

How has the global population grown from 1970 to 2022, which countries hold the largest share of people, and how do land area, density and growth rates vary across nations?

This project cleans a world population dataset (234 countries and territories, 1970-2022), analyses it with Python (7 charts) and rebuilds the same views as 7 sheets plus a combined executive dashboard in a Tableau workbook.

## Key findings

| Topic | Result |
|---|---|
| Global growth | **3.69 billion** (1970) to **7.97 billion** (2022), up **115.8%** |
| Concentration | China (**17.88%**) and India (**17.77%**) hold **35.65%** of the world population; the top 10 countries hold **57.30%** |
| Size tiers | **14** countries have more than 100 million people; 74 territories have fewer than 1 million |
| China vs India | China +73.4% since 1970, India +154.2%; the gap shrank from about 265M to under 9M |
| Density | Macau (**23,172** people per km²), Monaco and Singapore are the densest; all top 10 are city-states or islands |
| Decline | **15** countries/territories are shrinking, led by Ukraine |

More detail, the takeaways and the limitations are in [the insights file](docs/insights.md).

## Charts (Python)

The Python charts use the same colors as the Tableau sheets.

![Global population growth](images/01_global_population_trend.png)
![Top 10 most populous countries](images/02_top_10_countries_2022.png)
![China vs India](images/03_china_vs_india_trend.png)
![Population tiers](images/04_population_tiers.png)
![Top 10 density](images/05_top_10_density.png)
![Area vs population](images/06_area_vs_population.png)
![World map](images/07_world_map.png)

## Tableau

The workbook `tableau/World_population_Data.twbx` includes **7 sheets** (Global Trend, Top 10 Countries, China vs India, Population Tiers, Top 10 Density, Area vs Population and World Map) plus **`World Population Dashboard`** (`1200 × 800`). The dashboard shows the headline KPIs (`7.97B` 2022 total, `+115.8%` growth since 1970, `35.65%` China & India share, `57.30%` Top 10 share) together with the main visuals. The Python map above (`07_world_map.png`) shows the same part of the world as the Tableau World Map sheet.

![World Population Dashboard](images/08_world_population_dashboard.png)

See the [Tableau folder](tableau/README.md) and the [Tableau guide](docs/tableau_guide.md).

## Project structure

```
World-Population-Analysis/
├── README.md
├── LICENSE.txt
├── requirements.txt
├── .gitignore
├── data/
│   ├── raw/World_Population_Live_Dataset.csv     original data (never modified)
│   ├── processed/world_population_cleaned.csv    cleaned data (234 rows, 24 columns)
│   └── geo/world_countries.geojson               country outlines for the Python map
├── docs/
│   ├── questions.md                              research questions (written before the analysis)
│   ├── data_dictionary.md                        every column explained
│   ├── cleaning_log.md                           what was cleaned and why
│   ├── insights.md                               findings, takeaways, limitations
│   └── tableau_guide.md                          how the Tableau sheets were built
├── notebooks/
│   ├── 01_data_cleaning.ipynb
│   ├── 02_analysis_and_charts.ipynb
│   └── 03_project_checks.ipynb
├── scripts/
│   ├── clean_data.py
│   ├── analysis.py
│   └── check_project.py
├── images/                                       7 Python charts + Tableau dashboard screenshot
└── tableau/
    ├── README.md
    └── World_population_Data.twbx                Tableau workbook
```

## How to run

1. Install Python 3.10 or newer, then the libraries:

   ```
   pip install -r requirements.txt
   ```

2. Run the notebooks in order (start Jupyter in the project folder):

   ```
   jupyter notebook
   ```

   - `01_data_cleaning.ipynb` creates `data/processed/world_population_cleaned.csv`
   - `02_analysis_and_charts.ipynb` prints the key numbers and saves the 7 charts to `images/`
   - `03_project_checks.ipynb` verifies the whole project

   The first cell of each notebook installs the needed libraries with `%pip install`.

3. Or run the scripts from the project root (same results as the notebooks):

   ```
   python scripts/clean_data.py
   python scripts/analysis.py
   python scripts/check_project.py
   ```

## Data cleaning in short

- Namibia's country code is the text `NA`; the CSV is read with `keep_default_na=False` so it is not turned into a missing value.
- `World Population Percentage` (`"17.88%"`) became the number column `World_Pop_Pct`.
- The source population columns are in thousands, so exact values were added (`Pop_2022_Exact`, `Pop_1970_Exact`).
- New columns: growth metrics, `Population_Tier`, `Density_Category` and `Growth_Status`.
- No missing values and no duplicates were found. Details: [cleaning log](docs/cleaning_log.md) and [data dictionary](docs/data_dictionary.md).

## Project checks

`scripts/check_project.py` (also run in notebook 03) checks that the files exist, the data is clean, the numbers quoted in this README and in the insights file match the data, the notebooks have no error outputs, and all Markdown links and images point to real files.

## Documents

- [Research questions](docs/questions.md)
- [Data dictionary](docs/data_dictionary.md)
- [Cleaning log](docs/cleaning_log.md)
- [Insights](docs/insights.md)
- [Tableau guide](docs/tableau_guide.md)

## Limitations

- The 234 rows add up to 7.97 billion people, a little different from other published world totals; data ends in 2022.
- `GrowthRate` has only 2 decimals and is a single-year figure, so it should be read together with the 1970-2022 change.
- Density comes from the source file and differs from population / area for a few tiny territories.
- On the Tableau time charts the 8 year labels are evenly spaced, so the line looks slightly more curved than in Python (the numbers are identical).

## Tools

Python (pandas, NumPy, matplotlib), Jupyter, Tableau Public.

## Author
Uzma Ejaz — [GitHub](https://github.com/uasamsh)

## License

Released under the MIT License, see [LICENSE.txt](LICENSE.txt). Country outlines: Natural Earth (public domain).
