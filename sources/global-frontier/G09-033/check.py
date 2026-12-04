"""以兩個假設脈寬檢查等能量脈衝的峰溫差

Ultrafast time-resolved observation of non-thermal current-induced switching in an antiferromagnetic Weyl semimetal
https://doi.org/10.1038/s41563-025-02402-8
"""
from math import expm1

short, long = [-expm1(-x)/x for x in (0.1, 1)]
assert 1.50 < short / long < 1.51
print(f"Illustrative normalized peaks {short:.5f}, {long:.5f}; ratio {short/long:.4f}")
