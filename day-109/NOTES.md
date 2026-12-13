# Day 109 — seaborn `planets` (1,035 rows · 5 features)

**Question:** How many principal components does it take to keep 95% of the variance?

**Method:** Standardised every numeric feature, ran PCA over the lot, and read off the variance each component explains along with the running total.

**Insights**
1. PC1 alone carries 39% of the variance and the first two carry 67% — enough to put the whole table on one chart.
2. **4 of 4 components keep 95% of the variance** (3 keep 80%), so the 4 columns really hold about 4 independent directions.
3. Everything past component 4 adds up to 0.0% — mostly noise to drop.

**Next question this raises:** Do models trained on those components beat models trained on the raw columns?

![chart](chart.png)
