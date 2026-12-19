"""
Day 115 — sklearn `digits` (1,797 rows · 61 features)
Question: Does the choice of scaler change what the model can do?
Run: python analysis.py   (writes chart.png next to this file)
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

from tools.eda import run

if __name__ == "__main__":
    run(dataset="digits", analysis="scaler", out=HERE)
