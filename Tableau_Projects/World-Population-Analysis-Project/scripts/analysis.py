"""Compute world population statistics and save 7 charts to images/.

Run from the project root:  python scripts/analysis.py
"""
from pathlib import Path
import json
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.collections import PolyCollection
from matplotlib.colors import LinearSegmentedColormap, Normalize
from matplotlib.cm import ScalarMappable

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "processed" / "world_population_cleaned.csv", keep_default_na=False)
IMG = ROOT / "images"
IMG.mkdir(exist_ok=True)

BLUE, ORANGE, TEAL, GREY = "#4E79A7", "#F28E2B", "#59A14F", "#9AA0A6"
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False})

# Chart 1: Global Population Growth (1970 - 2022)
years = ["1970", "1980", "1990", "2000", "2010", "2015", "2020", "2022"]
years_num = [int(y) for y in years]  # numeric x-axis so uneven gaps (2015, 2020, 2022) are spaced correctly


def round_half_up(x):
    """Round like a human (18,234.5 -> 18,235); Python's round() rounds half to even."""
    return int(x + 0.5)


def fix_crowded_ticks(ax):
    """2020 and 2022 are only 2 years apart: nudge their tick labels apart."""
    for lab in ax.get_xticklabels():
        if lab.get_text() == "2020":
            lab.set_ha("right")
        elif lab.get_text() == "2022":
            lab.set_ha("left")


totals_b = [round(df[y].sum() / 1e6, 2) for y in years]

fig, ax = plt.subplots(figsize=(7.5, 4.2))
ax.plot(years_num, totals_b, marker="o", color=BLUE, lw=2.5, markersize=7)
ax.fill_between(years_num, totals_b, color=BLUE, alpha=0.12)
for x_i, y_val in zip(years_num, totals_b):
    ha = "right" if x_i == 2020 else "left" if x_i == 2022 else "center"
    ax.text(x_i, y_val + 0.22, f"{y_val:.2f}B", ha=ha, fontsize=9.5)
ax.set_ylim(0, 9.2)
ax.set_xticks([y for y in years_num if y != 2015])  # 2015 tick dropped (crowding); its marker is still plotted
ax.set_xlim(1966, 2026)
fix_crowded_ticks(ax)
ax.set_ylabel("Total World Population (Billions)")
ax.set_title("Global population growth (1970 - 2022)", loc="left", fontweight="bold")
fig.tight_layout()
fig.savefig(IMG / "01_global_population_trend.png", dpi=150)
plt.close(fig)

# Chart 2: Top 10 Most Populous Countries (2022)
top10 = df.sort_values("2022", ascending=False).head(10).iloc[::-1]
fig, ax = plt.subplots(figsize=(7.8, 4.5))
colors_top10 = [ORANGE if c in ["China", "India"] else BLUE for c in top10["Name"]]
bars = ax.barh(top10["Name"], top10["2022"] / 1000, color=colors_top10)
for b, (_, row) in zip(bars, top10.iterrows()):
    val_m = row["2022"] / 1000
    ax.text(val_m + 20, b.get_y() + b.get_height() / 2, f"{val_m:,.1f}M ({row['World_Pop_Pct']:.2f}%)", va="center", fontsize=9)
ax.set_xlim(0, 1850)
ax.set_xlabel("2022 Population (Millions)")
ax.set_title("Top 10 most populous countries (2022)", loc="left", fontweight="bold")
fig.tight_layout()
fig.savefig(IMG / "02_top_10_countries_2022.png", dpi=150)
plt.close(fig)

# Chart 3: China vs India Historical Trajectory (1970 - 2022)
fig, ax = plt.subplots(figsize=(7.5, 4.2))
for country, col in [("China", ORANGE), ("India", BLUE)]:
    row = df[df["Name"] == country].iloc[0]
    vals_m = [row[y] / 1000 for y in years]
    ax.plot(years_num, vals_m, marker="o", lw=2.3, color=col, label=country)
    ax.text(years_num[0], vals_m[0] + 35, f"{vals_m[0]:.0f}M", color=col, fontsize=9, ha="center")
    # end labels: China above its line, India below, so the two never overlap
    dy = 45 if country == "China" else -85
    ax.text(years_num[-1], vals_m[-1] + dy, f"{vals_m[-1]:.0f}M", color=col, fontsize=9, ha="center")
ax.set_ylim(400, 1600)
ax.set_xticks([y for y in years_num if y != 2015])  # 2015 tick dropped (crowding); its marker is still plotted
ax.set_xlim(1966, 2026)
fix_crowded_ticks(ax)
ax.set_ylabel("Population (Millions)")
ax.set_title("China vs India population growth (1970 - 2022)", loc="left", fontweight="bold")
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(IMG / "03_china_vs_india_trend.png", dpi=150)
plt.close(fig)

# Chart 4: Countries by Population Size Tier
tier_order = ["Under 1M", "1M - 10M", "10M - 50M", "50M - 100M", "100M+"]
tier_counts = df["Population_Tier"].value_counts().reindex(tier_order)
fig, ax = plt.subplots(figsize=(7.2, 4.2))
bars = ax.bar(tier_counts.index, tier_counts.values, color=BLUE)
for b, v in zip(bars, tier_counts.values):
    ax.text(b.get_x() + b.get_width() / 2, v + 1.8, str(v), ha="center", fontsize=10)
ax.set_ylim(0, 105)
ax.set_ylabel("Number of Countries / Territories")
ax.set_title("Distribution of countries by 2022 population tier", loc="left", fontweight="bold")
fig.tight_layout()
fig.savefig(IMG / "04_population_tiers.png", dpi=150)
plt.close(fig)

# Chart 5: Top 10 Highest Population Density Territories
top_dens = df.sort_values("Density (per km²)", ascending=False).head(10).iloc[::-1]
fig, ax = plt.subplots(figsize=(7.8, 4.5))
bars = ax.barh(top_dens["Name"], top_dens["Density (per km²)"], color=TEAL)
for b, v in zip(bars, top_dens["Density (per km²)"]):
    ax.text(v + 400, b.get_y() + b.get_height() / 2, f"{round_half_up(v):,}/km²", va="center", fontsize=9)
ax.set_xlim(0, 27500)
ax.set_xlabel("Population Density (people per km²)")
ax.set_title("Top 10 most densely populated countries/territories", loc="left", fontweight="bold")
fig.tight_layout()
fig.savefig(IMG / "05_top_10_density.png", dpi=150)
plt.close(fig)

# Chart 6: Land Area vs 2022 Population (Log Scale Scatter)
fig, ax = plt.subplots(figsize=(7.8, 4.6))
status_colors = {
    "Shrinking (<1.00)": ORANGE,
    "Stable (1.00)": GREY,
    "Moderate (1.01-1.02)": BLUE,
    "Rapid (1.03+)": TEAL,
}
for st, col in status_colors.items():
    sub = df[df["Growth_Status"] == st]
    ax.scatter(sub["Area (km²)"], sub["2022"] / 1000, s=28, alpha=0.75, color=col, label=st, edgecolor="none")
for name in ["China", "India", "United States", "Russia", "Bangladesh"]:
    r = df[df["Name"] == name].iloc[0]
    off = (-6, -12) if name == "Bangladesh" else (4, 3)
    ax.annotate(name, (r["Area (km²)"], r["2022"] / 1000), fontsize=8.5, xytext=off, textcoords="offset points",
                ha="right" if name == "Bangladesh" else "left")
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("Area (km², log scale)")
ax.set_ylabel("2022 Population (Millions, log scale)")
ax.set_title("Area vs 2022 population by growth status", loc="left", fontweight="bold")
ax.legend(frameon=False, fontsize=9, loc="upper left")
fig.tight_layout()
fig.savefig(IMG / "06_area_vs_population.png", dpi=150)
plt.close(fig)

# Chart 7: World Map - population by country (2022), same colours as the Tableau map
def mercator_y(lat):
    return math.degrees(math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)))


def ring_xy(ring):
    """Unwrap longitudes so a polygon that crosses the 180 degree line (Russia, Fiji) is not drawn as a stripe."""
    pts, prev = [], None
    for lon, lat in ring:
        if prev is not None:
            while lon - prev > 180:
                lon -= 360
            while lon - prev < -180:
                lon += 360
        prev = lon
        pts.append((lon, mercator_y(max(min(lat, 84), -84))))
    return pts


MAP_CMAP = LinearSegmentedColormap.from_list(
    "tableau_blue_teal",
    ["#c9e9e0", "#aadad5", "#97d0d1", "#85c6cd", "#73bbc7", "#60b0c2",
     "#4ca4bc", "#4298b4", "#3d8cab", "#3c80a3", "#38739b", "#376891"])
pop_m = dict(zip(df["CCA3"], df["2022"] / 1000))  # the CCA3 column holds 2-letter country codes
vmax = max(pop_m.values())
norm = Normalize(vmin=0, vmax=vmax)
with open(ROOT / "data" / "geo" / "world_countries.geojson", encoding="utf-8") as fh:
    geo = json.load(fh)
polys, face = [], []
for feat in geo["features"]:
    code = feat["properties"]["code"]
    geom = feat["geometry"]
    parts = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    colour = MAP_CMAP(norm(pop_m[code])) if code in pop_m else (1, 1, 1, 1)  # no data = white
    for part in parts:
        xy = ring_xy(part[0])  # outer ring only (holes such as Lesotho are tiny)
        for shift in (-360, 0, 360):  # redraw the wrapped copy so the map edges stay filled
            polys.append([(x + shift, y) for x, y in xy])
            face.append(colour)
# Visible area = the view of the Tableau "World Map" sheet: longitude -120 to 245.5 (as saved in the workbook) and
# about -56 to 80 degrees latitude (the sheet's pane is a little taller than the saved range). So the Python map and
# the Tableau map show the same part of the world, including Alaska repeating on the right edge.
X_MIN, X_MAX = -120.0, 245.5
Y_MIN, Y_MAX = -67.4, 139.3  # Mercator units (degrees), same unit as mercator_y()
fig, ax = plt.subplots(figsize=(9.6, 5.9))
ax.add_collection(PolyCollection(polys, facecolors=face, edgecolors="#6b6b6b", linewidths=0.5, alpha=0.9))
# faint names for the big countries, like the base-map labels in the Tableau map
for name, lon, lat in [("Canada", -100, 60), ("United States", -98, 39), ("Brazil", -52, -10), ("Argentina", -65, -36),
                       ("Algeria", 3, 28), ("Egypt", 30, 26.5), ("Russia", 95, 62), ("China", 103, 35),
                       ("India", 79, 22), ("Iran", 54, 32.5), ("Turkey", 35, 39), ("South Africa", 25, -29),
                       ("Australia", 134, -25)]:
    ax.text(lon, mercator_y(lat), name, fontsize=6, color="#e3edf2" if name in ("China", "India") else "#5b7c86",
            alpha=0.9, ha="center", va="center")  # light text on the two dark countries
ax.set_xlim(X_MIN, X_MAX)
ax.set_ylim(Y_MIN, Y_MAX)
ax.set_aspect("equal")
ax.axis("off")
ax.set_title("World population by country (2022)", loc="left", fontweight="bold")
cax = fig.add_axes([0.81, 0.11, 0.15, 0.025])  # open Pacific, bottom right (clear of New Zealand)
cb = fig.colorbar(ScalarMappable(norm=norm, cmap=MAP_CMAP), cax=cax, orientation="horizontal")
cb.set_ticks([0, 500, 1000, 1500])
cb.ax.tick_params(labelsize=8)
cb.outline.set_visible(False)
cb.set_label("2022 Population (Millions)", fontsize=8.5)
fig.subplots_adjust(left=0.02, right=0.98, top=0.94, bottom=0.01)
fig.savefig(IMG / "07_world_map.png", dpi=150)
plt.close(fig)

# Print summary metrics
print("Total 1970 (B):", totals_b[0], "Total 2022 (B):", totals_b[-1])
print("Pct increase 1970-2022:", round((df["2022"].sum() - df["1970"].sum()) / df["1970"].sum() * 100, 1))
print("Top 2 share (%):", round(df.sort_values("2022", ascending=False).head(2)["World_Pop_Pct"].sum(), 2))
print("Top 10 share (%):", round(df.sort_values("2022", ascending=False).head(10)["World_Pop_Pct"].sum(), 2))
print("100M+ countries:", int((df["2022"] >= 100000).sum()))
print("Top density:", [(n, round_half_up(v)) for n, v in top_dens[["Name", "Density (per km²)"]].iloc[::-1].head(3).values])
print("Tier counts:", tier_counts.to_dict())
print("Growth status counts:", df["Growth_Status"].value_counts().to_dict())
