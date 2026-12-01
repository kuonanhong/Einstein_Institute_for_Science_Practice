"""Recompute Fig. 5's -40 M results from LVK posterior samples, with NumPy."""
from pathlib import Path
import numpy as np

def gaussian_separation(final, initial):
    # Independent pre/post analyses; population moments of posterior draws.
    return (final.mean() - initial.mean()) / np.hypot(final.std(), initial.std())

with np.load(Path(__file__).with_name("area-posteriors.npz"), allow_pickle=False) as data:
    initial, ringdown, pyring, overtone = (data[name] for name in
                                          ("initial", "ringdown", "pyring", "overtone"))
    print("Draw counts (inspiral, ringdown, pyRing, two-mode):",
          len(initial), len(ringdown), len(pyring), len(overtone))
    # Equal representation for the two fundamental-mode pipelines. Use the
    # draw order and seed of scripts/define_area_and_ringdown_macros.py.
    rng = np.random.default_rng(250114)
    n = min(len(ringdown), len(pyring))
    final = np.concatenate([rng.choice(ringdown, n, replace=False),
                            rng.choice(pyring, n, replace=False)])
    z_fundamental = gaussian_separation(final, initial)
    z_two_modes = gaussian_separation(overtone, initial)
    print(f"Gaussian separation, fundamental = {z_fundamental:.6f}; two modes = {z_two_modes:.6f}")
    negative = np.searchsorted(np.sort(final), initial, side="left").sum()
    pairs = len(final) * len(initial)
    print(f"Empirical combinations with final < initial: {negative}/{pairs}")
    assert round(z_fundamental, 1) == 4.4
    assert round(z_two_modes, 1) == 3.6
