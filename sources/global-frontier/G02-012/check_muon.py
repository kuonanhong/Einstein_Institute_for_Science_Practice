"""Independently evaluate published summary tables. Run with Python 3, offline.

Inputs: Muon g-2 Collaboration, https://arxiv.org/html/2606.17323v1
Tables 27–28, Eq. (61); https://doi.org/10.1103/7clf-sm2v, Table II,
Eq. (2) and constants in its footnote. The event stream is not an input.
"""
import json
from math import hypot, sqrt


def whiten(matrix, vector):
    """Solve Lx = vector, where L Lᵀ is the positive-definite matrix."""
    n = len(vector)
    lower = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            residual = matrix[i][j] - sum(lower[i][k] * lower[j][k] for k in range(j))
            lower[i][j] = sqrt(residual) if i == j else residual / lower[j][j]
    transformed = []
    for i in range(n):
        rest = sum(lower[i][j] * transformed[j] for j in range(i))
        transformed.append((vector[i] - rest) / lower[i][i])
    return transformed


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def run():
    # Coordinates are offsets in units of 10^-11 from 0.00370730000.
    values = [43, 126, 90, 148]
    errors = [73, 94, 96, 107]
    correlations = [
        [1, .116, .115, .103],
        [.116, 1, .086, .077],
        [.115, .086, 1, .076],
        [.103, .077, .076, 1],
    ]
    covariance = [[r * errors[i] * errors[j] for j, r in enumerate(row)]
                  for i, row in enumerate(correlations)]
    design = whiten(covariance, [1] * len(values))
    signal = whiten(covariance, values)
    precision = dot(design, design)
    offset = dot(design, signal) / precision
    chi2 = sum((value - offset * weight)**2 for value, weight in zip(signal, design))

    # The six-run row is a separate, already-combined input from Table II.
    ratio = (370730000 + 88) * 1e-11
    moment_ratio = 1.5209931551e-3
    mass_ratio = 206.7682827
    anomaly = ratio * moment_ratio * mass_ratio
    rel_error = hypot(36e-11 / ratio, 29e-11 / ratio,
                      6.2e-12 / moment_ratio, 4.6e-6 / mass_ratio)
    return {
        'four_subsets': {'ratio_offset_in_1e-11': offset,
                         'standard_error_in_1e-11': 1 / sqrt(precision),
                         'chi_squared': chi2, 'degrees_of_freedom': len(values) - 1},
        'six_run_conversion': {'anomaly_in_1e-12': anomaly * 1e12,
                               'standard_error_in_1e-12': anomaly * rel_error * 1e12,
                               'relative_error_ppb': rel_error * 1e9},
    }


if __name__ == '__main__':
    result = run()
    print(json.dumps(result, indent=2))
    combined = result['six_run_conversion']
    # These three outputs have integer precision in the published six-run result.
    observed = [round(value) for value in combined.values()]
    if observed != [1165920705, 148, 127]:
        raise SystemExit('Six-run table conversion differs at the published precision.')
