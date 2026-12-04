"""用相同產率的兩個教學模型檢查速率可辨識性

High quantum yield NIR emission via charge transfer states in buckybowl-TPA based D–A systems
https://doi.org/10.1039/D5QM00818B
"""
from math import isclose

single = 0.66
a, d, back, forward, fluorescence, phosphorescence = 1, 1, 0, 0.4, 0.5, 0.4
assert a >= fluorescence + forward and d >= phosphorescence + back
dual = (fluorescence*d + phosphorescence*forward) / (a*d - back*forward)
assert isclose(dual, single)
print(f"Illustrative yields {single:.2f}, {dual:.2f}. Single-state rate ratio {single/(1-single):.4f}")
