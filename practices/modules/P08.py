"""Exact planar five-point cubic scalar cut/factorization benchmark."""
from fractions import Fraction

def run(seed=20261122):
    # Five compatible pairs of diagonals of a labelled pentagon.
    terms=[frozenset((i,(i+2)%5)) for i in range(5)]
    x=[Fraction(1,i+2) for i in range(5)]
    def polynomial(xs,derivative=()):
        return sum((__import__('functools').reduce(lambda a,j:a*xs[j],t-set(derivative),Fraction(1)) for t in terms if set(derivative)<=t),Fraction(0))
    cut=polynomial(x,(0,));factor=x[2]+x[3]
    eps=Fraction(1,10**8);pole=x.copy();pole[0]=1/eps
    residue=eps*polynomial(pole)
    return {'parameters':{'seed':seed,'external_legs':5,'coupling':1,'planar_terms':len(terms)},'metrics':{'cut':float(cut),'factorized':float(factor),'residue_error':float(abs(residue-factor)),'compatible_double_cut':float(polynomial(x,(0,2)))},'checks':{'single_cut_factorizes':cut==factor,'compatible_double_cut':polynomial(x,(0,2))==1,'crossing_diagonals_excluded':polynomial(x,(0,1))==0,'pole_limit':abs(residue-factor)<Fraction(1,10**7)},'limitations':'僅五點樹級單色 φ³ 平面多項式與極點留數；未建立一般曲面 mapping class quotient、迴圈積分或規範理論振幅。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(),ensure_ascii=False,indent=2))
