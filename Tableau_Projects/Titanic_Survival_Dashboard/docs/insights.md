# Insights and Conclusions

Based on the 891 passengers in the dataset (a sample, not everyone on board). Overall survival: **38.4%** (342 of 891).

## Key insights

1. **Sex was the strongest factor.** Female survival was **74.2%** vs male **18.9%**.
2. **Class mattered.** Survival was **63.0%** in 1st class, **47.3%** in 2nd, and **24.2%** in 3rd.
3. **Sex and class together:** 1st-class women survived at **96.8%** and 2nd-class women at **92.1%**, but 3rd-class women only **50.0%**. Men survived at **36.9%** (1st), **15.7%** (2nd), and **13.5%** (3rd).
4. **Children had better chances.** Survival was **57.5%** for ages 0-12, **47.7%** for teens, **36.4%** for adults, and **26.9%** for seniors (60+).
5. **Small families did best.** Passengers in families of 2-4 survived at **57.9%**, those alone at **30.4%**, and those in families of 5+ at only **16.1%** (small group of 62 people).
6. **Higher fares went with survival.** Median fare was **26.00** for survivors vs **10.50** for non-survivors. Fare is closely tied to class, so this mostly repeats insight 2.
7. **Port:** Cherbourg passengers survived most (**55.4%**), then Queenstown (**39.0%**) and Southampton (**33.9%**). This may be linked to the class mix at each port; it was not tested here.

## Conclusion

Survival was not random. Being female, traveling in a higher class, being a child, and traveling with a small family all went with better survival. Lower-class passengers were at a clear disadvantage, even among women.

## What decision-makers can learn

- Evacuation plans should give every class **equal access** to lifeboats and clear instructions (3rd-class women survived far less than 1st- and 2nd-class women).
- Groups with extra risk (large families, people traveling alone) need **specific guidance and assistance**.
- Safety planning should be checked by group, not only by the overall average.

## Limitations

- **Age:** 177 ages (19.9%) were missing and filled using the median of each Title + Class group. Age-group results are therefore approximate.
- **Correlation, not proof:** the data shows patterns, not causes. Class, sex, age and fare are linked to each other.
- **Sample:** 891 passengers, not the full passenger and crew list.
- **Fare = 0:** 15 passengers; kept as-is because the reason is unknown.
- **Scatter plot:** the Age vs Fare chart also shows passengers whose age was filled in.
