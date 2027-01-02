# 📊 daily-eda

One small, real exploratory data analysis every day — a dataset, a question, a chart, three insights.

The goal is a habit, not a masterpiece: **10–15 minutes**, one folder per day, everything reproducible.

## Structure

```
daily-eda/
├── tools/           # shared dataset loaders + analyses, and the day generator
│   ├── eda.py
│   └── generate_day.py
├── template/        # copy this to start a new day by hand
│   ├── analysis.py
│   └── NOTES.md
├── day-01/          # Wine quality — what separates the three cultivars?
│   ├── analysis.py
│   ├── chart.png
│   └── NOTES.md
├── day-02/          # Wine quality — how many of those features do you need?
│   ├── analysis.py
│   ├── chart.png
│   └── NOTES.md
└── ...
```

## How a day works

A day is one dataset, one question, one chart, three insights.

```bash
python tools/generate_day.py --dry-run   # see what the next day would be
python tools/generate_day.py             # write day-NN/ and update the log
```

The generator picks the next unused `(dataset, question)` pair, runs the analysis for real,
saves `chart.png`, and writes `NOTES.md` with the numbers it actually computed.
To do a day by hand instead, `cp -r template day-NN` and fill it in.

**This runs on a schedule.** `.github/workflows/daily-eda.yml` fires daily at 04:23 UTC,
generates the next day and commits it. Days from 03 onward come from that workflow.

## Run any day

```bash
pip install -r requirements.txt
python day-01/analysis.py     # re-runs that day's analysis and redraws chart.png
```

## Questions in rotation

`signal` · `topk` · `redundancy` · `skew` · `outliers` · `groups` · `datasize`
— crossed with 9 datasets (sklearn `wine`/`iris`/`breast_cancer`/`diabetes`,
seaborn `penguins`/`tips`/`titanic`/`mpg`/`diamonds`) for 57 unique days.

## Log

| Day | Dataset | Question |
|---|---|---|
| 01 | sklearn `wine` | Which chemical features separate the three cultivars most? |
| 02 | sklearn `wine` | How much accuracy is lost using only the top-k features? |
| 03 | sklearn `breast_cancer` | Which features carry the most signal about the target? |
| 04 | sklearn `diabetes` | Which features carry the most signal about the target? |
| 05 | seaborn `penguins` | Which features carry the most signal about the target? |
| 06 | seaborn `titanic` | Which features carry the most signal about the target? |
| 07 | seaborn `mpg` | Which features carry the most signal about the target? |
| 08 | seaborn `diamonds` | Which features carry the most signal about the target? |
| 09 | sklearn `wine` | How much accuracy do you lose keeping only the top-k features? |
| 10 | sklearn `iris` | How much accuracy do you lose keeping only the top-k features? |
| 11 | sklearn `breast_cancer` | How much accuracy do you lose keeping only the top-k features? |
| 12 | sklearn `diabetes` | How much R² do you lose keeping only the top-k features? |
| 13 | seaborn `penguins` | How much accuracy do you lose keeping only the top-k features? |
| 14 | seaborn `titanic` | How much accuracy do you lose keeping only the top-k features? |
| 15 | seaborn `mpg` | How much R² do you lose keeping only the top-k features? |
| 16 | seaborn `diamonds` | How much R² do you lose keeping only the top-k features? |
| 17 | sklearn `wine` | Which features are redundant with each other? |
| 18 | sklearn `iris` | Which features are redundant with each other? |
| 19 | sklearn `breast_cancer` | Which features are redundant with each other? |
| 20 | sklearn `diabetes` | Which features are redundant with each other? |
| 21 | seaborn `penguins` | Which features are redundant with each other? |
| 22 | seaborn `tips` | Which features are redundant with each other? |
| 23 | seaborn `titanic` | Which features are redundant with each other? |
| 24 | seaborn `mpg` | Which features are redundant with each other? |
| 25 | seaborn `diamonds` | Which features are redundant with each other? |
| 26 | sklearn `wine` | How skewed are the features, and does a log transform fix the worst one? |
| 27 | sklearn `iris` | How skewed are the features, and does a log transform fix the worst one? |
| 28 | sklearn `breast_cancer` | How skewed are the features, and does a log transform fix the worst one? |
| 29 | sklearn `diabetes` | How skewed are the features, and does a log transform fix the worst one? |
| 30 | seaborn `penguins` | How skewed are the features, and does a log transform fix the worst one? |
| 31 | seaborn `tips` | How skewed are the features, and does a log transform fix the worst one? |
| 32 | seaborn `titanic` | How skewed are the features, and does a log transform fix the worst one? |
| 33 | seaborn `mpg` | How skewed are the features, and does a log transform fix the worst one? |
| 34 | seaborn `diamonds` | How skewed are the features, and does a log transform fix the worst one? |
| 35 | sklearn `wine` | Where are the outliers, and how much do they move the summary statistics? |
| 36 | sklearn `iris` | Where are the outliers, and how much do they move the summary statistics? |
| 37 | sklearn `breast_cancer` | Where are the outliers, and how much do they move the summary statistics? |
| 38 | sklearn `diabetes` | Where are the outliers, and how much do they move the summary statistics? |
| 39 | seaborn `penguins` | Where are the outliers, and how much do they move the summary statistics? |
| 40 | seaborn `tips` | Where are the outliers, and how much do they move the summary statistics? |
| 41 | seaborn `titanic` | Where are the outliers, and how much do they move the summary statistics? |
| 42 | seaborn `mpg` | Where are the outliers, and how much do they move the summary statistics? |
| 43 | seaborn `diamonds` | Where are the outliers, and how much do they move the summary statistics? |
| 44 | seaborn `penguins` | Which categorical column splits the target most? |
| 45 | seaborn `tips` | Which categorical column splits the target most? |
| 46 | seaborn `titanic` | Which categorical column splits the target most? |
| 47 | seaborn `mpg` | Which categorical column splits the target most? |
| 48 | seaborn `diamonds` | Which categorical column splits the target most? |
| 49 | sklearn `wine` | How much of the data does the model actually need? |
| 50 | sklearn `iris` | How much of the data does the model actually need? |
| 51 | sklearn `breast_cancer` | How much of the data does the model actually need? |
| 52 | sklearn `diabetes` | How much of the data does the model actually need? |
| 53 | seaborn `penguins` | How much of the data does the model actually need? |
| 54 | seaborn `tips` | How much of the data does the model actually need? |
| 55 | seaborn `titanic` | How much of the data does the model actually need? |
| 56 | seaborn `mpg` | How much of the data does the model actually need? |
| 57 | seaborn `diamonds` | How much of the data does the model actually need? |
| 58 | sklearn `wine` | Which features carry the most signal about the target? |
| 59 | sklearn `iris` | Which features carry the most signal about the target? |
| 60 | sklearn `digits` | Where are the outliers, and how much do they move the summary statistics? |
| 61 | sklearn `california_housing` | Where are the outliers, and how much do they move the summary statistics? |
| 62 | seaborn `taxis` | Where are the outliers, and how much do they move the summary statistics? |
| 63 | seaborn `planets` | Where are the outliers, and how much do they move the summary statistics? |
| 64 | seaborn `car_crashes` | Where are the outliers, and how much do they move the summary statistics? |
| 65 | seaborn `taxis` | Which categorical column splits the target most? |
| 66 | seaborn `planets` | Which categorical column splits the target most? |
| 67 | sklearn `digits` | How much of the data does the model actually need? |
| 68 | sklearn `california_housing` | How much of the data does the model actually need? |
| 69 | seaborn `taxis` | How much of the data does the model actually need? |
| 70 | seaborn `planets` | How much of the data does the model actually need? |
| 71 | seaborn `car_crashes` | How much of the data does the model actually need? |
| 72 | sklearn `wine` | Do the top-ranked features stay on top once a model sees them together? |
| 73 | sklearn `iris` | Do the top-ranked features stay on top once a model sees them together? |
| 74 | sklearn `breast_cancer` | Do the top-ranked features stay on top once a model sees them together? |
| 75 | sklearn `diabetes` | Do the top-ranked features stay on top once a model sees them together? |
| 76 | sklearn `digits` | Do the top-ranked features stay on top once a model sees them together? |
| 77 | sklearn `california_housing` | Do the top-ranked features stay on top once a model sees them together? |
| 78 | seaborn `penguins` | Do the top-ranked features stay on top once a model sees them together? |
| 79 | seaborn `titanic` | Do the top-ranked features stay on top once a model sees them together? |
| 80 | seaborn `mpg` | Do the top-ranked features stay on top once a model sees them together? |
| 81 | seaborn `diamonds` | Do the top-ranked features stay on top once a model sees them together? |
| 82 | seaborn `taxis` | Do the top-ranked features stay on top once a model sees them together? |
| 83 | seaborn `planets` | Do the top-ranked features stay on top once a model sees them together? |
| 84 | seaborn `car_crashes` | Do the top-ranked features stay on top once a model sees them together? |
| 85 | sklearn `wine` | Would recursive feature elimination find a better subset of the same size? |
| 86 | sklearn `iris` | Would recursive feature elimination find a better subset of the same size? |
| 87 | sklearn `breast_cancer` | Would recursive feature elimination find a better subset of the same size? |
| 88 | sklearn `diabetes` | Would recursive feature elimination find a better subset of the same size? |
| 89 | sklearn `digits` | Would recursive feature elimination find a better subset of the same size? |
| 90 | sklearn `california_housing` | Would recursive feature elimination find a better subset of the same size? |
| 91 | seaborn `penguins` | Would recursive feature elimination find a better subset of the same size? |
| 92 | seaborn `titanic` | Would recursive feature elimination find a better subset of the same size? |
| 93 | seaborn `mpg` | Would recursive feature elimination find a better subset of the same size? |
| 94 | seaborn `diamonds` | Would recursive feature elimination find a better subset of the same size? |
| 95 | seaborn `taxis` | Would recursive feature elimination find a better subset of the same size? |
| 96 | seaborn `planets` | Would recursive feature elimination find a better subset of the same size? |
| 97 | seaborn `car_crashes` | Would recursive feature elimination find a better subset of the same size? |
| 98 | sklearn `wine` | How many principal components does it take to keep 95% of the variance? |
| 99 | sklearn `iris` | How many principal components does it take to keep 95% of the variance? |
| 100 | sklearn `breast_cancer` | How many principal components does it take to keep 95% of the variance? |
| 101 | sklearn `diabetes` | How many principal components does it take to keep 95% of the variance? |
| 102 | sklearn `digits` | How many principal components does it take to keep 95% of the variance? |
| 103 | sklearn `california_housing` | How many principal components does it take to keep 95% of the variance? |
| 104 | seaborn `penguins` | How many principal components does it take to keep 95% of the variance? |
| 105 | seaborn `titanic` | How many principal components does it take to keep 95% of the variance? |
| 106 | seaborn `mpg` | How many principal components does it take to keep 95% of the variance? |
| 107 | seaborn `diamonds` | How many principal components does it take to keep 95% of the variance? |
| 108 | seaborn `taxis` | How many principal components does it take to keep 95% of the variance? |
| 109 | seaborn `planets` | How many principal components does it take to keep 95% of the variance? |
| 110 | seaborn `car_crashes` | How many principal components does it take to keep 95% of the variance? |
| 111 | sklearn `wine` | Does the choice of scaler change what the model can do? |
| 112 | sklearn `iris` | Does the choice of scaler change what the model can do? |
| 113 | sklearn `breast_cancer` | Does the choice of scaler change what the model can do? |
| 114 | sklearn `diabetes` | Does the choice of scaler change what the model can do? |
| 115 | sklearn `digits` | Does the choice of scaler change what the model can do? |
| 116 | sklearn `california_housing` | Does the choice of scaler change what the model can do? |
| 117 | seaborn `penguins` | Does the choice of scaler change what the model can do? |
| 118 | seaborn `tips` | Does the choice of scaler change what the model can do? |
| 119 | seaborn `titanic` | Does the choice of scaler change what the model can do? |
| 120 | seaborn `mpg` | Does the choice of scaler change what the model can do? |
| 121 | seaborn `diamonds` | Does the choice of scaler change what the model can do? |
| 122 | seaborn `taxis` | Does the choice of scaler change what the model can do? |
| 123 | seaborn `planets` | Does the choice of scaler change what the model can do? |
| 124 | seaborn `car_crashes` | Does the choice of scaler change what the model can do? |
| 125 | sklearn `wine` | Does a non-linear model keep improving where the linear one flattens out? |
| 126 | sklearn `iris` | Does a non-linear model keep improving where the linear one flattens out? |
| 127 | sklearn `breast_cancer` | Does a non-linear model keep improving where the linear one flattens out? |
| 128 | sklearn `diabetes` | Does a non-linear model keep improving where the linear one flattens out? |
| 129 | sklearn `digits` | Does a non-linear model keep improving where the linear one flattens out? |

---

Maintained by [Mohd Aasim Ansari](https://github.com/aasimansari1) · MIT
