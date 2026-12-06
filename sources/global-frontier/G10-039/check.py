"""由圖 2、3 近似值核算聲功率比例與兩階有效電荷。

Observation of Shapiro Steps in the Charge Density Wave State Induced by Strain on a Piezoelectric Substrate
https://doi.org/10.1103/p1nh-f6gn
"""
q=[i*1e-6/(n*296e6)*1e15 for n,i in enumerate((.5,1),1)]
assert 1.68<q[0]<1.70 and q[0]==q[1]
print('power fraction',.95/10,'approximate fC',*[round(x,3) for x in q])
