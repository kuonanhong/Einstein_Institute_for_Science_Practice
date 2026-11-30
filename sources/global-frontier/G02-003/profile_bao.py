"""Profile Ωm using the published DESI DR2 Gaussian BAO distances and covariance.

Save the two input files linked in the dossier alongside this script, then run
python3 profile_bao.py desi_gaussian_bao_ALL_GCcomb_mean.txt desi_gaussian_bao_ALL_GCcomb_cov.txt

This independent calculation uses a flat matter + Λ background at low redshift.
It consumes two local files, checks their SHA-256 and never opens a network connection.
"""

import argparse
import hashlib
import math
from pathlib import Path


def read_pinned(path, checksum):
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != checksum:
        raise ValueError(f"SHA-256 mismatch: {path}. Use the linked DESI DR2 revision.")
    lines = raw.decode("ascii").splitlines()
    return [line.split() for line in lines if line.strip() and not line.startswith("#")]


def cholesky(matrix):
    lower = [[0.0] * len(matrix) for _ in matrix]
    for i, row in enumerate(matrix):
        for j in range(i + 1):
            value = row[j] - sum(lower[i][k] * lower[j][k] for k in range(j))
            lower[i][j] = math.sqrt(value) if i == j else value / lower[j][j]
    return lower


def whiten(lower, values):
    out = []
    for i, row in enumerate(lower):
        out.append((values[i] - sum(row[j] * out[j] for j in range(i))) / row[i])
    return out


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def distances(omega, z):
    def inv_e(redshift):
        return 1 / math.sqrt(1 + omega * ((1 + redshift) ** 3 - 1))

    steps = 128
    dz = z / steps
    odd = sum(inv_e(i * dz) for i in range(1, steps, 2))
    even = sum(inv_e(i * dz) for i in range(2, steps, 2))
    dm = dz * (inv_e(0) + inv_e(z) + 4 * odd + 2 * even) / 3
    dh = inv_e(z)
    return {"DM_over_rs": dm, "DH_over_rs": dh, "DV_over_rs": (z * dm * dm * dh) ** (1 / 3)}


def main():
    parser = argparse.ArgumentParser(description="Independent flat-ΛCDM profile fit to DESI DR2 BAO.")
    parser.add_argument("mean", type=Path, help="pinned 13-row mean vector")
    parser.add_argument("cov", type=Path, help="matching 13-by-13 covariance")
    args = parser.parse_args()
    mean = read_pinned(args.mean, "9ac154ab583ce759c0f7eef3c978c7c70a6ead2d18774caceadf1a350a640585")
    cov = read_pinned(args.cov, "252a143274c8a07c78694c119617d36594f6d7965d00319ca611c6ffb886e509")
    observed = [(float(z), float(y), kind) for z, y, kind in mean]
    lower = cholesky([list(map(float, row)) for row in cov])
    white_data = whiten(lower, [y for _, y, _ in observed])
    redshifts = sorted({z for z, _, _ in observed})

    def fit(omega):
        model = {z: distances(omega, z) for z in redshifts}
        u = whiten(lower, [model[z][kind] for z, _, kind in observed])
        scale = dot(u, white_data) / dot(u, u)
        residual = [a - scale * b for a, b in zip(white_data, u)]
        return dot(residual, residual), scale

    lo, hi = 0.15, 0.45
    for _ in range(45):
        left = (2 * lo + hi) / 3
        right = (lo + 2 * hi) / 3
        if fit(left)[0] < fit(right)[0]:
            hi = right
        else:
            lo = left
    best = (lo + hi) / 2
    chisq, scale = fit(best)
    print(f"Ωm = {best:.6f}, χ²min = {chisq:.4f}, c/(H₀ rd) = {scale:.5f}")
    for bound in [0.15, 0.45]:
        inside, outside = best, bound
        for _ in range(38):
            mid = (inside + outside) / 2
            if fit(mid)[0] < chisq + 1:
                inside = mid
            else:
                outside = mid
        print(f"Δχ² = 1 boundary: {(inside + outside) / 2:.6f}")


if __name__ == "__main__":
    main()
