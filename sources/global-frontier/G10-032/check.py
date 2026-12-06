"""以圖 4 峰值擬合單一倍率，檢查殘差正交。

Segmented Trapdoor Fault in Kita‐Ioto Caldera, Japan: Insights From Millimeter Tsunami Waves Captured by an Array Network of Ocean Bottom Pressure Gauges
https://doi.org/10.1029/2024JB029755
"""
x=[.96,.73];y=[1.64,1.14]
dot=lambda u,v:sum(a*b for a,b in zip(u,v))
a=dot(x,y)/dot(x,x)
r=[v-a*u for u,v in zip(x,y)]
assert abs(dot(x,r))<1e-12 and 1.6<a<1.7
print('ratios',*[round(v/u,4) for u,v in zip(x,y)],'pooled',round(a,5),'residual mm',*[round(v,5) for v in r])
