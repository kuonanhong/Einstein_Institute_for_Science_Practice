"""Check the Fig. 5 theoretical diameter-density slopes (Chandrakar et al., 2024)."""
from fractions import Fraction
from math import isclose


def diameter_slope(lam):
    gamma = Fraction(2 + lam, 3)  # degree of the kernel in droplet volume
    volume_slope = -(3 + gamma) / 2
    return 3 * volume_slope + 2  # Jacobian dv/dD is proportional to D squared


def main():
    for label, lam, target in [
        ("Saffman-Turner", 1, -4),
        ("gravity", 2, Fraction(-9, 2)),
        ("observed-tail equivalent kernel", 4, Fraction(-11, 2)),
    ]:
        slope = diameter_slope(lam)
        ratio_linear = 2 ** float(slope)
        ratio_log = 2 ** float(slope + 1)
        assert slope == target and isclose(ratio_log, 2 * ratio_linear)
        print(f"{label}: exponent {slope}, double-D ratios per dD {ratio_linear:.9f}, per dlnD {ratio_log:.9f}")


if __name__ == "__main__":
    main()
