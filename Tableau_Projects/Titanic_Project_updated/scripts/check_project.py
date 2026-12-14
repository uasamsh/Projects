"""Verify the project: files exist, data is clean, README numbers match the data,
and all relative links in the Markdown files point to real files.

Run from the project root:  python scripts/check_project.py
"""
import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
errors = []


def check(cond, msg):
    print(("PASS  " if cond else "FAIL  ") + msg)
    if not cond:
        errors.append(msg)


raw = pd.read_csv(ROOT / "data/raw/titanic.csv", keep_default_na=False, na_values=[""])
df = pd.read_csv(ROOT / "data/processed/titanic_cleaned.csv")

check(raw.shape == (891, 12), "raw data is 891 x 12")
check(df.shape == (891, 22), "cleaned data is 891 x 22")
check(int(df.isna().sum().sum()) == 0, "cleaned data has 0 missing values")
check(df["PassengerId"].is_unique, "PassengerId is unique")
check(set(raw["PassengerId"]) == set(df["PassengerId"]), "same passengers in raw and cleaned")
check(int(df["Age_Imputed"].sum()) == int(raw["Age"].isna().sum()), "imputed ages = raw missing ages")
known = raw["Age"].notna()
check((raw.loc[known, "Age"].values == df.loc[known.values, "Age"].values).all(), "original ages unchanged")
check((raw["Survived"].values == df["Survived"].values).all(), "Survived unchanged")
check(df["Age_Group"].isin(["Child (0-12)", "Teen (13-17)", "Adult (18-59)", "Senior (60+)"]).all(), "Age_Group values valid")
check((df["Family_Size"] == raw["SibSp"] + raw["Parch"] + 1).all(), "Family_Size correct")

readme = (ROOT / "README.md").read_text(encoding="utf-8")
insights = (ROOT / "docs/insights.md").read_text(encoding="utf-8")
text = readme + insights


expected = {
    "overall": df["Survived"].mean() * 100,
}
for col in ["Sex", "Pclass_Label", "Age_Group", "Family_Group", "Embarked_Port"]:
    for k, v in (df.groupby(col)["Survived"].mean() * 100).items():
        expected[f"{col}:{k}"] = v
for (c, s), v in (df.groupby(["Pclass_Label", "Sex"])["Survived"].mean() * 100).items():
    expected[f"{c}/{s}"] = v

# Numbers quoted in the README must exist in the data
quoted = {
    "38.4": expected["overall"],
    "74.2": expected["Sex:Female"], "18.9": expected["Sex:Male"],
    "63.0": expected["Pclass_Label:1st Class"], "47.3": expected["Pclass_Label:2nd Class"],
    "24.2": expected["Pclass_Label:3rd Class"],
    "96.8": expected["1st Class/Female"], "50.0": expected["3rd Class/Female"],
    "57.5": expected["Age_Group:Child (0-12)"], "36.4": expected["Age_Group:Adult (18-59)"],
    "57.9": expected["Family_Group:Small (2-4)"], "30.4": expected["Family_Group:Alone"],
    "16.1": expected["Family_Group:Large (5+)"],
}
for s, v in quoted.items():
    check(f"{v:.1f}" == s and s in readme, f"README number {s}% matches data")

more = {
    "92.1": expected["2nd Class/Female"], "36.9": expected["1st Class/Male"],
    "15.7": expected["2nd Class/Male"], "13.5": expected["3rd Class/Male"],
    "47.7": expected["Age_Group:Teen (13-17)"], "26.9": expected["Age_Group:Senior (60+)"],
    "55.4": expected["Embarked_Port:Cherbourg"], "39.0": expected["Embarked_Port:Queenstown"],
    "33.9": expected["Embarked_Port:Southampton"],
}
for s, v in more.items():
    check(f"{v:.1f}" == s and s in insights, f"insights number {s}% matches data")
med = df.groupby("Survived")["Fare"].median()
check(f"{med[1]:.2f}" in insights and f"{med[0]:.2f}" in insights, "median fares in insights match data")
check(int((df['Fare'] == 0).sum()) == 15 and "15 passengers" in insights, "zero-fare count matches")
check(round(raw['Age'].isna().mean() * 100, 1) == 19.9 and "19.9%" in insights, "missing-age percent matches")

# Relative links and images must exist
for md in [ROOT / "README.md", *(ROOT / "docs").glob("*.md"), ROOT / "tableau/README.md"]:
    for target in re.findall(r"\]\(([^)#]+)\)", md.read_text(encoding="utf-8")):
        if target.startswith("http"):
            continue
        check((md.parent / target).resolve().exists(), f"link in {md.relative_to(ROOT)} -> {target}")

import json

for nbname in ["01_data_cleaning", "02_analysis_and_charts", "03_project_checks"]:
    nbpath = ROOT / "notebooks" / f"{nbname}.ipynb"
    check(nbpath.exists(), f"notebook {nbname}.ipynb exists")
    if nbpath.exists():
        nb = json.loads(nbpath.read_text(encoding="utf-8"))
        bad = [o for c in nb["cells"] if c["cell_type"] == "code" for o in c.get("outputs", []) if o.get("output_type") == "error"]
        check(not bad, f"notebook {nbname}.ipynb has no error outputs")

for f in ["LICENSE.txt", "requirements.txt", ".gitignore", "tableau/README.md", "images/tableau_dashboard.png"]:
    check((ROOT / f).exists(), f"{f} exists")

check("![Tableau Dashboard](images/tableau_dashboard.png)" in readme, "README shows the Tableau dashboard image")
for n in range(1, 7):
    check(any(p.name.startswith(f"0{n}_") for p in (ROOT / "images").glob("*.png")), f"Python chart 0{n} exists")
    check(any(f"images/0{n}_" in line for line in readme.splitlines()), f"README shows Python chart 0{n}")

if not (ROOT / "tableau/Titanic_Survival_Dashboard.twbx").exists():
    print("WARN  tableau/Titanic_Survival_Dashboard.twbx not found - add your Tableau workbook here")

print("\nALL CHECKS PASSED" if not errors else f"\n{len(errors)} CHECK(S) FAILED")
sys.exit(1 if errors else 0)
