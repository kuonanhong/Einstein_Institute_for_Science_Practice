"""縮短光子泵浦晶片時，怎麼區分共振轉移與沿途跟隨？
理想共振對照在 40、60 mm 的轉移率分別為 1、0.5。
依據 https://doi.org/10.1038/s41467-025-67693-6 與公開全文 https://pmc.ncbi.nlm.nih.gov/articles/PMC12847713/。圖 1 邊緣模與基底、圖 2 的 40 和 60 mm 樣品、圖 3 波長掃描。。"""

from math import pi,sin
k=pi/80
for length,target in [(40,1),(60,.5)]:
    prob=sin(k*length)**2
    assert abs(prob-target)<1e-12
    print(length,prob)
