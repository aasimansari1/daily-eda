# Day 96 — seaborn `planets` (1,035 rows · 5 features)

**Question:** Would recursive feature elimination find a better subset of the same size?

**Method:** Scored every budget k two ways — the top-k univariate features, and the k features RFE keeps when it drops the weakest coefficients step by step — under identical 5-fold splits.

**Insights**
1. RFE beats rank-and-add at 2 of the 4 budgets tested, by at most 0.014 R² (at k = 3).
2. At k = 4 the two methods agree on 4 of 4 features (**distance**, **mass**, **number**, **year**); RFE swaps in nothing.
3. The full table scores 0.017 R², so the selector earns its compute here.

**Next question this raises:** Does the winning subset still win with a non-linear model?

![chart](chart.png)
