"""Compare the archived Schreiber & Hugentobler v2 observations and Allan output."""
from hashlib import md5
from math import sqrt
from pathlib import Path
from statistics import mean

def numbers(name, checksum, header=0):
    data = Path(__file__).with_name(name).read_bytes()
    if md5(data).hexdigest() != checksum:
        raise ValueError(f"Unexpected data version: {name}")
    return [list(map(float, line.split())) for line in
            data.decode().splitlines()[header:] if line.strip()]

samples = numbers("Example_ForcedNutation_Observation.txt",
                  "72409060c191eb58d9617a3d4175be9e", header=1)
allan = numbers("Stable32_AllanOut.txt", "238bbb234a607ddf875e666af03f795c")
if len(samples) != 399 or not all(len(row) == 3 for row in samples):
    raise ValueError("Unexpected example series layout")
if not all(low <= adev <= high for _, low, adev, high in allan):
    raise ValueError("Unexpected confidence limits")
residual = [observed - model for epoch, model, observed in samples]
tau, low, adev, high = min(allan, key=lambda row: row[2])
print(f"Subset: {len(samples)} epochs; duration {samples[-1][0]-samples[0][0]:.4f} days")
print(f"Observation minus forced-nutation model RMS: {sqrt(mean(x*x for x in residual))*1e6:.4f} microHz")
print(f"Minimum central fractional ADEV in published grid: {adev:.5g} at tau={tau:.5g} days")
print(f"Bounds in the same row: {low:.5g} to {high:.5g}")
