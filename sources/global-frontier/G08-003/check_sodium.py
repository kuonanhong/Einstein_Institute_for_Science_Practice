"""Check Lin et al. Fig. 1b/g and 3g offline, or reread the two publisher workbooks."""
import argparse
from hashlib import sha256
import json
from math import log, fsum, isclose
from pathlib import Path
from statistics import mean
from xml.etree import ElementTree as ET
from zipfile import ZipFile


FOLDER = Path(__file__).resolve().parent
KB = 8.617333262145e-5  # eV/K
NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
EXPECTED_HASHES = (
    "0248e6dff8668714533f6c20144b0a4d0830b1df9210c746e9a865b50da20c21",
    "01f343ed738fc21964378a1912d56145b014bf51e87ab2c9fb3247c88625148a",
)


def numeric_rows(archive, sheet_number):
    """These version-pinned sheets have plain numeric values after their header."""
    name = f"xl/worksheets/sheet{sheet_number}.xml"
    root = ET.fromstring(archive.read(name))
    for row in root.findall(".//m:row", NS):
        values = {}
        for cell in row.findall("m:c", NS):
            value = cell.find("m:v", NS)
            if value is not None and value.text is not None and cell.get("t") in (None, "n"):
                column = cell.get("r").rstrip("0123456789")
                values[column] = float(value.text)
        if values:
            yield values


def read_authors(fig1, fig3):
    for file, expected in zip((fig1, fig3), EXPECTED_HASHES):
        if sha256(file.read_bytes()).hexdigest() != expected:
            raise ValueError(f"Unexpected version of {file.name}")
    with ZipFile(fig1) as book:
        series = []
        for row in numeric_rows(book, 2):  # Figure 1b
            if "A" in row and "D" in row:  # 1000/T, measured x=1.0 conductivity
                temp = 1000 / row["A"]
                series.append([temp, log(temp * row["D"])])
        # Figure 1g order (sheet rows 2–4): NZOC, NHOC, NTOC
        room = [100 * row["B"] for row in numeric_rows(book, 7)]
    with ZipFile(fig3) as book:
        cycles = list(numeric_rows(book, 6))  # Figure 3g, 700 individual cycles
    if [r["A"] for r in cycles] != list(range(1, 701)):
        raise ValueError("The cycling indices must run exactly from 1 to 700")
    return (
        {"T_K_and_log_sigmaT": series, "sigma_S_per_m_Zr_Hf_Ta": room},
        {"cycle_count": len(cycles), "discharge_C_per_g_first_last":
         [3.6 * cycles[i]["C"] for i in (0, -1)],
         "sum_efficiency_in_percent": fsum(row["D"] for row in cycles)},
    )


def barrier(x, y):
    slope = fsum((a - mean(x)) * (b - mean(y)) for a, b in zip(x, y)) / fsum(
        (a - mean(x)) ** 2 for a in x)
    return -1000 * KB * slope


def verify(transport, cycle):
    temperatures, log_sigma_t = zip(*transport["T_K_and_log_sigmaT"])
    assert len(temperatures) == 10 and len(set(temperatures)) == 10
    x = [1000 / t for t in temperatures]
    ea = barrier(x, log_sigma_t)
    ea_bare = barrier(x, [y - log(t) for y, t in zip(log_sigma_t, temperatures)])
    zr, hf, ta = transport["sigma_S_per_m_Zr_Hf_Ta"]
    first, last = cycle["discharge_C_per_g_first_last"]
    retained = 100 * last / first
    efficiency = cycle["sum_efficiency_in_percent"] / cycle["cycle_count"]
    print(f"Conductivity Zr/Hf/Ta (mS/cm): {10*zr:.5f}, {10*hf:.5f}, {10*ta:.5f}")
    print(f"Ta/Hf conductivity ratio: {ta/hf:.5f}")
    print(f"NHOC OLS from ten points: Ea(ln(sigma*T))={ea:.5f} eV; "
          f"Ea(ln(sigma))={ea_bare:.5f} eV; delta from reported 0.36={ea-0.36:+.5f} eV")
    print(f"NHOC discharge (mAh/g), first/last: {first/3.6:.1f}, {last/3.6:.1f}")
    print(f"{cycle['cycle_count']} cycles, retention={retained:.4f}%, "
          f"mean per-cycle Coulombic efficiency={efficiency:.4f}%")
    assert isclose(ta/hf, 3.93052, abs_tol=0.00001)
    assert isclose(ea, 0.367115, abs_tol=0.000001)
    assert round(retained) == 78 and cycle["cycle_count"] == 700
    assert isclose(efficiency, 99.96386, abs_tol=0.00001)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workbooks", nargs=2, type=Path, metavar=("FIG1.xlsx", "FIG3.xlsx"))
    args = parser.parse_args()
    local = tuple(json.loads((FOLDER / name).read_text()) for name in
                  ("transport_summary.json", "cycle_summary.json"))
    if args.workbooks:
        calculated = read_authors(*args.workbooks)
        for a, b in zip(calculated[0]["T_K_and_log_sigmaT"], local[0]["T_K_and_log_sigmaT"]):
            assert all(isclose(left, right, rel_tol=1e-12) for left, right in zip(a, b))
        assert len(calculated[0]["T_K_and_log_sigmaT"]) == len(local[0]["T_K_and_log_sigmaT"])
        assert calculated[0]["sigma_S_per_m_Zr_Hf_Ta"] == local[0]["sigma_S_per_m_Zr_Hf_Ta"]
        assert calculated[1] == local[1]
        print("Both original workbook checksums and their curated numerical summaries match.")
        verify(*calculated)
    else:
        verify(*local)
