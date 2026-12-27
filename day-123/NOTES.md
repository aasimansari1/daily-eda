# Day 123 — seaborn `planets` (1,035 rows · 5 features)

**Question:** Does the choice of scaler change what the model can do?

**Method:** Scored the same linear model under five preprocessing choices — none, standard, robust, min-max and quantile — on identical 5-fold splits.

**Insights**
1. **quantile** scaling scores best at 0.128 R², +0.110 against the standard scaler (0.017).
2. Best to worst spans 0.110 R², wider than the fold-to-fold noise — the choice matters here.
3. Unscaled features score 0.017, and **mass** is the most outlier-heavy column at 11.2% of rows — exactly what a robust scaler is for.

**Next question this raises:** Does the winning scaler still win once the skewed columns are logged first?

![chart](chart.png)
