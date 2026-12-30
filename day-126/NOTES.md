# Day 126 — sklearn `iris` (150 rows · 4 features)

**Question:** Does a non-linear model keep improving where the linear one flattens out?

**Method:** Ran learning curves for a scaled linear model and a 200-tree random forest over the same 8 training sizes and 5-fold splits, then read the forest's feature importances.

**Insights**
1. At full size the forest scores 0.940 accuracy against the linear model's 0.960 (-0.020) — a linear fit already captures what is there.
2. The forest's last slice of extra data moved it -0.020, so it is flat as well — more rows are not the constraint.
3. It leans on **petal width (cm)** (44% of total importance), and the top three hold 97% of the splits between them.

**Next question this raises:** Which rows does the forest get right that the linear model does not?

![chart](chart.png)
