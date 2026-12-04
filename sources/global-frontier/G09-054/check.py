"""GW231123 的兩個黑洞有多重？先分清源端與探測器的時間尺度
兩個中心值相加為 238 個太陽質量。對應探測器總質量約 333.2 個太陽質量，對稱質量比約 0.244。
依據 https://doi.org/10.3847/2041-8213/ae0c9c 與作者稿 2507.08219v3。"""

from math import isclose

m1, m2, z = 137, 101, 0.40
total = m1 + m2
eta = m1 * m2 / total**2
chirp = total * eta**0.6
assert eta <= 0.25 and isclose((1+z)*total, 333.2)
print(total, eta, chirp, (1+z)*total, (1+z)*chirp)
