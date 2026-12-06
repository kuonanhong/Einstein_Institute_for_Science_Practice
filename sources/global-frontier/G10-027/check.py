"""已按圖四泵浦值核算兩組低背景極限比。
Source links and scope: G10-027 in exports/global-G10.md. Python 3, standard library.
"""

from math import sqrt
def ratio(high,low=.2,thermal_equivalent=0):
    return sqrt((high+thermal_equivalent)/(low+thermal_equivalent))
v=[ratio(x) for x in (2,1.1)]
assert [round(x,3) for x in v]==[3.162,2.345]
assert 1<ratio(2,thermal_equivalent=.2)<v[0]
print(v)
