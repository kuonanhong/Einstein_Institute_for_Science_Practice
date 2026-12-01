"""Recover CUORE Fig. 4 event count and Fig. S4 posterior quantile.

Read the histogram bin contents in the two unmodified public ROOT plotting
macros as numbers. This does not execute external code or refit the events.
"""
from math import floor, isclose, log
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent


def histogram(filename):
    text = (ROOT / filename).read_text()
    # The first TH1D is the measured spectrum or the released posterior.
    match = re.search(r'TH1D \*(\w+) = new TH1D\("[^"]*","",(\d+),([\d.]+),([\d.]+)\);', text)
    if not match:
        raise ValueError(f'Cannot locate histogram in {filename}')
    name, size, low, high = match.groups()
    bins = [0.] * int(size)
    for i, value in re.findall(rf'{name}->SetBinContent\((\d+),([\d.eE+-]+)\);', text):
        idx = int(i) - 1
        if not 0 <= idx < len(bins) or bins[idx] != 0:
            raise ValueError('Unexpected bin index or duplicated nonzero bin')
        bins[idx] = float(value)
    return float(low), (float(high) - float(low)) / len(bins), bins


def quantile(low, width, bins, fraction):
    """Linearly interpolate cumulative probability within its crossing bin."""
    target = fraction * sum(bins)
    cumulative = 0.
    for i, value in enumerate(bins):
        if value and cumulative + value >= target:
            return low + width * (i + (target - cumulative) / value)
        cumulative += value
    raise ValueError('Missing posterior mass')


if __name__ == '__main__':
    low, step, counts = histogram('fig4_ROIfit.C')
    assert len(counts) == 44 and sum(counts) == 3504
    print(f'{len(counts)} bins of {step:g} keV in [{low:g}, {low+len(counts)*step:g}] keV: {sum(counts):.0f} events')
    low, step, masses = histogram('figS4_postDistr2.C')
    assert len(masses) == 5000 and isclose(sum(masses), 1., abs_tol=1e-6)
    rate_90 = quantile(low, step, masses, .90)          # in units of 10^-26 / yr
    half_life = log(2) / (rate_90 * 1e-26)
    crossing_bin = floor((rate_90 - low) / step)
    print(f'90% quantile {rate_90:.6f} x 10^-26/yr, within [{low+crossing_bin*step:.6f}, {low+(crossing_bin+1)*step:.6f}]')
    print(f'90% half-life lower bound {half_life/1e25:.6f} x 10^25 yr')
    assert round(rate_90, 1) == 2.0 and round(half_life / 1e25, 1) == 3.5
