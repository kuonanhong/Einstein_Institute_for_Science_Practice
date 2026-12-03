"""Re-fit the five ORY2 survey centres digitized from Hsu et al. (2026), Fig. 6.

Use Python 3 with the accompanying CSV. Pixel coordinates start at the upper
left of the PDF's original 3100 x 3765 image. See manifest.json for attribution.
"""
import csv
from math import fsum, hypot, log10
from pathlib import Path

# Pixel grid-line centres read independently of the black survey markers.
X_2022, X_2025 = 338.0, 3010.5
# Each component: pixel coordinate at 0 cm, second grid-line pixel, its value (cm).
AXES = {"east": (594.5, 166.5, 20), "north": (1104, 1492.5, -20),
        "up": (2001, 2571.5, -60)}
PUBLISHED_STEP_CM = {"east": 9.1, "north": -12.3, "up": 52.9}


def weighted_mean(values, weights):
    return fsum(value * weight for value, weight in zip(values, weights)) / fsum(weights)


def estimate_step(times, positions, stages, weights):
    # y_i = alpha_group + velocity*t_i. Within-group centring removes both intercepts.
    groups = {}
    for stage in ("before", "after"):
        subset = [i for i, label in enumerate(stages) if label == stage]
        w = [weights[i] for i in subset]
        groups[stage] = (weighted_mean([times[i] for i in subset], w),
                         weighted_mean([positions[i] for i in subset], w))
    t_c = [t - groups[s][0] for t, s in zip(times, stages)]
    y_c = [y - groups[s][1] for y, s in zip(positions, stages)]
    numerator = fsum(w * t * y for w, t, y in zip(weights, t_c, y_c))
    denominator = fsum(w * t * t for w, t in zip(weights, t_c))
    velocity = numerator / denominator
    elapsed = groups["after"][0] - groups["before"][0]
    raw_difference = groups["after"][1] - groups["before"][1]
    return velocity, raw_difference, raw_difference - velocity * elapsed


def main():
    with Path(__file__).with_name("figure6-centres.csv").open() as file:
        surveys = list(csv.DictReader(file))
    stages = [row["stage"] for row in surveys]
    assert stages == ["before"] * 3 + ["after"] * 2
    times = [2022 + 3 * (float(row["x_px"]) - X_2022) / (X_2025 - X_2022) for row in surveys]
    assert all(a < b for a, b in zip(times, times[1:]))
    for direction, (origin, tick, value) in AXES.items():
        positions = [(float(row[f"{direction}_y_px"]) - origin) * value / (tick - origin)
                     for row in surveys]
        errors = [float(row[f"{direction}_err_px"]) * abs(value / (tick - origin))
                  for row in surveys]
        assert all(error > 0 for error in errors)
        weights = [1 / error**2 for error in errors]
        velocity, _, step = estimate_step(times, positions, stages, weights)
        _, raw, equal_step = estimate_step(times, positions, stages, [1] * len(times))
        delta = step - PUBLISHED_STEP_CM[direction]
        print(f"{direction}: unweighted mean difference {raw:+.3f} cm, equal-weight trend-adjusted "
              f"step {equal_step:+.3f} cm, weighted trend {velocity:+.3f} cm/yr, "
              f"weighted step {step:+.3f} cm (fit minus paper {delta:+.3f} cm)")
        # Half-centimetre comparison tolerance for raster digitization, not a confidence interval.
        assert abs(delta) < 0.5

    # Moment releases and model predictions from pp. 8–9 of the author-distributed PDF.
    moments = [5.80e19, 6.47e19]
    magnitude = (log10(fsum(moments)) - 9.1) / 1.5
    assert round(magnitude, 2) == 7.33
    print(f"Total scalar moment {fsum(moments):.3e} N m; equivalent Mw {magnitude:.4f}")
    published_horizontal = hypot(PUBLISHED_STEP_CM["east"], PUBLISHED_STEP_CM["north"])
    print(f"Horizontal from rounded components: {published_horizontal:.3f} cm (paper: 15.27 cm)")
    for model, prediction in [("east-dipping", 15.21), ("west-dipping", 33.84),
                              ("conjugate", 33.95)]:
        residual = PUBLISHED_STEP_CM["up"] - prediction
        print(f"{model}: observed minus predicted uplift {residual:.2f} cm, "
              f"{residual / 13.5:.2f} times the published observational uncertainty")


if __name__ == "__main__":
    main()
