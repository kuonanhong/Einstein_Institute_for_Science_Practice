"""由論文兩個場週期估有效環面積及半週期偏移

Observation of the crossover from quantum fluxoid to half-quantum fluxoid in a chiral superconducting device
https://doi.org/10.1126/sciadv.adw6625
"""
flux = 6.62607015e-34 / (2 * 1.602176634e-19)
areas = [flux / (period * 1e-3) * 1e12 for period in (0.96, 0.84)]
assert [round(a, 2) for a in areas] == [2.15, 2.46]
print("Effective areas (um^2):", [round(a, 4) for a in areas], "Bi/Ni half-period (mT):", 0.96/2)
