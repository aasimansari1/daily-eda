# Day 119 — seaborn `titanic` (891 rows · 10 features)

**Question:** Does the choice of scaler change what the model can do?

**Method:** Scored the same linear model under five preprocessing choices — none, standard, robust, min-max and quantile — on identical 5-fold splits.

**Insights**
1. **quantile** scaling scores best at 0.706 accuracy, +0.004 against the standard scaler (0.702).
2. Best to worst spans 0.004 accuracy, inside the fold-to-fold noise, so the choice is cosmetic here.
3. Unscaled features score 0.702, and **fare** is the most outlier-heavy column at 13.2% of rows — exactly what a robust scaler is for.

**Next question this raises:** Does the winning scaler still win once the skewed columns are logged first?

![chart](chart.png)
