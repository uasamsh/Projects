"""Compute survival statistics and save charts to images/.

The charts are drawn in the same style as the Tableau dashboard
(Female = blue, Male = orange, same titles, order and labels).

Run from the project root:  python scripts/analysis.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import PercentFormatter

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "processed" / "titanic_cleaned.csv")
IMG = ROOT / "images"
IMG.mkdir(exist_ok=True)

BLUE, ORANGE = "#4E79A7", "#F28E2B"
GRID, TEXT = "#E6E6E6", "#555555"
SEX_COLORS = {"Female": BLUE, "Male": ORANGE}

plt.rcParams.update(
    {
        "font.size": 11,
        "axes.edgecolor": GRID,
        "axes.labelcolor": "#333333",
        "xtick.color": TEXT,
        "ytick.color": TEXT,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
    }
)


def style(ax, title, xlabel=None):
    ax.set_title(title, loc="left", fontsize=16, pad=14, color="#222222")
    ax.set_ylabel("Survival Rate")
    if xlabel:
        ax.set_xlabel(xlabel)
    ax.yaxis.set_major_formatter(PercentFormatter(1.0, decimals=1))
    ax.grid(axis="y", color=GRID, linewidth=1)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)


def rate(by):
    return df.groupby(by)["Survived"].mean()


def single_bar(series, title, xlabel, fname, order, colors=None):
    s = series.reindex(order)
    fig, ax = plt.subplots(figsize=(8, 4.8))
    bars = ax.bar(s.index, s.values, width=0.7, color=colors or BLUE)
    for b, v in zip(bars, s.values):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.012, f"{v:.1%}", ha="center", fontsize=11)
    ax.set_ylim(0, s.max() * 1.15)
    style(ax, title, xlabel)
    fig.tight_layout()
    fig.savefig(IMG / fname, dpi=150)
    plt.close(fig)


by_sex = rate("Sex")
by_class = rate("Pclass_Label")
by_age = rate("Age_Group")
by_family = rate("Family_Group")
by_port = rate("Embarked_Port")

single_bar(by_sex, "Survival by Sex", "Sex", "01_survival_by_sex.png",
           ["Female", "Male"], [BLUE, ORANGE])
single_bar(by_class, "Survival by Class", "Pclass Label", "02_survival_by_class.png",
           ["1st Class", "2nd Class", "3rd Class"])
single_bar(by_age, "Survival by Age Group", "Age Group", "04_survival_by_age_group.png",
           ["Child (0-12)", "Teen (13-17)", "Adult (18-59)", "Senior (60+)"])
single_bar(by_family, "Survival by Family", "Family Group", "05_survival_by_family_group.png",
           ["Alone", "Small (2-4)", "Large (5+)"])

# Class and Sex (grouped bars, Female first)
sc = df.groupby(["Pclass_Label", "Sex"])["Survived"].mean().unstack()
fig, ax = plt.subplots(figsize=(8, 4.8))
w = 0.38
for i, sex in enumerate(["Female", "Male"]):
    vals = sc[sex].values
    bars = ax.bar([k + (i - 0.5) * w for k in range(3)], vals, w, color=SEX_COLORS[sex], label=sex)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.012, f"{v:.1%}", ha="center", fontsize=10)
ax.set_xticks(range(3))
ax.set_xticklabels(sc.index)
ax.set_ylim(0, 1.15)
style(ax, "Class and Sex", "Pclass Label")
leg = ax.legend(title="Sex", frameon=False, loc="upper right")
fig.tight_layout()
fig.savefig(IMG / "03_survival_by_class_and_sex.png", dpi=150)
plt.close(fig)

# Age vs Fare (all 891 passengers, like the Tableau scatter plot).
# Tableau draws Female (blue) on top of Male (orange), so Male is drawn first here
# and the legend is reversed back to "Female, Male".
fig, ax = plt.subplots(figsize=(8, 4.8))
for sex in ["Male", "Female"]:
    d = df[df["Sex"] == sex]
    ax.scatter(d["Age"], d["Fare"], s=60, color=SEX_COLORS[sex], label=sex, edgecolor="none")
ax.set(xlabel="Age", ylabel="Fare", xlim=(-3, 84), ylim=(-20, 535))
ax.set_title("Age vs Fare", loc="left", fontsize=16, pad=14, color="#222222")
ax.grid(color=GRID, linewidth=1)
ax.set_axisbelow(True)
ax.tick_params(length=0)
h, l = ax.get_legend_handles_labels()
ax.legend(h[::-1], l[::-1], title="Sex", frameon=False, loc="upper right")
fig.tight_layout()
fig.savefig(IMG / "06_age_vs_fare.png", dpi=150)
plt.close(fig)

# Print stats used in README / insights
print("overall", round(df["Survived"].mean() * 100, 1), int(df.Survived.sum()), len(df))
for name, s in [("sex", by_sex), ("class", by_class), ("age", by_age), ("family", by_family), ("port", by_port)]:
    print(name, (s * 100).round(1).to_dict())
print("class x sex\n", (sc * 100).round(1))
