"""已核算圖三容量的碳質量換算及兩種材料的量級比。
Source links and scope: G10-025 in exports/global-G10.md. Python 3, standard library.
"""

s,clay=1.2,6.0  # micromol/g at about 0.2 kPa
swing=1.0  # laboratory change over about 70 degrees C
mg_C_per_kg=swing*1e-6*1000*12.011*1000
assert abs(mg_C_per_kg-12.011)<1e-10 and clay/s==5
print(mg_C_per_kg,clay/s)
