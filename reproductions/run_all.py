#!/usr/bin/env python3
"""Execute all original-data analyses; scientific mismatches remain in reports."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = [
    "reproductions/scripts/reproduce_original_results.py",
    "reproductions/ppi/scripts/reproduce_ppi_forest.py",
]
REPORTS = ["reports/original-reproductions.json", "reports/ppi-reproduction.json"]

for script in SCRIPTS:
    subprocess.run([sys.executable, str(ROOT / script)], cwd=ROOT, check=True)

records = [record for name in REPORTS for record in json.loads((ROOT / name).read_text())["records"]]
passed = sum(r["status"] == "partial-original-result-reproduced" for r in records)
print(f"Executed {len(records)} paper analyses: {passed} partial original-result matches; "
      f"{len(records) - passed} original targets not reproduced. See individual reports.")
