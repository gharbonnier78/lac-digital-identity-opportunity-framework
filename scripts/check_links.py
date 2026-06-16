#!/usr/bin/env python3
"""Print externally hosted sources for manual link checking.

No network request is made, keeping the script deterministic in offline builds.
"""
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "source_registry.csv")
for url in df["url_or_location"]:
    if isinstance(url, str) and url.startswith("http"):
        print(url)
