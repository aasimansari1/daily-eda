# Day 100 — sklearn `breast_cancer` (569 rows · 30 features)

**Question:** How many principal components does it take to keep 95% of the variance?

**Method:** Standardised every numeric feature, ran PCA over the lot, and read off the variance each component explains along with the running total.

**Insights**
1. PC1 alone carries 44% of the variance and the first two carry 63% — enough to put the whole table on one chart.
2. **10 of 30 components keep 95% of the variance** (5 keep 80%), so the 30 columns really hold about 10 independent directions.
3. Everything past component 10 adds up to 4.8% — mostly noise to drop.

**Next question this raises:** Do models trained on those components beat models trained on the raw columns?

![chart](chart.png)
