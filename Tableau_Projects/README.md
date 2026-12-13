# Titanic Survival Analysis (Tableau + Python)

End-to-end data analysis of the Titanic passenger dataset: questions, data cleaning, exploratory analysis, charts, a Tableau dashboard, and written insights.

**Question:** Which passengers were most likely to survive, and what does this tell us about safety planning?

## Key Findings
- Overall survival rate: **38.4%** (342 of 891 passengers)
- Women **74.2%** vs men **18.9%**
- 1st class **63.0%**, 2nd class **47.3%**, 3rd class **24.2%**
- 1st-class women **96.8%**, 3rd-class women **50.0%**
- Children (0-12) **57.5%** vs adults **36.4%**
- Small families (2-4) **57.9%**, alone **30.4%**, large families (5+) **16.1%**

Full discussion: [docs/insights.md](docs/insights.md)

## Charts
![Tableau Dashboard](images/tableau_dashboard.png)
![Survival by sex](images/01_survival_by_sex.png)
![Survival by class](images/02_survival_by_class.png)
![Survival by class and sex](images/03_survival_by_class_and_sex.png)
![Survival by age group](images/04_survival_by_age_group.png)
![Survival by family group](images/05_survival_by_family_group.png)
![Age vs fare](images/06_age_vs_fare.png)

## Workflow
1. **Questions first** → [docs/questions.md](docs/questions.md)
2. **Collect data** → `data/raw/titanic.csv` (never modified)
3. **Understand data** → [docs/data_dictionary.md](docs/data_dictionary.md)
4. **Clean data** → `scripts/clean_data.py`, results in [docs/cleaning_log.md](docs/cleaning_log.md)
5. **Analyze** → `scripts/analysis.py` (survival rates and charts)
6. **Visualize in Tableau** → [docs/tableau_guide.md](docs/tableau_guide.md)
7. **Insights and decisions** → [docs/insights.md](docs/insights.md)

## Data Cleaning Summary
| Problem | Fix |
|---|---|
| Age missing (177) | Median by Title + Class; flag column `Age_Imputed` |
| Embarked missing (2) | Most frequent port (Southampton) |
| Cabin missing (687) | Replaced by `Deck` and `Has_Cabin` |
| Duplicates | None found |

New columns: `Title`, `Age_Imputed`, `Age_Group`, `Family_Size`, `Family_Group`, `Is_Alone`, `Survived_Label`, `Pclass_Label`, `Has_Cabin`, `Deck`, `Embarked_Port`.

## Project Structure
```
├── data/
│   ├── raw/titanic.csv
│   └── processed/titanic_cleaned.csv
├── scripts/
│   ├── clean_data.py
│   ├── analysis.py
│   └── check_project.py
├── docs/
│   ├── questions.md
│   ├── data_dictionary.md
│   ├── cleaning_log.md
│   ├── insights.md
│   └── tableau_guide.md
├── images/
├── tableau/
├── requirements.txt
├── README.md
└── LICENSE.txt
```

## How to Run
```bash
pip install -r requirements.txt
python scripts/clean_data.py
python scripts/analysis.py
python scripts/check_project.py
```

## Tools
Python (pandas, matplotlib), Tableau Public

## Author
Uzma Ejaz — [GitHub](https://github.com/uasamsh)

## License
Copyright (c) 2026 Uzma Ejaz. All Rights Reserved.