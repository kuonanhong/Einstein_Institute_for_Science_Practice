"""兩顆小紅點同時發出強 X 光，足以證明它們正在變成類星體嗎？
依作者稿重算觀測光度比為 3.423。若第二源多承受 ln 2 的光深，模型中的內禀比為 6.846。
依據 https://doi.org/10.1038/s41550-026-02885-8 與作者稿 2512.02096v1。"""

from math import exp, log, isclose

observed = 8.9e44 / 2.6e44
intrinsic = observed * exp(log(2))
assert isclose(intrinsic, 2 * observed)
print(observed, intrinsic)
