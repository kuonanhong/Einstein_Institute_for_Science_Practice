"""Recalculate CMS Tables 7, 8 and extract the common luminosity term in Fig. 5a."""
import json
import math
from pathlib import Path

# Table 7: measured fiducial cross section times branching fraction (nb),
# DYTurbo acceptance (%), and reported total times branching fraction (nb).
CHANNELS = {
    "Wplus": (5.428, 45.48, 11.93),
    "Wminus": (4.167, 47.06, 8.86),
    "W": (9.60, 46.15, 20.79),
    "Z": (0.764, 37.80, 2.021)
}
# Table 8: published fiducial and total ratios, with published input rounding.
RATIOS = [("Wplus", "Z", 7.105, 5.906), ("Wminus", "Z", 5.455, 4.382),
          ("W", "Z", 12.559, 10.288), ("Wplus", "Wminus", 1.303, 1.348)]


def main():
    total = {}
    for name, (fiducial, percent, reference) in CHANNELS.items():
        total[name] = fiducial / (percent / 100)
        print(f"{name} total: {total[name]:.5f} nb (paper {reference:g})")
        assert abs(total[name] / reference - 1) < 0.001
    for numerator, denominator, ref_fid, ref_total in RATIOS:
        fid_n, fid_d = CHANNELS[numerator][0], CHANNELS[denominator][0]
        fid_ratio = fid_n / fid_d
        total_ratio = total[numerator] / total[denominator]
        assert abs(fid_ratio - (fid_n/1.014)/(fid_d/1.014)) < 1e-12
        print(f"{numerator}/{denominator}: fid {fid_ratio:.5f} ({ref_fid:g}), total {total_ratio:.5f} ({ref_total:g})")
        assert max(abs(fid_ratio/ref_fid-1), abs(total_ratio/ref_total-1)) < 0.001
    table = json.loads(Path(__file__).with_name("hepdata_fig5a_v1.json").read_text())
    names = [header["name"] for header in table["headers"][1:]]
    for row in table["values"]:
        data = {names[v["group"]]: v for v in row["y"]}
        def error(key):
            v = data[key]
            return float(v["errors"][0]["symerror"]) / float(v["value"])
        lumi = math.sqrt(error("Measured incl. lumi unc.")**2 - error("Measured")**2)
        print(f'{row["x"][0]["value"]} implied luminosity uncertainty: {lumi:.3%} (paper 1.4%)')
        assert abs(lumi - 0.014) < 0.0006


if __name__ == "__main__":
    main()
