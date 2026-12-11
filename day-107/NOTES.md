# Day 107 — seaborn `diamonds` (6,000 rows · 9 features)

**Question:** How many principal components does it take to keep 95% of the variance?

**Method:** Standardised every numeric feature, ran PCA over the lot, and read off the variance each component explains along with the running total.

**Insights**
1. PC1 alone carries 67% of the variance and the first two carry 88% — enough to put the whole table on one chart.
2. **3 of 6 components keep 95% of the variance** (2 keep 80%), so the 6 columns really hold about 3 independent directions.
3. Everything past component 3 adds up to 0.8% — mostly noise to drop.

**Next question this raises:** Do models trained on those components beat models trained on the raw columns?

![chart](chart.png)
