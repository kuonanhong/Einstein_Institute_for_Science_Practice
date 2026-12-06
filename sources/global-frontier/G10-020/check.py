"""已核算表一總量差距及近似標準化殘差。
Source links and scope: G10-020 in exports/global-G10.md. Python 3, standard library.
"""

from math import sqrt
n,b,u,fit=1220,1210,91,1203
z=(n-b)/sqrt(b+u*u)
assert round(z,3)==0.103 and n-fit==17
print(n-b,n-fit,z)
