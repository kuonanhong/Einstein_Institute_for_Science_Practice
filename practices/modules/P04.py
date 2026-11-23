"""Exact small periodic Ising partition functions and Binder cumulants."""
import math

def stats(L,T):
    n=L*L; sums=[0.,0.,0.]
    for state in range(1<<n):
        s=[1 if state>>i&1 else -1 for i in range(n)]
        energy=-sum(s[y*L+x]*(s[y*L+(x+1)%L]+s[((y+1)%L)*L+x]) for y in range(L) for x in range(L))
        mag=sum(s)/n;weight=math.exp((-energy-2*n)/T)
        sums[0]+=weight;sums[1]+=weight*mag*mag;sums[2]+=weight*mag**4
    m2=sums[1]/sums[0];m4=sums[2]/sums[0]
    return dict(L=L,T=T,m2=m2,m4=m4,binder=1-m4/(3*m2*m2))

def run(seed=20261122):
    rows=[stats(L,T) for L in [2,3] for T in [.5,2.269,1000]]
    return dict(parameters=dict(seed=seed,sizes=[2,3],boundary='periodic right/down bonds; L=2 has parallel bonds'),metrics=dict(exact_results=rows),checks={'ordered_limit':all(abs(r['binder']-2/3)<.001 for r in rows if r['T']==.5),'independent_spin_limit':all(abs(r['binder']-2/(3*r['L']**2))<.003 for r in rows if r['T']==1000),'moment_inequality':all(r['m4']+1e-12>=r['m2']**2 for r in rows),'no_negative_variance':all(r['m2']>=0 for r in rows)},limitations='Equilibrium classical finite-size benchmark only. No thermodynamic singularity or exponent fit from L=2,3; no Rydberg openness, quantum boundary universality or non-equilibrium phase proof.')
