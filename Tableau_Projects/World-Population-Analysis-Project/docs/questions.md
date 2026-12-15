# Research Questions

Defined **before** looking at the data, so the analysis stays focused.

## Main question
How has the global population grown from 1970 to 2022, which countries hold the largest share of people, and how do land area, density, and growth rates vary across nations?

## Supporting questions
1. What is the total world population in each year available (1970, 1980, 1990, 2000, 2010, 2015, 2020, 2022), and how fast did it grow overall?
2. Which 10 countries are the most populous in 2022, and what share of humanity do they hold?
3. How did China and India compare over time (1970-2022)?
4. How many countries/territories fall into each population-size tier (Under 1M, 1M-10M, 10M-50M, 50M-100M, 100M+)?
5. Which countries/territories are the most densely populated?
6. How does total area relate to 2022 population, and which growth status (shrinking, stable, moderate, rapid) do countries fall into?

## Mapping to outputs
| Question | Python chart | Tableau sheet |
|---|---|---|
| 1 | `01_global_population_trend.png` | Global Trend |
| 2 | `02_top_10_countries_2022.png` | Top 10 Countries |
| 3 | `03_china_vs_india_trend.png` | China vs India |
| 4 | `04_population_tiers.png` | Population Tiers |
| 5 | `05_top_10_density.png` | Top 10 Density |
| 6 | `06_area_vs_population.png` | Area vs Population |
| 1-6 (geography) | `07_world_map.png` | World Map |
| 1-6 (summary) | `08_world_population_dashboard.png` | World Population Dashboard |

The Tableau dashboard `World Population Dashboard` combines the KPI summary with six of these sheets (all except Area vs Population).

The notebooks in `notebooks/` and the scripts in `scripts/` rebuild the cleaned data and all 7 charts.
