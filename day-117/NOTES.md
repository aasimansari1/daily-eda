# Day 117 — seaborn `penguins` (344 rows · 6 features)

**Question:** Does the choice of scaler change what the model can do?

**Method:** Scored the same linear model under five preprocessing choices — none, standard, robust, min-max and quantile — on identical 5-fold splits.

**Insights**
1. **none** scaling scores best at 0.985 accuracy, +0.000 against the standard scaler (0.985).
2. Best to worst spans 0.015 accuracy, inside the fold-to-fold noise, so the choice is cosmetic here.
3. Unscaled features score 0.985, and **bill_length_mm** is the most outlier-heavy column at 0.0% of rows — exactly what a robust scaler is for.

**Next question this raises:** Does the winning scaler still win once the skewed columns are logged first?

![chart](chart.png)
