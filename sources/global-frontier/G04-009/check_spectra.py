"""Check Oketani et al., Fig. 3a and Fig. S7 from the Figshare v1 workbooks.
Requires Python 3 and openpyxl. Read-only; keep both original files beside this script.
"""
from hashlib import sha256
from pathlib import Path
from openpyxl import load_workbook

root = Path(__file__).resolve().parent


def series(name, expected_hash, x_heading, y_heading):
    path = root / name
    if sha256(path.read_bytes()).hexdigest() != expected_hash:
        raise ValueError(f"Not the pinned version of {name}")
    workbook = load_workbook(path, read_only=True, data_only=True)
    try:
        rows = workbook["Sheet1"].values
        headers = next(rows)
        xi, yi = headers.index(x_heading), headers.index(y_heading)
        return [(r[xi], r[yi]) for r in rows if isinstance(r[xi], (int, float)) and isinstance(r[yi], (int, float))]
    finally:
        workbook.close()


spectra_hash = "d09c30e6da4d303d8b56bbaf9174d2dff16eb814b9fa945ede257f49707442e5"
thermal_hash = "505c7fc8d7fb5d27d6f6006189331a8c352ad7a8792b2b0a726cc949ea47c50c"
for label in ("Risomer", "Sisomer", "Risomer_afterST", "Sisomer_afterST"):
    suffix = "glum_FormI_" + label
    pairs = series("FigureS7_CPLproperties.xlsx", spectra_hash, "Wavelength_" + suffix, "Intensity_" + suffix)
    matches = [g for wavelength, g in pairs if wavelength == 500]
    if len(matches) != 1:
        raise ValueError("Expected one value at 500 nm")
    print(f"g_lum at 500 nm, {label}: {matches[0]:+.9f}")
    if label == "Risomer":
        assert format(matches[0], ".2g") == "0.00089"

dsc = series("Figure3a_DSC.xlsx", thermal_hash, "Temp_FormII_1st", "FormII_1st")
window = [(temp, flow) for temp, flow in dsc if 145 <= temp <= 175]
peak, flow = min(window, key=lambda point: point[1])
print(f"DSC II first heating, 145–175 deg C window: minimum {flow:.6f} at {peak:.3f} deg C; published marker 159 deg C")
assert abs(peak - 162.138) < 1e-4
