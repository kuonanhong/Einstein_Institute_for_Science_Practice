"""從動量峰辨認維度跨越時，有限視窗會製造什麼偏差？
解析度寬度等於真實寬度時，中央比例由 0.683 降到 0.520。
依據 https://doi.org/10.1038/s41467-026-71881-3 與公開全文 https://pmc.ncbi.nlm.nih.gov/articles/PMC13254326/。正文式 1 的方向零動量比例與圖 1、2 的轉折判讀。圖 2 使用初始溫度標示不同面板。。"""

from math import erf,sqrt
for k,s,target in [(1,0,.68269),(1,1,.52050),(.5,0,.38292)]:
    f=erf(k/sqrt(2*(1+s*s)))
    assert abs(f-target)<1e-5
    print(k,s,f)
