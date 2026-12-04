"""FAST 毫秒射電暴能量出恆星黑子上空的磁場梯度嗎？
基頻場強約 357–536 G。取 1.25 GHz 和示例速度，得到沿路徑尺度約 4688 km。
依據 https://doi.org/10.1126/sciadv.adw6116 與作者稿 2510.17547v1。"""

fields = [[f/(2.80*n) for f in (1000, 1500)] for n in (1, 2)]
scale_km = 30000 * 1.25 / 8
assert fields[0][0] == 2 * fields[1][0]
print(fields, scale_km)
