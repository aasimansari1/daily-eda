# Day 103 — sklearn `california_housing` (6,000 rows · 8 features)

**Question:** How many principal components does it take to keep 95% of the variance?

**Method:** Standardised every numeric feature, ran PCA over the lot, and read off the variance each component explains along with the running total.

**Insights**
1. PC1 alone carries 26% of the variance and the first two carry 49% — enough to put the whole table on one chart.
2. **6 of 8 components keep 95% of the variance** (5 keep 80%), so the 8 columns really hold about 6 independent directions.
3. Everything past component 6 adds up to 1.4% — mostly noise to drop.

**Next question this raises:** Do models trained on those components beat models trained on the raw columns?

![chart](chart.png)
