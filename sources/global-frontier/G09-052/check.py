"""韋伯把造父變星看得更清楚，能解釋哈伯常數差異嗎？
0.03 星等對應約 1.39% 的距離變動。示例所需修正約 0.173 星等。
依據 https://doi.org/10.3847/2041-8213/ad1ddd 與作者稿 2401.04773v1。"""

from math import log10, isclose

shift = 5 * log10(73 / 67.4)
assert isclose(73 / 10**(shift / 5), 67.4)
print(100 * (10**(0.03 / 5) - 1), shift)
