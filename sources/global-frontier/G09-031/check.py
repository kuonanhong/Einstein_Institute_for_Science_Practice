"""核對測站組合數、頻率範圍與名義格距

In-phase variation along the Nankai trough in the ocean bottom temperature records of DONET
https://doi.org/10.1007/s10872-025-00770-y
"""
from math import comb

assert (comb(41, 2), comb(40, 2)) == (820, 780)
print(f"820 pairs; 780 retained. Band {1/120:.6f}–{1/25:.6f} cycles/day, spacing {1/352:.6f}.")
