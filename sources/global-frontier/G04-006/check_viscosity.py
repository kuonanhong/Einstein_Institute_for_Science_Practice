"""Check Fig. 4 against Cáceres et al.'s source data. Requires openpyxl."""
from decimal import Decimal, ROUND_HALF_UP
from hashlib import md5
from pathlib import Path
from statistics import mean
from openpyxl import load_workbook

path = Path(__file__).with_name("source-data.xlsx")
if md5(path.read_bytes()).hexdigest() != "45635147a4cf9f1dbca2c837bcc9208e":
    raise ValueError("Expected figshare v1, file 43925244")
book = load_workbook(path, data_only=True, read_only=True)
try:
    mp = list(book["Fig. 4 Viscosity MP"].values)
    if mp[3][3] != "log viscosity (viscosity in Pa s)":
        raise ValueError("Unexpected micro-penetration sheet header")
    valid = [Decimal(str(log_eta)) for _, initial_rate, temp, log_eta, error
             in mp[5:10] if temp == 875 and isinstance(log_eta, (int, float))]
    if len(valid) != 2:
        raise ValueError("Expected two numeric controlled-cooling records at 875 C")
    average = mean(valid)
    displayed = average.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    assert displayed == Decimal("9.12")
    print(f"875 C, valid controlled-cooling log10 viscosity values: {valid[0]}, {valid[1]}")
    print(f"Mean log10 viscosity: {average} -> {displayed} (published 9.12)")
    print(f"Excess over published residual melt fit (8.99): {average - Decimal('8.99'):.3f} log10 units")
    print(f"Bulk vs published initial melt fit (8.15): {10**float(average-Decimal('8.15')):.3f} times")
finally:
    book.close()
