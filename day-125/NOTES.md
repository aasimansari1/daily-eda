# Day 125 — sklearn `wine` (178 rows · 13 features)

**Question:** Does a non-linear model keep improving where the linear one flattens out?

**Method:** Ran learning curves for a scaled linear model and a 200-tree random forest over the same 8 training sizes and 5-fold splits, then read the forest's feature importances.

**Insights**
1. At full size the forest scores 0.983 accuracy against the linear model's 0.983 (+0.000) — a linear fit already captures what is there.
2. The forest's last slice of extra data moved it +0.006, so it is still climbing and would use more rows.
3. It leans on **proline** (19% of total importance), and the top three hold 51% of the splits between them.

**Next question this raises:** Which rows does the forest get right that the linear model does not?

![chart](chart.png)
