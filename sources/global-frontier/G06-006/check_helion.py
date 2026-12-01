"""Reconstruct the published 2S-2P level combinations in Science 388, 854.

The three measured transition energies are Eqs. (5)-(7), in meV.
Uses NumPy. The weights use the rounded, statistics-dominated line errors.
"""
import numpy as np

energies = np.array([1435.951, 1293.759, 1285.425])
errors = np.array([0.081, 0.086, 0.081])
offsets = np.array([-9.23945, 15.05305, -14.80851])
design = np.array([[1, -0.25, 1], [1, 0.75, 1], [1, -0.25, 0]])
levels = np.linalg.solve(design, energies - offsets)
print('Unconstrained LS, HFS, FS (meV):', *[f'{v:.6f}' for v in levels])
# Three displayed decimal places in the inputs and published levels.
# The largest residual is 0.00106 meV for FS.
assert np.allclose(levels, [1258.612, -166.485, 144.958], atol=0.0015, rtol=0)

# For the improved fit, subtract the 2P fine structure wherever it occurs.
fine_structure, fine_error = 144.979, 0.005
weighted = design[:, :2] / errors[:, None]
unmix = np.linalg.pinv(weighted) / errors  # maps unweighted observations to LS,HFS
improved = unmix @ (energies - offsets - fine_structure * design[:, 2])
line_error = np.sqrt(np.diag(unmix @ np.diag(errors**2) @ unmix.T))
fine_contribution = np.abs(unmix @ design[:, 2]) * fine_error
print(f'Constrained LS: {improved[0]:.6f} +/- {line_error[0]:.6f}'
      f' (lines) +/- {fine_contribution[0]:.6f} (FS) meV')
assert abs(improved[0] - 1258.598) < 0.001

point, structure, slope = 1644.348, 15.499, 103.383
radius = np.sqrt((point + structure - improved[0]) / slope)
sensitivity = 1 / (2 * slope * radius)
exp_error = sensitivity * line_error[0]
theory_error = np.sqrt((sensitivity * np.linalg.norm([0.378, 0.008, fine_contribution[0]]))**2
                       + (radius * 0.001 / (2 * slope))**2)
print(f'Helion rms charge radius {radius:.7f} +/- {exp_error:.7f}'
      f' (experiment) +/- {theory_error:.7f} (theory) fm')
print(f'Total uncertainty: {np.hypot(exp_error, theory_error):.7f} fm')
assert abs(radius - 1.97007) < 0.00001
assert abs(np.hypot(exp_error, theory_error) - 0.00094) < 0.00001
