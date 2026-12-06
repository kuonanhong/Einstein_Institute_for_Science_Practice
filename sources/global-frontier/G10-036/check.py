"""用表 2 前兩期中心值核算東西雙比與隱含連續譜比。

Possible time-variable iron-Kα emission in the circumnuclear region of the Circinus galaxy
https://doi.org/10.1093/pasj/psag002
"""
e=(.75,.38);w=(.85,.85);ew=(2.4,1.3)
d=(e[1]/e[0])/(w[1]/w[0]);r=(w[1]/ew[1])/(w[0]/ew[0])
assert .506<d<.507 and 1.84<r<1.85
print('double ratio',round(d,4),'W implied continuum ratio',round(r,4))
