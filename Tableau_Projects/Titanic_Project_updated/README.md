# Titanic Survival Analysis (Python + Tableau)

Which passengers were most likely to survive the Titanic disaster, and what does this tell us about how safety decisions affect different groups of people?

This project cleans the classic Titanic passenger data (891 passengers), analyses survival by sex, class, age, family size, fare and port, and presents the results in Python charts and an interactive Tableau dashboard.

## Tableau dashboard

![Tableau Dashboard](images/tableau_dashboard.png)

The workbook and its build steps are in the [tableau folder](tableau/README.md) and in the [Tableau guide](docs/tableau_guide.md).

## Key findings

Overall survival: **38.4%** (342 of 891 passengers).

| Factor | Result |
|---|---|
| Sex | Women survived at **74.2%**, men at **18.9%** |
| Class | 1st class **63.0%**, 2nd class **47.3%**, 3rd class **24.2%** |
| Class and sex | 1st-class women **96.8%**, but 3rd-class women only **50.0%** |
| Age | Children (0-12) **57.5%**, adults (18-59) **36.4%** |
| Family | Small families (2-4) **57.9%**, alone **30.4%**, large families (5+) **16.1%** |

Survival was not random: being female, travelling in a higher class, being a child and travelling with a small family all went with better survival. Full explanations, the other results (teens, seniors, fare, port) and limitations are in [the insights file](docs/insights.md).

## Charts (Python)

The charts use the same style and colors as the Tableau dashboard (Female = blue, Male = orange).

![Survival by Sex](images/01_survival_by_sex.png)
![Survival by Class](images/02_survival_by_class.png)
![Class and Sex](images/03_survival_by_class_and_sex.png)
![Survival by Age Group](images/04_survival_by_age_group.png)
![Survival by Family](images/05_survival_by_family_group.png)
![Age vs Fare](images/06_age_vs_fare.png)

## Project structure

```
Titanic-Survival-Analysis-Tableau/
├── README.md
├── LICENSE.txt
├── requirements.txt
├── .gitignore
├── data/
│   ├── raw/titanic.csv                  original data (never modified)
│   └── processed/titanic_cleaned.csv    cleaned data (891 rows, 22 columns)
├── docs/
│   ├── questions.md                     project questions (written before the analysis)
│   ├── data_dictionary.md               every column explained
│   ├── cleaning_log.md                  what was cleaned and why
│   ├── insights.md                      findings, conclusions, limitations
│   └── tableau_guide.md                 how the dashboard was built
├── notebooks/
│   ├── 01_data_cleaning.ipynb
│   ├── 02_analysis_and_charts.ipynb
│   └── 03_project_checks.ipynb
├── scripts/
│   ├── clean_data.py
│   ├── analysis.py
│   └── check_project.py
├── images/                              6 Python charts + Tableau dashboard image
└── tableau/
    ├── README.md
    └── Titanic_Survival_Dashboard.twbx  Tableau workbook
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

   - `01_data_cleaning.ipynb` creates `data/processed/titanic_cleaned.csv`
   - `02_analysis_and_charts.ipynb` shows the statistics and saves the charts to `images/`
   - `03_project_checks.ipynb` verifies the whole project

   The first cell of each notebook installs the needed libraries with `%pip install`.

3. Or run the scripts from the project root (same results as the notebooks):

   ```
   python scripts/clean_data.py
   python scripts/analysis.py
   python scripts/check_project.py
   ```

## Data cleaning in short

| Column | Missing | Action |
|---|---|---|
| Age | 177 | Filled with the median age of the passenger's title and class group; `Age_Imputed` marks these rows |
| Embarked | 2 | Filled with the most frequent port (Southampton) |
| Cabin | 687 | Too sparse; replaced by `Deck` and `Has_Cabin` |

New columns: `Title`, `Age_Imputed`, `Age_Group`, `Pclass_Label`, `Survived_Label`, `Family_Size`, `Family_Group`, `Is_Alone`, `Has_Cabin`, `Deck`, `Embarked_Port`. Details: [cleaning log](docs/cleaning_log.md) and [data dictionary](docs/data_dictionary.md).

## Project checks

`scripts/check_project.py` (also run in notebook 03) checks that the files exist, the data is clean, every number quoted in this README and in the insights file matches the data, the notebooks have no error outputs, and all Markdown links and images point to real files.

## Documents

- [Project questions](docs/questions.md)
- [Data dictionary](docs/data_dictionary.md)
- [Cleaning log](docs/cleaning_log.md)
- [Insights and conclusions](docs/insights.md)
- [Tableau guide](docs/tableau_guide.md)

## Limitations

- The data is a sample of 891 passengers, not the full passenger and crew list.
- 177 ages (19.9%) were estimated, so age-group results are approximate.
- The data shows patterns, not causes: class, sex, age and fare are linked to each other.
- 15 passengers have Fare = 0; they were kept because the reason is unknown.

## Tools

Python (pandas, NumPy, matplotlib), Jupyter, Tableau Public.

## Author
Uzma Ejaz — [GitHub](https://github.com/)

## License

Released under the MIT License, see [LICENSE.txt](LICENSE.txt).
