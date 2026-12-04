"""核對棒區質量收支的中央值與上下端點

Large gas inflow driven by a matured galactic bar in the early Universe
https://doi.org/10.1038/s41586-025-08914-2
"""
inflow = [579 - 174, 579, 579 + 188]
formation = 500
balance = [rate - formation for rate in inflow]
assert balance == [-95, 79, 267]
print("Net supply (solar masses/year):", balance, "ratios:", [v / formation for v in inflow])
