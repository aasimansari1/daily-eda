# Day 116 — sklearn `california_housing` (6,000 rows · 8 features)

**Question:** Does the choice of scaler change what the model can do?

**Method:** Scored the same linear model under five preprocessing choices — none, standard, robust, min-max and quantile — on identical 5-fold splits.

**Insights**
1. **quantile** scaling scores best at 0.585 R², +6.415 against the standard scaler (-5.829).
2. Best to worst spans 6.415 R², inside the fold-to-fold noise, so the choice is cosmetic here.
3. Unscaled features score -5.829, and **AveBedrms** is the most outlier-heavy column at 7.0% of rows — exactly what a robust scaler is for.

**Next question this raises:** Does the winning scaler still win once the skewed columns are logged first?

![chart](chart.png)
