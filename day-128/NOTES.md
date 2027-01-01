# Day 128 — sklearn `diabetes` (442 rows · 10 features)

**Question:** Does a non-linear model keep improving where the linear one flattens out?

**Method:** Ran learning curves for a scaled linear model and a 200-tree random forest over the same 8 training sizes and 5-fold splits, then read the forest's feature importances.

**Insights**
1. At full size the forest scores 0.427 R² against the linear model's 0.489 (-0.063) — a linear fit already captures what is there.
2. The forest's last slice of extra data moved it +0.005, so it is flat as well — more rows are not the constraint.
3. It leans on **s5** (30% of total importance), and the top three hold 68% of the splits between them.

**Next question this raises:** Which rows does the forest get right that the linear model does not?

![chart](chart.png)
