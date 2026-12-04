"""擴散取樣為何能跳過許多小步？從半對數訊噪比推導 DPM-Solver
教學例得到 1.8。論文兩個 FID 相差 1.83，較低值相對下降約 38.94%。
依據 https://proceedings.neurips.cc/paper_files/paper/2022/hash/260a14acce2a89dad36adc8eefe7c59e-Abstract-Conference.html 與作者稿 2206.00927v3。"""

from math import log, expm1, isclose

x = 2 - 0.5 * expm1(log(2)) * 0.4
assert isclose(x, 1.8)
print(x, 4.70 - 2.87, 100 * (1 - 2.87 / 4.70))
