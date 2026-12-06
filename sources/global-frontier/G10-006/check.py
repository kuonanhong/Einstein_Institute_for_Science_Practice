"""以公開壽命及暗計數率換算速率比、條件式新增占比與一筆背景的平均開窗時間。未重擬讀出保真度。

來源 10.1038/s41467-026-77060-8，圖 2–4 的壽命、計數分布及核自旋操控。算例範圍見同目錄 manifest.json。
"""

bulk_ms, cavity_ms = 11.4, 0.12
gain = bulk_ms / cavity_ms
# The extra fraction assumes no change in any of the original decay channels.
extra_fraction = 1 - 1 / gain
dark_rate_hz = 43.9
time_one_ms = 1000 / dark_rate_hz
print(f"總衰減率比 {gain:.1f}，假設其餘通道不變時新增占比 {extra_fraction:.2%}，平均一筆暗計數需開窗 {time_one_ms:.2f} ms")
