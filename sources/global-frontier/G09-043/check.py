"""TimesNet 把時間折成平面後，卷積看見了什麼？
教學例補三點。Traffic 上 TimesNet 的 MSE 比 FEDformer 高 0.010，MAE 低 0.040，兩個指標的排序相反。
依據 https://openreview.net/forum?id=ju_Uqw384Oq 與作者稿 2210.02186v3。"""

from math import ceil

length, frequency = 97, 4
period = ceil(length / frequency)
rows = ceil(length / period)
padding = period * rows - length
assert (period, rows, padding) == (25, 4, 3)
print(padding, round(0.620 - 0.610, 3), round(0.336 - 0.376, 3))
