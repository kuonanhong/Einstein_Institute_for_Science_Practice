"""三個複本徵值相遇，怎樣證明只有一個本徵向量？
擾動放大千倍，標準形的譜半徑放大十倍。沿連續分支三圈才復原。
依據 https://doi.org/10.1038/s41467-025-62573-5 與公開全文 https://pmc.ncbi.nlm.nih.gov/articles/PMC12343828/。圖 1 譜、圖 2 態、圖 3 淬火。另讀文末內禀 Liouvillian 例外點的討論。。"""

from cmath import exp,pi
for eps in (1e-6,1e-3):
    z=[eps**(1/3)*exp(2j*pi*j/3) for j in range(4)]
    assert all(abs(x**3-eps)<1e-12 for x in z)
    assert abs(z[3]-z[0])<1e-12<abs(z[1]-z[0])
    print(eps,z)
assert abs((1e-3/1e-6)**(1/3)-10)<1e-12
