# Day 114 — sklearn `diabetes` (442 rows · 10 features)

**Question:** Does the choice of scaler change what the model can do?

**Method:** Scored the same linear model under five preprocessing choices — none, standard, robust, min-max and quantile — on identical 5-fold splits.

**Insights**
1. **standard** scaling scores best at 0.489 R², +0.000 against the standard scaler (0.489).
2. Best to worst spans 0.027 R², inside the fold-to-fold noise, so the choice is cosmetic here.
3. Unscaled features score 0.489, and **s6** is the most outlier-heavy column at 2.0% of rows — exactly what a robust scaler is for.

**Next question this raises:** Does the winning scaler still win once the skewed columns are logged first?

![chart](chart.png)
