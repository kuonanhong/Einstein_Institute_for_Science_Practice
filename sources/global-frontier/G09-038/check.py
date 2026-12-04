"""依兩端峰位核對波長與能量的平均壓力靈敏度

Pressure-induced fluorescence enhancement and highly sensitive colour change of anthracene-introduced phenacene derivatives in solid state
https://doi.org/10.1039/D6TC01401A
"""
hc = 6.62607015e-34 * 299792458 / 1.602176634e-19 * 1e9
blue, yellow, pressure = 458, 589, 3.5
shift = hc/yellow - hc/blue
assert round(shift, 3) == -0.602
print(f"{(yellow-blue)/pressure:.4f} nm/GPa, {shift:.5f} eV, {shift/pressure:.5f} eV/GPa, illustrative slope ratio {(yellow/blue)**2:.4f}")
