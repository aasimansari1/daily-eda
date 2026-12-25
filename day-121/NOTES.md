# Day 121 — seaborn `diamonds` (6,000 rows · 9 features)

**Question:** Does the choice of scaler change what the model can do?

**Method:** Scored the same linear model under five preprocessing choices — none, standard, robust, min-max and quantile — on identical 5-fold splits.

**Insights**
1. **min-max** scaling scores best at 0.858 R², +0.000 against the standard scaler (0.858).
2. Best to worst spans 0.149 R², wider than the fold-to-fold noise — the choice matters here.
3. Unscaled features score 0.858, and **depth** is the most outlier-heavy column at 4.8% of rows — exactly what a robust scaler is for.

**Next question this raises:** Does the winning scaler still win once the skewed columns are logged first?

![chart](chart.png)
