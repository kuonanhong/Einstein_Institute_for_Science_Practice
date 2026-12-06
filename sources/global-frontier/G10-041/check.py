"""換算表 1 後三個 AUC 下界的每千對逆序當量，另用自訂平手分數核對秩公式。

Machine learning evaluation of structural descriptors for supercooled water
https://doi.org/10.1038/s42004-026-02097-1
"""
from math import exp
bounds=[1000-i for i in (991,963,842)]
def auc(p,n):
 return sum((a>b)+.5*(a==b) for a in p for b in n)/(len(p)*len(n))
p,n=[1,2],[0,1]
assert bounds==[9,37,158] and auc(p,n)==auc(list(map(exp,p)),list(map(exp,n)))==.875
print('per 1000 upper bounds at reported precision',bounds,'toy tied AUC',auc(p,n))
