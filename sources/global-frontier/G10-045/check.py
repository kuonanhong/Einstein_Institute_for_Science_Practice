"""十二公里離子光子連線，記憶等得到成功訊號嗎？
平均等待約 234 ms，模型給出 366 ms 內成功約 79.1%，平均剩餘相干約 0.610。
依據 https://doi.org/10.1038/s41467-025-67311-5 與公開全文 https://pmc.ncbi.nlm.nih.gov/articles/PMC12820163/。圖 3 短距離多工、圖 4 記憶相干、圖 6 長光纖。勿把短距離計數率代入長距離結果。。"""

from math import exp
r=4.28
assert round(1000/r)==234
for t in (.355,.366,.377):
    p=1-exp(-r*t)
    c=r*t/(1+r*t)
    assert c>exp(-1/(r*t))
    if t==.366: assert .79<p<.792 and .609<c<.612
    print(1/r,t,p,c)
