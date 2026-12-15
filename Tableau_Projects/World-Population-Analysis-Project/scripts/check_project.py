"""Verify the World Population project: files exist, data is clean,
README and insights numbers match the data, and all Markdown links exist.

Run from the project root:  python scripts/check_project.py
"""
import json
import re
import sys
import zipfile
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
errors = []


def check(cond, msg):
    print(("PASS  " if cond else "FAIL  ") + msg)
    if not cond:
        errors.append(msg)


raw = pd.read_csv(ROOT / "data/raw/World_Population_Live_Dataset.csv", keep_default_na=False, na_values=[""])
df = pd.read_csv(ROOT / "data/processed/world_population_cleaned.csv", keep_default_na=False, na_values=[""])

check(raw.shape == (234, 15), "raw data is 234 x 15")
check(df.shape == (234, 24), "cleaned data is 234 x 24")
check(int(df.isna().sum().sum()) == 0, "cleaned data has 0 missing values")
check(df["CCA3"].is_unique, "CCA3 country codes are unique")
check(df["Name"].is_unique, "Country names are unique")
check("NA" in set(df["CCA3"]), "Namibia code 'NA' preserved")
check((raw["2022"].values == df["2022"].values).all(), "2022 population unchanged")
check((raw["1970"].values == df["1970"].values).all(), "1970 population unchanged")

readme = (ROOT / "README.md").read_text(encoding="utf-8")
insights = (ROOT / "docs/insights.md").read_text(encoding="utf-8")

tot_2022_b = f"{df['2022'].sum() / 1e6:.2f}"
tot_1970_b = f"{df['1970'].sum() / 1e6:.2f}"
pct_growth = f"{(df['2022'].sum() - df['1970'].sum()) / df['1970'].sum() * 100:.1f}"
top2_share = f"{df.sort_values('2022', ascending=False).head(2)['World_Pop_Pct'].sum():.2f}"
top10_share = f"{df.sort_values('2022', ascending=False).head(10)['World_Pop_Pct'].sum():.2f}"
count_100m = str(int((df["2022"] >= 100000).sum()))
shrinking_n = str(int((df["GrowthRate"] < 1).sum()))

for val, label in [
    (tot_2022_b, "2022 total (7.97B)"),
    (tot_1970_b, "1970 total (3.69B)"),
    (pct_growth, "1970-2022 growth (115.8%)"),
    (top2_share, "Top 2 share (35.65%)"),
    (top10_share, "Top 10 share (57.30%)"),
    (count_100m, "100M+ countries count (14)"),
    (shrinking_n, "Shrinking countries count (15)"),
]:
    check(val in readme and val in insights, f"{label} matches README & insights")

# Check relative links and images
for md in [ROOT / "README.md", *(ROOT / "docs").glob("*.md"), ROOT / "tableau/README.md"]:
    for target in re.findall(r"\]\(([^)#]+)\)", md.read_text(encoding="utf-8")):
        if target.startswith("http"):
            continue
        check((md.parent / target).resolve().exists(), f"link in {md.relative_to(ROOT)} -> {target}")

for n in ["01_global_population_trend", "02_top_10_countries_2022", "03_china_vs_india_trend",
          "04_population_tiers", "05_top_10_density", "06_area_vs_population", "07_world_map"]:
    check((ROOT / "images" / f"{n}.png").exists(), f"images/{n}.png exists")

for f in [
    "data/geo/world_countries.geojson",
    "LICENSE.txt",
    "requirements.txt",
    ".gitignore",
    "tableau/README.md",
    "tableau/World_population_Data.twbx",
]:
    check((ROOT / f).exists(), f"{f} exists")

# More numbers quoted in the README / insights must match the data
top2 = df.sort_values("2022", ascending=False).head(2)
for val, txt, where in [
    (f"{top2.iloc[0]['World_Pop_Pct']:.2f}", "China share 17.88%", readme),
    (f"{top2.iloc[1]['World_Pop_Pct']:.2f}", "India share 17.77%", readme),
]:
    check(val in where, f"{txt} matches data and README")
dens = df.sort_values("Density (per km²)", ascending=False).iloc[0]
check(dens["Name"] == "Macau" and f"{int(dens['Density (per km²)'] + 0.5):,}" in readme, "Macau density in README matches data")
tiers = df["Population_Tier"].value_counts()
check(int(tiers["Under 1M"]) == 74 and "74 territories" in readme and "74" in insights, "74 territories under 1 million")
ch, ind = (df[df["Name"] == n].iloc[0] for n in ("China", "India"))
check(f"{(ch['2022'] / ch['1970'] - 1) * 100:.1f}" in readme and f"{(ind['2022'] / ind['1970'] - 1) * 100:.1f}" in readme, "China/India growth in README matches data")
check(df["Population_Tier"].isin(["Under 1M", "1M - 10M", "10M - 50M", "50M - 100M", "100M+"]).all(), "Population_Tier values valid")
check(df["Growth_Status"].isin(["Shrinking (<1.00)", "Stable (1.00)", "Moderate (1.01-1.02)", "Rapid (1.03+)"]).all(), "Growth_Status values valid")
check(df["Density_Category"].isin(["Low (<50)", "Moderate (50-150)", "High (150-500)", "Very High (500+)"]).all(), "Density_Category values valid")

# GeoJSON is valid and every dataset code (except 8 tiny territories) has a shape
geo = json.loads((ROOT / "data/geo/world_countries.geojson").read_text(encoding="utf-8"))
codes = {f["properties"].get("code") for f in geo["features"]}
check(geo["type"] == "FeatureCollection" and len(geo["features"]) == 240, "GeoJSON is a valid FeatureCollection with 240 shapes")
check(len(set(df["CCA3"]) - codes) == 8, "8 territories have no map shape (documented)")

# Images shown in the README
for n in ["01_global_population_trend", "02_top_10_countries_2022", "03_china_vs_india_trend",
          "04_population_tiers", "05_top_10_density", "06_area_vs_population", "07_world_map"]:
    check(f"images/{n}.png" in readme, f"README shows images/{n}.png")
check("![World Population Dashboard](images/08_world_population_dashboard.png)" in readme, "README shows the Tableau dashboard image")
check((ROOT / "images/08_world_population_dashboard.png").exists(), "images/08_world_population_dashboard.png exists")

# Notebooks exist and have no error outputs
for nbname in ["01_data_cleaning", "02_analysis_and_charts", "03_project_checks"]:
    nbpath = ROOT / "notebooks" / f"{nbname}.ipynb"
    check(nbpath.exists(), f"notebook {nbname}.ipynb exists")
    if nbpath.exists():
        nb = json.loads(nbpath.read_text(encoding="utf-8"))
        bad = [o for c in nb["cells"] if c["cell_type"] == "code" for o in c.get("outputs", []) if o.get("output_type") == "error"]
        check(not bad, f"notebook {nbname}.ipynb has no error outputs")

# Tableau workbook is a valid package with the 7 sheets
twbx = ROOT / "tableau/World_population_Data.twbx"
if twbx.exists():
    z = zipfile.ZipFile(twbx)
    twb = z.read([n for n in z.namelist() if n.endswith(".twb")][0]).decode("utf-8")
    names = re.findall(r"<worksheet name='([^']*)'", twb)
    check(z.testzip() is None, "twbx zip is valid")
    check(names == ["Area vs Population", "China vs India", "Global Trend", "Population Tiers", "Top 10 Countries", "Top 10 Density", "World Map"],
          "twbx has the 7 expected sheets")
    dash = re.findall(r"<dashboard [^>]*name='([^']*)'", twb)
    check(dash == ["World Population Dashboard"], "twbx has the World Population Dashboard")
    if dash:
        dsec = twb[twb.index("<dashboards>"):twb.index("</dashboards>")]
        zones = re.findall(r"<zone [^>]*name='([^']*)'", dsec)
        check(sorted(zones) == sorted(["World Map", "Global Trend", "Top 10 Countries", "China vs India", "Top 10 Density", "Population Tiers"]),
              "dashboard shows the 6 expected sheets")
        check("<size maxheight='800' maxwidth='1200' minheight='800' minwidth='1200' sizing-mode='fixed' />" in dsec, "dashboard size is 1200 x 800")
        check("enable-sort-zone-taborder" not in twb, "dashboard has no unsupported attribute (file opens in Tableau)")
        kpis = [f"{df['2022'].sum() / 1e6:.2f}B", f"+{(df['2022'].sum() - df['1970'].sum()) / df['1970'].sum() * 100:.1f}%",
                f"{df.sort_values('2022', ascending=False).head(2)['World_Pop_Pct'].sum():.2f}%",
                f"{df.sort_values('2022', ascending=False).head(10)['World_Pop_Pct'].sum():.2f}%", f"{len(df)} Countries"]
        check(all(k in dsec for k in kpis), "dashboard KPI numbers match the data")

print("\nALL CHECKS PASSED" if not errors else f"\n{len(errors)} CHECK(S) FAILED")
sys.exit(1 if errors else 0)
