# Day 124 — seaborn `car_crashes` (51 rows · 7 features)

**Question:** Does the choice of scaler change what the model can do?

**Method:** Scored the same linear model under five preprocessing choices — none, standard, robust, min-max and quantile — on identical 5-fold splits.

**Insights**
1. **standard** scaling scores best at 0.936 R², +0.000 against the standard scaler (0.936).
2. Best to worst spans 0.112 R², wider than the fold-to-fold noise — the choice matters here.
3. Unscaled features score 0.936, and **alcohol** is the most outlier-heavy column at 5.9% of rows — exactly what a robust scaler is for.

**Next question this raises:** Does the winning scaler still win once the skewed columns are logged first?

![chart](chart.png)
