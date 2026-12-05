# Day 101 — sklearn `diabetes` (442 rows · 10 features)

**Question:** How many principal components does it take to keep 95% of the variance?

**Method:** Standardised every numeric feature, ran PCA over the lot, and read off the variance each component explains along with the running total.

**Insights**
1. PC1 alone carries 40% of the variance and the first two carry 55% — enough to put the whole table on one chart.
2. **8 of 10 components keep 95% of the variance** (5 keep 80%), so the 10 columns really hold about 8 independent directions.
3. Everything past component 8 adds up to 0.9% — mostly noise to drop.

**Next question this raises:** Do models trained on those components beat models trained on the raw columns?

![chart](chart.png)
