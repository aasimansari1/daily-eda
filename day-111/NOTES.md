# Day 111 — sklearn `wine` (178 rows · 13 features)

**Question:** Does the choice of scaler change what the model can do?

**Method:** Scored the same linear model under five preprocessing choices — none, standard, robust, min-max and quantile — on identical 5-fold splits.

**Insights**
1. **robust** scaling scores best at 0.983 accuracy, +0.000 against the standard scaler (0.983).
2. Best to worst spans 0.028 accuracy, wider than the fold-to-fold noise — the choice matters here.
3. Unscaled features score 0.955, and **magnesium** is the most outlier-heavy column at 2.2% of rows — exactly what a robust scaler is for.

**Next question this raises:** Does the winning scaler still win once the skewed columns are logged first?

![chart](chart.png)
