"""把表 1 七個波束換成 kpc 雙軸與高斯有效面積。

ADF22-WEB: A giant barred spiral starburst galaxy in the z = 3.1 SSA22 protocluster core
https://doi.org/10.1093/pasj/psaf010
"""
from math import pi,log
areas=[]
for x,y in [(.23,.17),(.92,.84),(.078,.062),(.21,.20),(.042,.042),(.079,.079),(3.23,2.55)]:
 a,b=7.63*x,7.63*y
 areas.append(pi*a*b/(4*log(2)))
 print('kpc, kpc, kpc²',*(round(v,4) for v in (a,b,areas[-1])))
assert 22<areas[0]/areas[4]<23
