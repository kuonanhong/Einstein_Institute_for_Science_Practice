"""已按式一與二核算理想效率下的功率範圍。
Source links and scope: G10-026 in exports/global-G10.md. Python 3, standard library.
"""

from math import pi,sqrt
d=1.8*149597870700
def watts(sefd,beta=1):
    return 4*pi*d*d*1e-26*16*sefd*sqrt(2.8/(2*300))/beta
v=[watts(s) for s in (10,15)]
assert [round(x,4) for x in v]==[.0996,.1494]
print(v)
