# Day 112 — sklearn `iris` (150 rows · 4 features)

**Question:** Does the choice of scaler change what the model can do?

**Method:** Scored the same linear model under five preprocessing choices — none, standard, robust, min-max and quantile — on identical 5-fold splits.

**Insights**
1. **none** scaling scores best at 0.960 accuracy, +0.000 against the standard scaler (0.960).
2. Best to worst spans 0.033 accuracy, wider than the fold-to-fold noise — the choice matters here.
3. Unscaled features score 0.960, and **sepal width (cm)** is the most outlier-heavy column at 2.7% of rows — exactly what a robust scaler is for.

**Next question this raises:** Does the winning scaler still win once the skewed columns are logged first?

![chart](chart.png)
