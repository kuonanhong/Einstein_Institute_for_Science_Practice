"""用自訂八模式兩粒子例子逐態枚舉，驗算定理 1 的範數因子。

Faster Quantum Algorithm for Multiple Observables Estimation
https://doi.org/10.1103/4c6g-zx6c
"""
from itertools import product
from math import comb,sqrt
N,k=8,2
states=list(product((0,1),repeat=N))
s=lambda b:sum(x*x for x in b)
sector=[s(b) for b in states if sum(b)==k]
assert len(sector)==comb(N,k)==28 and set(sector)=={2} and max(map(s,states))==8
print('dimensions',len(states),len(sector),'sqrt factor ratio',sqrt(max(map(s,states))/max(sector)))
