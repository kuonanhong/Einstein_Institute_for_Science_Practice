"""從作者稿的 Q 範圍計算薄盤線性增長率

Primordial rotating disk composed of at least 15 dense star-forming clumps at cosmic dawn
https://doi.org/10.1038/s41550-025-02592-w
"""
from math import sqrt

for q in (0.2, 0.3):
    growth = sqrt(q**-2 - 1)
    assert 3.17 < growth < 4.91
    print(f"Q={q}, growth/kappa={growth:.5f}")
