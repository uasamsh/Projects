# Insights

All numbers come from `data/processed/world_population_cleaned.csv` (234 countries and territories, 1970-2022).

## 1. Global growth
- Total population grew from **3.69 billion** (1970) to **7.97 billion** (2022), an increase of **115.8%**: it more than doubled in 52 years.
- Totals by year: 1980 4.44B, 1990 5.31B, 2000 6.15B, 2010 6.98B, 2015 7.42B, 2020 7.84B.
- The 2020-2022 step is only 2 years, so the Python chart uses a true numeric time axis. The Tableau sheet places its 8 year labels at equal distances, so its line bends a little more than the Python line, but the numbers are the same.

## 2. Concentration
- **China** (1,425.9M, **17.88%**) and **India** (1,417.2M, **17.77%**) together hold **35.65%** of the world population.
- The top 10 countries hold **57.30%** of humanity.
- **14** countries exceed 100 million people. They hold about 63% of the world population, while the 74 territories under 1 million hold about 0.2%.

## 3. China vs India
- China: 822.5M (1970) to 1,425.9M (2022), up **73.4%**.
- India: 557.5M (1970) to 1,417.2M (2022), up **154.2%**.
- The gap shrank from about 265M in 1970 to under 9M in 2022, so India is about to pass China.

## 4. Size tiers (2022)
Under 1M: 74, 1M-10M: 67, 10M-50M: 64, 50M-100M: 15, 100M+: 14. Most countries are small; a few giants carry most of the people.

## 5. Density
- Most dense: **Macau** (**23,172/km²**), **Monaco** (**18,235/km²**), **Singapore** (**8,416/km²**), then Hong Kong and Gibraltar.
- All top 10 are small city-states or islands. Large countries are far less dense (e.g. United States 36/km², Russia 8/km²).

## 6. Growth status
- **15 countries/territories** have declining populations (`GrowthRate < 1.00`), led by **Ukraine** (`0.91`), then Bulgaria, Lebanon and American Samoa (0.98). Japan and Greece are at 0.99.
- Growth status counts: Moderate 124, Stable 68, Rapid 27, Shrinking 15.
- Rapid growth (1.03+) is concentrated in Africa: 21 of the 27 countries/territories (e.g. DR Congo, Tanzania, Niger, Angola). The other six are Moldova, Poland, Slovakia, Hungary, Syria and Afghanistan (see the limitation below).
- Fastest 1970-2022 growth among countries above 10M people: Jordan (+625%), Saudi Arabia (+496%), Angola (+490%).

## 7. Decisions / takeaways
- Planning for services, food and housing should focus on the few very large and fast-growing countries.
- Eastern and Southern Europe (and Japan) face shrinking or flat populations, so ageing and labour supply matter more than growth.
- Caveat: `GrowthRate` has only 2 decimals and is single-year, so it should be read together with the 1970-2022 change.
