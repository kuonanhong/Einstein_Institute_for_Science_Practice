"""核對觀測頻率、兩種速度窗的訊噪比與柱密度比

Upper Limit on HF(1–0) Absorption in a Dusty Star-forming Galaxy at z = 6: Constraints on Early Fluorine Enrichment
https://doi.org/10.3847/2041-8213/ae36a2
"""
frequency = 1232.48 / 7.024
ratio = 6e14 / 2.7e23
assert abs(frequency - 175.47) < 0.01 and 2.2e-9 < ratio < 2.23e-9
print(f"{frequency:.3f} GHz, S/N {43/20:.2f} and {97/17:.2f}, HF/H2 limit {ratio:.4g}")
