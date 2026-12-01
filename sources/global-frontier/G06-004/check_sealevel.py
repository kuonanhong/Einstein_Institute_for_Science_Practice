"""Fit h=c+b*t+0.5*a*t^2 to the satellite cycle means using Python 3."""
from math import isclose, fsum
from pathlib import Path
from statistics import mean

path = Path(__file__).with_name("GMSL_TPJAOS_5.1.txt")
with path.open() as stream:
    data = [list(map(float, line.split())) for line in stream if line.strip() and not line.startswith("HDR")]


def trajectory(end_year, column):
    rows = [row for row in data if 1993 <= row[2] < end_year and row[column-1] != 99900]
    x = [row[2] - 2008.5 for row in rows]
    y = [row[column-1] for row in rows]
    z = [t*t for t in x]
    # Regress y on 1, x and x^2 after centering all three variables.
    xm, ym, zm = mean(x), mean(y), mean(z)
    xc, yc, zc = ([v-m for v in col] for col, m in ((x,xm), (y,ym), (z,zm)))
    def dot(a, b):
        return fsum(i*j for i,j in zip(a,b))
    xx, xz, zz = dot(xc,xc), dot(xc,zc), dot(zc,zc)
    xy, zy = dot(xc,yc), dot(zc,yc)
    det = xx*zz - xz*xz
    b = (xy*zz - zy*xz)/det
    q = (xx*zy - xz*xy)/det
    return len(rows), b, 2*q


for end in range(2018, 2025):
    n, b, a = trajectory(end, 12)
    change = 30*b + 0.5*a*((2050-2008.5)**2 - (2020-2008.5)**2)
    print(f"through {end-1}, N={n}, b={b:.5f} mm/yr, a={a:.5f} mm/yr^2, 2020-2050={change:.2f} mm")
assert n == 1141 and isclose(a, 0.07665154, abs_tol=1e-7)
start, finish = (b + a*(year-2008.5) for year in (1993,2024))
print(f"endpoint derivatives {start:.5f} and {finish:.5f} mm/yr; ratio {finish/start:.4f}")
assert (round(start,1), round(finish,1), round(b,1), round(a,2)) == (2.1,4.5,3.3,0.08)
_, b_no_gia, a_no_gia = trajectory(2024, 13)
print(f"GIA effect on midpoint rate {b-b_no_gia:+.5f} mm/yr, on acceleration {a-a_no_gia:+.7f} mm/yr^2")
print(f"2020-2050 difference from article table 1: {change-169:+.2f} mm")
