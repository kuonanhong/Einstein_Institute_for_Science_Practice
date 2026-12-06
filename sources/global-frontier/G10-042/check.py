"""霍爾電荷為何會隨頻率回到量子化值？
單極點外推得到 τ 約 12.3 ms，高頻同相約 0.9993。
依據 https://doi.org/10.1038/s41467-026-78306-1 與公開全文 https://pmc.ncbi.nlm.nih.gov/articles/PMC13816906/。圖 1 的感應電場、圖 3 耗散擬合、圖 4 低耗散頻掃。下列用集總漏電近似。。"""

from math import pi, sqrt
for y in (.65,.70,.75):
    tau=sqrt(y/(1-y))/(2*pi*19.7777)
    x=2*pi*477.777*tau
    h=1j*x/(1+1j*x)
    assert abs(h.real-abs(h)**2)<1e-12
    if y==.70: assert .9992<h.real<.9994
    print(y,tau,h)
