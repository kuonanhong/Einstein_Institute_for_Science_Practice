"""Recalculate ratios from Marsh et al., author preprint figs. 3, 4, and S4."""

# These are rounded figure summaries; no refit of the holographic images.
hopfield = 3.59
five_network_mean = 11.9
j1_rigid, j1_elastic = 14., 25.
hard_um, soft_um = 1.32, 1.82
enhancement = j1_elastic/hopfield
single_network_change = j1_elastic/j1_rigid
print(f"Mean across five 16-spin networks / Hopfield = {five_network_mean/hopfield:.4f}")
print(f"Elastic J1 / Hopfield = {enhancement:.4f}; elastic J1 / nominal J1 = {single_network_change:.4f}")
print(f"Center displacement: change {soft_um-hard_um:.2f} µm, ratio {soft_um/hard_um:.4f}")
assert round(enhancement) == 7
assert 1.7 < single_network_change < 1.9
