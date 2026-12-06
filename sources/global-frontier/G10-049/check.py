"""八公分薄膜的靜壓靈敏度如何約束面張力？
徑厚比為百萬。條件推算的張力在中心與平均讀出下分別為 0.8 與 0.4 N/m。
依據 https://doi.org/10.1038/s41467-026-72771-4 與公開全文 https://pmc.ncbi.nlm.nih.gov/articles/PMC13357591/。圖 1 幾何模型、圖 3b 壓差位移斜率、圖 4 動態訊噪。先查量的是中心或面積平均。。"""

a=.04
s=500e-6
assert round(2*a/80e-9)==1000000
for factor,target in [(1,.8),(2,.4)]:
    tension=a*a/(4*factor*s)
    assert abs(tension-target)<1e-12
    print(factor,tension)
