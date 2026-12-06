"""逐對計算表 1 頂部八片的傳統碳年差與分析誤差。

Sequential high-density radiocarbon dating to detect invisible event layers in marine sediments
https://doi.org/10.1017/RDC.2026.10255
"""
from math import log,hypot
d=[(.9044,.0032),(.8763,.0034),(.8986,.0032),(.8916,.0032),(.8543,.0031),(.8592,.0032),(.8087,.0036),(.8482,.0031)]
for i,((x,s),(y,t)) in enumerate(zip(d,d[1:])):
 a=-8033*log(y/x);b=8033*hypot(s/x,t/y)
 print('boundary cm, years, SE, z',.5*(i+1),round(a,1),round(b,1),round(a/b,2))
assert -385<a<-382 and a/b<-8
