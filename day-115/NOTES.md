# Day 115 — sklearn `digits` (1,797 rows · 61 features)

**Question:** Does the choice of scaler change what the model can do?

**Method:** Scored the same linear model under five preprocessing choices — none, standard, robust, min-max and quantile — on identical 5-fold splits.

**Insights**
1. **min-max** scaling scores best at 0.969 accuracy, +0.000 against the standard scaler (0.969).
2. Best to worst spans 0.033 accuracy, wider than the fold-to-fold noise — the choice matters here.
3. Unscaled features score 0.964, and **pixel_7_6** is the most outlier-heavy column at 14.9% of rows — exactly what a robust scaler is for.

**Next question this raises:** Does the winning scaler still win once the skewed columns are logged first?

![chart](chart.png)
