"""量子反常霍爾平台上，電阻與電導為何差了一點？
以取整橫向值算得 gₓᵧ 約 0.9905，霍爾角約 84.4°。保留與原文平台相差約 0.0035 的結果。
依據 https://doi.org/10.1126/science.1234414 與作者稿 1605.08829。"""

from math import atan2, degrees

x, y = 0.098, 1.0
hall = y / (x*x + y*y)
angle = degrees(atan2(y, x))
assert round(angle, 1) == 84.4
print(hall, angle, hall - 0.987)
