"""把量子糾錯碼放進三維空間，邏輯容量與碼距怎麼一起縮放？
三維容量、碼距指數分別為 1/3、2/3，四維為 1/2、3/4。八個維度的權衡指數均為一。
依據 https://doi.org/10.1038/s41467-026-69031-w 與公開全文 https://pmc.ncbi.nlm.nih.gov/articles/PMC12982749/。先讀定理 1 的目標，再讀圖 1、2 的方格構造、定理 3 的細分參數與定理 4 的嵌入。方法節分別證明維數、距離與能障。。"""

from fractions import Fraction as F
for D in range(3,11):
    length=F(1,D-2)
    size=1+2*length
    k=1/size
    distance=(1+length)/size
    assert k==F(D-2,D) and distance==F(D-1,D)
    assert k+F(2,D-1)*distance==1
    print(D,k,distance)
assert round(8**(1/3))==2 and round(8**(2/3))==4
