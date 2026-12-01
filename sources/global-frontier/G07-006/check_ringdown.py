"""Recalculate Huang et al., Figs. 1d and 3d (Python 3)."""
from math import fsum, log, log10, pi, sqrt
from pathlib import Path
from statistics import mean, pstdev


def check_ringdown():
    lines = Path(__file__).with_name("ringdown.txt").read_text().splitlines()
    marker = lines.index("==Data==")
    frequency = next(float(line.split()[1]) for line in lines[:marker]
                     if line.split()[:1] == ["drive_osc_freq"])
    trace = [tuple(map(float, line.split())) for line in lines[marker + 1:] if line.strip()]
    samples = [(t, log(voltage)) for t, voltage in trace if t < 200]
    times, logs = zip(*samples)
    t_bar, log_bar = mean(times), mean(logs)
    slope = fsum((t - t_bar) * (y - log_bar) for t, y in samples) / fsum(
        (t - t_bar)**2 for t in times)
    amplitude_lifetime = -1 / slope
    quality = pi * frequency * amplitude_lifetime
    linewidth = frequency / quality
    print(f"trace={len(trace)} fit={len(samples)} f_Hz={frequency:.1f} "
          f"tau_amplitude_s={amplitude_lifetime:.6f} Q={quality:.3f} "
          f"linewidth_mHz={1000*linewidth:.6f} delta_Q_vs_Fig1d={quality-1.82e8:+.3f}")
    if len(samples) != 6867 or not (1.915e8 < quality < 1.918e8):
        raise ValueError("Unexpected trace or slope in the figure 1 audit")


def read_spectrum(name):
    lines = Path(__file__).with_name(name).read_text().splitlines()
    marker = lines.index("==Data==")
    return [tuple(map(float, row.split())) for row in lines[marker + 1:] if row.strip()]


def check_squeezing():
    signal = read_spectrum("1270mV.txt")
    shot = read_spectrum("1270mV_SN.txt")
    dark = read_spectrum("Detector_gain3.txt")
    if not (len(shot) == len(dark) == len(signal)) or any(
        f != g or f != h for (f, _), (g, _), (h, _) in zip(signal, shot, dark)
    ):
        raise ValueError("Incompatible frequency axes")
    reference = mean(s - d for (f, s), (_, d) in zip(shot, dark) if 1.10e6 < f < 1.20e6)
    # Detector calibration used by the authors in Fig3/sqz.ipynb.
    correction = 1 + 3.108e-18 * (1270 - 25) * 1e-3 / 8.86e-16
    ratios = [(v - d) * correction / reference
              for (f, v), (_, d) in zip(signal, dark) if 1.1571e6 < f < 1.1633e6]
    ratio = mean(ratios)
    depth = 100 * (1 - ratio)
    depth_db = -10 * log10(ratio)
    print(f"bins={len(ratios)} variance_ratio={ratio:.9f} depth_pct={depth:.6f} "
          f"depth_db={depth_db:.6f} delta_percentage_points={depth - 22.2:+.6f} "
          f"delta_db={depth_db - 1.09:+.6f} spectral_SE={pstdev(ratios)/sqrt(len(ratios)):.6f}")
    if len(ratios) != 215 or round(depth, 1) != 22.2 or round(depth_db, 2) != 1.09:
        raise ValueError("Mismatch with the published squeezing depth")


if __name__ == "__main__":
    check_ringdown()
    check_squeezing()
