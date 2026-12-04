"""韋伯怎樣用多條譜線固定 GN-z11 的紅移，再量出萊曼 α 的速度偏移？
由作者的速度偏移換得約 26.11 Å，等效紅移增量約 0.02148。
依據 https://doi.org/10.1051/0004-6361/202346159 與作者稿 2302.07256v2。"""

factor = 1 + 10.603
reference = 1215.67 * factor
fraction = 555 / 299792.458
assert 26 < reference * fraction < 27
print(reference, reference * fraction, factor * fraction)
