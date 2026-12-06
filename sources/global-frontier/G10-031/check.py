"""重建論文時間窗，另以年度白噪音假設計算斜率相關。

Decadal seafloor geodesy reveals constantly locked areas and temporal changes in the slip deficit rate along the Nankai Trough
https://doi.org/10.1186/s40623-026-02472-1
"""
windows=[(i,i+3) for i in range(2013,2024-3)]
w=[-3,-1,1,3]
r=[sum(a*b for a,b in zip(w,w[h:]))/sum(t*t for t in w) for h in range(5)]
assert len(windows)==8 and r==[1,.25,-.3,-.45,0]
print(windows,'illustrative lag correlations',r)
