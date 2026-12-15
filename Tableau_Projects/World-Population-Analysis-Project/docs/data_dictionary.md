# Data Dictionary

Source file: `data/raw/World_Population_Live_Dataset.csv` (234 rows x 15 columns, one row per country/territory).
Population columns are in **thousands** of people.

## Raw columns
| Column | Type | Description |
|---|---|---|
| `CCA3` | text | 2-letter country code (e.g. `CN`, `IN`) used as ID in this file (Namibia is `NA`, so it must not be read as missing) |
| `Name` | text | Country / territory name |
| `2022`, `2020`, `2015`, `2010`, `2000`, `1990`, `1980`, `1970` | integer | Population in thousands for that year |
| `Area (km²)` | integer | Total area in square kilometres |
| `Density (per km²)` | float | Population per km² as given in the source (not recalculated) |
| `GrowthRate` | float | Growth multiplier rounded to 2 decimals (1.01 = +1% per year) |
| `World Population Percentage` | text | Share of world population, e.g. `17.88%` |
| `Rank` | integer | Rank by 2022 population (1 = largest) |

## Engineered columns (added by `scripts/clean_data.py`)
| Column | Formula / rule |
|---|---|
| `World_Pop_Pct` | `World Population Percentage` without `%`, as a number |
| `Pop_2022_Exact`, `Pop_1970_Exact` | population in thousands x 1,000 |
| `Pop_Change_1970_2022` | `2022` - `1970` (thousands) |
| `Pct_Growth_1970_2022` | (`2022` - `1970`) / `1970` x 100, 1 decimal |
| `Annual_Growth_Pct` | (`GrowthRate` - 1) x 100, 2 decimals |
| `Population_Tier` | 2022 population: Under 1M, 1M - 10M, 10M - 50M, 50M - 100M, 100M+ |
| `Density_Category` | Low (<50), Moderate (50-150), High (150-500), Very High (500+) per km² |
| `Growth_Status` | Shrinking (<1.00), Stable (1.00), Moderate (1.01-1.02), Rapid (1.03+) |

## Map shapes
`data/geo/world_countries.geojson` holds country outlines (Natural Earth 1:50m, public domain, via the `world-atlas` npm package). It is a standard GeoJSON text file (240 shapes, each with a `name` and a 2-letter `code`). The `code` matches the dataset's `CCA3` column (which actually holds 2-letter codes). Only the Python world map (`scripts/analysis.py`) reads this file; the Tableau map uses Tableau's own built-in country shapes. You can open the file in a text editor, in [geojson.io](https://geojson.io), in QGIS, or in Tableau (Connect > Spatial file).

- 5 shapes have no code (Kosovo, Somaliland, N. Cyprus, Indian Ocean Ter., Siachen Glacier) and are drawn white = no data.
- 8 shapes have a code that is not in the dataset (Aland, South Georgia, Heard and McDonald Is., British Indian Ocean Ter., Norfolk Island, Pitcairn Is., Saint Helena, French Southern Lands) and are drawn white as well.
- 8 small territories of the dataset have no shape and are not drawn on the Python map: Reunion, Guadeloupe, Martinique, Mayotte, French Guiana, Gibraltar, Tuvalu and Tokelau (together 0.03% of the world population).
- Ashmore and Cartier Is. shares the code `AU` with Australia, so it gets the same color.

## Known limitations of the source
- `GrowthRate` has only 2 decimals, so many large countries show 1.00 (Stable) and `Annual_Growth_Pct` = 0.0.
- `GrowthRate` is a single-year figure; a few countries (e.g. Hungary, Moldova) are labelled "Rapid" even though their population is lower than in 1970.
- `Density (per km²)` is taken from the source. For some tiny territories it differs from population / area because of rounding (e.g. Vatican City shows 510, calculated 1,000).
- The 234 rows sum to 7.97 billion, a little different from other published world totals.
- Data covers up to 2022 only.
