# Data Dictionary

## Raw file: `data/raw/titanic.csv` (891 rows, 12 columns)

| Column | Description |
|---|---|
| PassengerId | Unique passenger number |
| Survived | 0 = did not survive, 1 = survived |
| Pclass | Ticket class: 1 = upper, 2 = middle, 3 = lower |
| Name | Passenger name (includes title such as Mr, Mrs) |
| Sex | male / female |
| Age | Age in years (fractions for infants; 177 missing) |
| SibSp | Number of siblings or spouses aboard |
| Parch | Number of parents or children aboard |
| Ticket | Ticket number |
| Fare | Ticket price paid |
| Cabin | Cabin number (687 missing) |
| Embarked | Port: C = Cherbourg, Q = Queenstown, S = Southampton (2 missing) |

## Cleaned file: `data/processed/titanic_cleaned.csv` (891 rows, 22 columns, 0 missing)

| Column | Description |
|---|---|
| PassengerId | Unique passenger number |
| Name | Passenger name |
| Title | Mr, Mrs, Miss, Master, Other (extracted from Name) |
| Sex | Male / Female |
| Age | Age in years (missing values filled, see `Age_Imputed`) |
| Age_Imputed | 1 = age was missing and filled, 0 = original age |
| Age_Group | Child (0-12), Teen (13-17), Adult (18-59), Senior (60+) |
| Pclass | 1, 2, 3 |
| Pclass_Label | 1st Class, 2nd Class, 3rd Class |
| Survived | 0 / 1 |
| Survived_Label | Did not survive / Survived |
| SibSp | Siblings or spouses aboard |
| Parch | Parents or children aboard |
| Family_Size | SibSp + Parch + 1 (the passenger) |
| Family_Group | Alone, Small (2-4), Large (5+) |
| Is_Alone | 1 = traveling alone |
| Ticket | Ticket number |
| Fare | Ticket price paid |
| Has_Cabin | 1 = cabin recorded in raw data |
| Deck | Cabin deck letter, or Unknown |
| Embarked | C / Q / S |
| Embarked_Port | Cherbourg / Queenstown / Southampton |
