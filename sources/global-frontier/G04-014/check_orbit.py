"""Refit Gaia BH3 along-scan astrometry. Requires Python 3 and NumPy.

Source: ESA/gaia-bhthree, release c5c7165bd13ca7bdad0454719b10c5637b4b2d32.
Fit a Keplerian orbit plus five single-star parameters. Independent implementation.
"""
from pathlib import Path
import numpy as np

observations = np.loadtxt(Path(__file__).with_name("epochast.dat"))
rows = observations[observations[:, 7] != 1]
t = rows[:, 2] - 2457936.875
position, error, parallax_factor, angle = rows[:, 3:7].T
sine, cosine = np.sin(np.deg2rad(angle)), np.cos(np.deg2rad(angle))
single = np.column_stack([sine, cosine, parallax_factor, t*sine/365.25, t*cosine/365.25])


def linear_fit(design):
    coeff = np.linalg.lstsq(design / error[:, None], position / error, rcond=None)[0]
    return coeff, (design @ coeff - position) / error


def orbit_fit(elements):
    period, eccentricity, periastron = elements
    anomaly = 2*np.pi*(t-periastron)/period
    eccentric = anomaly.copy()
    for _ in range(20):
        change = (eccentric-eccentricity*np.sin(eccentric)-anomaly)/(1-eccentricity*np.cos(eccentric))
        eccentric -= change
        if max(abs(change)) < 1e-13:
            break
    x = np.cos(eccentric)-eccentricity
    y = np.sqrt(1-eccentricity**2)*np.sin(eccentric)
    return linear_fit(np.column_stack([single, cosine*x, sine*x, cosine*y, sine*y]))


def optimize(start):
    elements = np.array(start, dtype=float)
    steps = np.diag([0.05, 1e-6, 0.001])
    for _ in range(70):
        coeff, residual = orbit_fit(elements)
        # Differentiate residuals after re-solving all nine linear parameters.
        gradient = np.column_stack([(orbit_fit(elements+h)[1]-orbit_fit(elements-h)[1])/(2*max(h))
                                    for h in steps])
        delta = np.linalg.lstsq(gradient, -residual, rcond=None)[0]
        for scale in 0.5**np.arange(18):
            trial = elements + scale*delta
            if trial[0] > 0 and 0 <= trial[1] < 1:
                candidate = orbit_fit(trial)[1]
                if candidate @ candidate < residual @ residual:
                    elements = trial
                    break
        else:
            break
    return elements, orbit_fit(elements)


elements, (coeff, residual) = optimize([3600, 0.65, 250])
second, _ = optimize([5000, 0.80, 210])
if not np.allclose(elements, second, atol=1e-3, rtol=1e-6):
    raise RuntimeError("Orbital fits from independent starts disagree")
period, eccentricity, periastron = elements
major = np.linalg.svd(np.array([coeff[5:7], coeff[7:9]]), compute_uv=False)[0]
parallax = coeff[2]
mass_function = (major/parallax)**3 / (period/365.25)**2
low, high = mass_function, mass_function + 4
for _ in range(70):
    mass = (low + high)/2
    if mass**3/(mass+0.76)**2 < mass_function:
        low = mass
    else:
        high = mass
single_coeff, baseline = linear_fit(single)
print(f"Retained {len(t)} of {len(observations)} CCD samples")
print(f"Single-star parallax {single_coeff[2]:.5f} mas; chi2 {baseline @ baseline:.2f}")
print(f"Period {period:.3f} d, e {eccentricity:.6f}, periapsis JD {2457936.875+periastron:.3f}")
print(f"Parallax {parallax:.6f} mas, semimajor axis {major:.5f} mas, chi2 {residual @ residual:.2f}")
print(f"Mass function {mass_function:.5f}, companion {mass:.5f} solar masses")
# Tolerances refer to the printed notebook outputs, astrometry only.
if not (abs(period-4236) < 1 and abs(parallax-1.68081) < 0.00005 and
        abs(major-27.303) < 0.002 and abs(mass_function-31.87) < 0.01 and
        abs(mass-33.34) < 0.015 and abs(single_coeff[2]-0.71520) < 0.00002):
    raise ValueError("Difference from the reference notebook exceeds its displayed precision")

# An optional plot uses gnuplot's pngcairo terminal; the fit only needs NumPy.
if __name__ == "__main__":
    import argparse
    import subprocess

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", action="store_true", help="write gaia-bh3-residuals.png in the current directory")
    if parser.parse_args().plot:
        lines = [
            "set terminal pngcairo size 1080,780 font 'Helvetica,17'",
            "set output 'gaia-bh3-residuals.png'",
            "set multiplot layout 2,1 title 'Gaia BH3   |   Along-scan residuals' font ',24'",
            "set lmargin 10; set rmargin 3; set key off; set border 3; set tics nomirror",
            "set grid ytics lc rgb '#deded8'; set zeroaxis lc rgb '#50504e'",
            "set xrange [*:*]; set ylabel '(obs - fit) / error'",
        ]
        for model, values, color in [("Single-star model", -baseline, "#915231"),
                                     ("Keplerian orbit + single-star parameters", -residual, "#126775")]:
            if model.startswith("Keplerian"):
                lines.append("set xlabel 'Days relative to J2017.5 (TCB)'")
            lines.extend([f"set title '{model}'", f"plot '-' using 1:2 with points pt 7 ps 0.65 lc rgb '{color}'"])
            lines.extend(f"{time:.6f} {value:.9g}" for time, value in zip(t, values))
            lines.append("e")
        lines.extend(["unset multiplot", "unset output"])
        subprocess.run(["gnuplot"], input="\n".join(lines)+"\n", text=True, check=True)
