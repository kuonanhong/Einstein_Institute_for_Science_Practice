"""由圖 4 正文上界重算兩軌重輕能量比，另測試純輕漏量情境。

Extreme dominance of Earth-origin heavy ions in the intense ring current near the Earth during the May 2024 super geomagnetic storm
https://doi.org/10.1126/sciadv.aee1069
"""
for orbit,b in [(2,.14),(3,.32)]:
 h=1-b;u=2*h-1
 assert abs(h/(1+u)-.5)<1e-12 and h/b>2
 print(orbit,'heavy lower bound, ratio bound, missing light threshold (limiting case)',round(h,3),round(h/b,4),round(u,3))
