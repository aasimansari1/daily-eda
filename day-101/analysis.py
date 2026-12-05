"""
Day 101 — sklearn `diabetes` (442 rows · 10 features)
Question: How many principal components does it take to keep 95% of the variance?
Run: python analysis.py   (writes chart.png next to this file)
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from tools.eda import run

if __name__ == "__main__":
    run(dataset="diabetes", analysis="pca", out=HERE)
