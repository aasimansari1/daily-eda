# Day 120 — seaborn `mpg` (398 rows · 8 features)

**Question:** Does the choice of scaler change what the model can do?

**Method:** Scored the same linear model under five preprocessing choices — none, standard, robust, min-max and quantile — on identical 5-fold splits.

**Insights**
1. **standard** scaling scores best at 0.793 R², +0.000 against the standard scaler (0.793).
2. Best to worst spans 0.046 R², inside the fold-to-fold noise, so the choice is cosmetic here.
3. Unscaled features score 0.793, and **acceleration** is the most outlier-heavy column at 2.8% of rows — exactly what a robust scaler is for.

**Next question this raises:** Does the winning scaler still win once the skewed columns are logged first?

![chart](chart.png)
