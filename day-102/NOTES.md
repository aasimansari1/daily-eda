# Day 102 — sklearn `digits` (1,797 rows · 61 features)

**Question:** How many principal components does it take to keep 95% of the variance?

**Method:** Standardised every numeric feature, ran PCA over the lot, and read off the variance each component explains along with the running total.

**Insights**
1. PC1 alone carries 12% of the variance and the first two carry 22% — enough to put the whole table on one chart.
2. **40 of 61 components keep 95% of the variance** (21 keep 80%), so the 61 columns really hold about 40 independent directions.
3. Everything past component 40 adds up to 4.9% — mostly noise to drop.

**Next question this raises:** Do models trained on those components beat models trained on the raw columns?

![chart](chart.png)
