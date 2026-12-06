"""光子晶片量到的頻峰，何時可以解讀成能隙？
偏半格時最近格振幅約 0.637，偏整格時趨近零。
依據 https://doi.org/10.1038/s41467-026-74936-7 與公開全文 https://pmc.ncbi.nlm.nih.gov/articles/PMC13486694/。圖 1 的受控演化、圖 3 兩自旋基準、圖 4 開放與週期系統。對照有限時間平均留下的非對角項。。"""

from cmath import exp,pi
n=120
for offset,target in [(0,1),(.5,.63664),(1,0),(120,1)]:
    a=abs(sum(exp(2j*pi*offset*j/n) for j in range(n))/n)
    assert abs(a-target)<1e-5
    print(offset,a)
