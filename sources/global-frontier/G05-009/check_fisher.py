"""KYbSe2 Fig. 4. With a publisher ZIP path, integrate original spectra.
Without a path, sum our four previously integrated energy bands per temperature.
Uses only the Python standard library. Energies in meV.
"""
import argparse
from hashlib import sha256
from math import expm1, tanh, isclose
from pathlib import Path
from zipfile import ZipFile

temperatures = {"0.3": 0.3, "1": 1.0, "2": 2.0}
published = {"0.3": 3.44061277, "1": 1.39471049, "2": 0.81545226}
integrals = {
    "0.3": [2.873017639, 0.512480491, 0.097218413, 0.046303978],
    "1": [0.663900895, 0.581477664, 0.098574670, 0.050899385],
    "2": [0.148411540, 0.484788412, 0.125993544, 0.056475683],
}


def band_integrals(raw, temperature):
    grid = []
    for line in raw.decode().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        energy, intensity, _ = map(float, line.split())
        if energy > 0:
            x = energy / (0.08617333262 * temperature)
            grid.append((energy, (4/3) * tanh(x/2) * -expm1(-x) * intensity))
    sums = [0.0] * 4
    for (a, left), (b, right) in zip(grid, grid[1:]):
        band = sum((a + b)/2 >= cut for cut in (0.29, 0.79, 1.29))
        sums[band] += (b-a) * (left+right)/2
    return sums


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("archive", nargs="?", type=Path)
args = parser.parse_args()
values = integrals
if args.archive:
    expected_hash = "ea1b114082cfe1b8084ddd37d327e3fb9f782e44afc59417f5d66e78b0fee0d6"
    if sha256(args.archive.read_bytes()).hexdigest() != expected_hash:
        raise ValueError("Fig. 4 input differs from the verified publisher ZIP")
    values = {}
    with ZipFile(args.archive) as archive:
        for tag, temp in temperatures.items():
            data = archive.read(f"Figure4/Fig4(b)_{tag}K.dat")
            values[tag] = band_integrals(data, temp)
            assert all(isclose(a,b,abs_tol=2e-8) for a,b in zip(values[tag], integrals[tag]))
for tag, parts in values.items():
    total = sum(parts)
    print(f"{tag} K: finite-window nQFI {total:.5f}; panel c {published[tag]:.5f}; delta {total-published[tag]:+.5f}")
    if tag != "0.3":
        assert abs(total-published[tag]) < 0.001
    else:
        assert total > 3 and published[tag] > 3
