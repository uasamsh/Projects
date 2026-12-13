"""Compute survival statistics and save charts to images/.

Run from the project root:  python scripts/analysis.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "processed" / "titanic_cleaned.csv")
IMG = ROOT / "images"
IMG.mkdir(exist_ok=True)

BLUE, ORANGE, GREY = "#4E79A7", "#F28E2B", "#9AA0A6"
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})


def rate(by):
    return (df.groupby(by)["Survived"].mean() * 100).round(1)


def bar(series, title, fname, colors=None, order=None):
    s = series.reindex(order) if order else series
    fig, ax = plt.subplots(figsize=(7, 4.2))
    bars = ax.bar(s.index.astype(str), s.values, color=colors or BLUE)
    ax.axhline(df["Survived"].mean() * 100, color=GREY, ls="--", lw=1)
    ax.text(len(s) - 0.5, df["Survived"].mean() * 100 + 1.5, "overall 38.4%", color=GREY, ha="right", fontsize=9)
    for b, v in zip(bars, s.values):
        ax.text(b.get_x() + b.get_width() / 2, v + 1.5, f"{v:.1f}%", ha="center", fontsize=10)
    ax.set_ylim(0, 100)
    ax.set_ylabel("Survival rate (%)")
    ax.set_title(title, loc="left", fontweight="bold")
    fig.tight_layout()
    fig.savefig(IMG / fname, dpi=150)
    plt.close(fig)


overall = round(df["Survived"].mean() * 100, 1)
by_sex = rate("Sex")
by_class = rate("Pclass_Label")
by_age = rate("Age_Group")
by_family = rate("Family_Group")
by_port = rate("Embarked_Port")

bar(by_sex, "Survival rate by sex", "01_survival_by_sex.png", [ORANGE, BLUE], ["Female", "Male"])
bar(by_class, "Survival rate by passenger class", "02_survival_by_class.png", order=["1st Class", "2nd Class", "3rd Class"])
bar(by_age, "Survival rate by age group", "04_survival_by_age_group.png",
    order=["Child (0-12)", "Teen (13-17)", "Adult (18-59)", "Senior (60+)"])
bar(by_family, "Survival rate by family group", "05_survival_by_family_group.png",
    order=["Alone", "Small (2-4)", "Large (5+)"])

# Sex x Class grouped bars
sc = (df.groupby(["Pclass_Label", "Sex"])["Survived"].mean().unstack() * 100).round(1)
fig, ax = plt.subplots(figsize=(7, 4.2))
x = range(3)
w = 0.38
for i, (sex, col) in enumerate([("Female", ORANGE), ("Male", BLUE)]):
    vals = sc[sex].values
    bs = ax.bar([k + (i - 0.5) * w for k in x], vals, w, label=sex, color=col)
    for b, v in zip(bs, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 1.5, f"{v:.1f}%", ha="center", fontsize=9)
ax.set_xticks(list(x))
ax.set_xticklabels(sc.index)
ax.set_ylim(0, 105)
ax.set_ylabel("Survival rate (%)")
ax.set_title("Survival rate by class and sex", loc="left", fontweight="bold")
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(IMG / "03_survival_by_class_and_sex.png", dpi=150)
plt.close(fig)

# Age vs Fare scatter (circle marks)
fig, ax = plt.subplots(figsize=(8, 4.8))
real = df[df["Age_Imputed"] == 0]
for sex, col in [("Female", ORANGE), ("Male", BLUE)]:
    d = real[real["Sex"] == sex]
    ax.scatter(d["Age"], d["Fare"], s=22, alpha=0.6, color=col, label=sex, edgecolor="none")
ax.set_xlabel("Age")
ax.set_ylabel("Fare")
ax.set_title("Age vs fare (passengers with known age)", loc="left", fontweight="bold")
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(IMG / "06_age_vs_fare.png", dpi=150)
plt.close(fig)

# Print stats used in README / insights
print("overall", overall, int(df.Survived.sum()), len(df))
for name, s in [("sex", by_sex), ("class", by_class), ("age", by_age), ("family", by_family), ("port", by_port)]:
    print(name, s.to_dict())
print("class x sex\n", sc)
print("counts age", df["Age_Group"].value_counts().to_dict())
print("counts family", df["Family_Group"].value_counts().to_dict())
print("median fare by survived", df.groupby("Survived")["Fare"].median().round(2).to_dict())
print("mean fare by class", df.groupby("Pclass")["Fare"].mean().round(2).to_dict())
print("imputed", int(df.Age_Imputed.sum()), "title counts", df.Title.value_counts().to_dict())
print("family size survival", (df.groupby("Family_Size")["Survived"].agg(["mean", "count"])).round(3).to_dict())
