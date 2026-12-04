"""紅移 6.30 的類星體如何得到百億太陽質量？
由光度重算極限質量 1.2875×10¹⁰ 個太陽質量，按寬線質量算得愛丁頓比約 1.038。
依據 https://doi.org/10.1038/nature14241 與作者稿 1502.07418v2。"""

luminosity = 5.15 * 3.15e47
mass = luminosity / 1.26e38
ratio = mass / 1.24e10
assert round(mass / 1e10, 1) == 1.3
print(luminosity, mass, ratio)
