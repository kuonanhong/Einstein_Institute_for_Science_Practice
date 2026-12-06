"""已重算作者稿表一能量差、占比與平均光度。
Source links and scope: G10-023 in exports/global-G10.md. Python 3, standard library.
"""

from math import isclose
bb,x,engine=1.11,.028,1.15
gap=engine-bb-x
mean=engine*1e51/(43*86400)
assert isclose(gap,.012) and round(x/engine*100,2)==2.43 and round(mean/1e44,2)==3.10
print(gap*1e51,x/engine,mean)
