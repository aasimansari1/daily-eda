# Day 95 — seaborn `taxis` (6,433 rows · 12 features)

**Question:** Would recursive feature elimination find a better subset of the same size?

**Method:** Scored every budget k two ways — the top-k univariate features, and the k features RFE keeps when it drops the weakest coefficients step by step — under identical 5-fold splits.

**Insights**
1. RFE beats rank-and-add at 2 of the 4 budgets tested, by at most 0.007 R² (at k = 2).
2. At k = 4 the two methods agree on 4 of 4 features (**distance**, **passengers**, **tip**, **tolls**); RFE swaps in nothing.
3. The full table scores 0.852 R², so ranking univariately is good enough on this data.

**Next question this raises:** Does the winning subset still win with a non-linear model?

![chart](chart.png)
