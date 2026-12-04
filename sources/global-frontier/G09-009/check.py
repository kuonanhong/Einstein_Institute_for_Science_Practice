"""Audit Deng et al. Fig. 5 inputs and a one-mode teaching example.

Optional raw check: python3 check.py --source WBM_high_energy_states.json
Figshare file https://ndownloader.figshare.com/files/50005317
Dataset DOI 10.6084/m9.figshare.27307776, paper DOI 10.1038/s41524-024-01500-6.
"""
import argparse
from collections import Counter
from hashlib import sha256
import json
from math import fsum, isclose, sqrt
from pathlib import Path

EXPECTED = "d474db258b4038f4d58294d7a297b2181262dd7a988926826f00b5a0a92f9019"


def audit(path):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != EXPECTED:
        raise ValueError("Different source version. Compare versions before combining results.")
    records = json.loads(raw)
    rows = {}
    for material, states in records.items():
        forces = []
        for state in states.values():
            assert set(state) == {"structure", "vasp_e", "vasp_f", "vasp_s"}
            assert len(state["structure"]["sites"]) == len(state["vasp_f"])
            for vector in state["vasp_f"]:
                assert len(vector) == 3
                forces.extend(vector)
        # Denominator of the through-origin slope, rounded for portable comparison.
        rows[material] = [len(states), len(forces), round(fsum(x*x for x in forces), 8)]
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="Check the author JSON against the compact inventory.")
    args = parser.parse_args()
    rows = json.loads(Path(__file__).with_name("wbm-inventory.json").read_text())["materials"]
    if args.source:
        assert audit(args.source) == rows
        print("Verified raw SHA-256, fields, per-material counts and force norms.")
    histogram = Counter(row[0] for row in rows.values())
    states = sum(row[0] for row in rows.values())
    components = sum(row[1] for row in rows.values())
    assert (len(rows), states, components, histogram[10]) == (979, 9308, 214554, 821)
    print("Material IDs, states, DFT force components:", len(rows), states, components)
    print("States per material:", sorted(histogram.items()))
    print("The archive alone lacks the model predictions needed for Fig. 5 slopes.")

    # Illustration only. The following numbers are synthetic.
    reference = [-2, -1, 1, 2]
    model = [0.81*x for x in reference]
    slope = sum(x*y for x, y in zip(reference, model)) / sum(x*x for x in reference)
    assert isclose(sqrt(slope), 0.90)
    print("Synthetic one-mode frequency ratio:", sqrt(slope))


if __name__ == "__main__":
    main()
