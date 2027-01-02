# Day 129 — sklearn `digits` (1,797 rows · 61 features)

**Question:** Does a non-linear model keep improving where the linear one flattens out?

**Method:** Ran learning curves for a scaled linear model and a 200-tree random forest over the same 8 training sizes and 5-fold splits, then read the forest's feature importances.

**Insights**
1. At full size the forest scores 0.976 accuracy against the linear model's 0.969 (+0.006) — a linear fit already captures what is there.
2. The forest's last slice of extra data moved it +0.008, so it is still climbing and would use more rows.
3. It leans on **pixel_2_5** (5% of total importance), and the top three hold 13% of the splits between them.

**Next question this raises:** Which rows does the forest get right that the linear model does not?

![chart](chart.png)
