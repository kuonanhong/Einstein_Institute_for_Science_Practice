"""Recompute two Table 1 closure checks in Nunota et al., ApJ 979, 123."""
import json
import math

# Table 1 central values: tau [10^-6], Gamma [10^-6 star^-1 yr^-1], <t_E> [d].
FIELDS = {"gb1": (1.68, 12.86, 29.47), "gb9": (2.19, 21.63, 22.86)}


def mean_days(tau, rate):
    return 365.25 * (2 / math.pi) * (tau / rate) * (1.06 / 1.09)


def field_check(field, tau, rate, published_days):
    value = mean_days(tau, rate)
    # Each printed tau and rate has a last place of 0.01. The ratio grows
    # with tau and decreases with rate. These are rounding bounds, not a CI.
    lower = mean_days(tau - .005, rate + .005)
    upper = mean_days(tau + .005, rate - .005)
    if not (lower <= published_days + .005 and upper >= published_days - .005):
        raise ValueError(f"{field}: discrepancy exceeds reported rounding precision")
    return {"field": field, "calculated_days": round(value, 3),
            "table_days": published_days, "rounding_interval_days": [round(lower, 3), round(upper, 3)]}


if __name__ == "__main__":
    print(json.dumps([field_check(field, *row) for field, row in FIELDS.items()], indent=2))
