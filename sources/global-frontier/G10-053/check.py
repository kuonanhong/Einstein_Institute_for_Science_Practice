"""量子點可以循環散射幾百次，連續讀出百次還剩多少自旋？
GaAs 與 InGaAs 的百次未翻轉機率約 0.809 和 0.709，單次分支誤差約 0.023 和 0.033 個百分點。
依據 https://doi.org/10.1038/s41467-026-74590-z 與公開全文 https://pmc.ncbi.nlm.nih.gov/articles/PMC13444142/。圖 1 的散射分支與循環度、圖 2 的共振位移、圖 3 的相干控制。先分清兩種材料的對應順序。。"""

for c,sd,branch,survival in [(471,50,.21,.809),(291,28,.34,.709)]:
    p=1/c
    s=(1-p)**100
    assert round(100*p,2)==branch and abs(s-survival)<.001
    print(c,100*p,100*sd/c**2,s)
