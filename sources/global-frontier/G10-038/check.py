"""用正文密度區間推算固定場形頻率，再以刻意錯配示範物理界限。

Extreme O⁺ enrichment in the deep inner magnetosphere: the May 2024 geomagnetic storm
https://doi.org/10.1186/s40623-026-02452-5
"""
from math import sqrt
freq=[18*sqrt(3000/r) for r in (10000,25000)]
bad=35000/1500
assert 6<freq[1]<freq[0]<10 and bad>16
print('fixed-field mHz',*[round(x,3) for x in freq],'deliberately mismatched amu/electron',round(bad,3))
