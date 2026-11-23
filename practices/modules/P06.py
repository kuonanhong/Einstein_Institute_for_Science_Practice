"""Page entropy of finite Haar states and a separate two-saddle toy model."""
import math

def harmonic(n):return sum(1/k for k in range(1,n+1))

def run(seed=20261122):
    N=10;rows=[]
    for k in range(N+1):
        m,n=sorted((2**k,2**(N-k)));S=harmonic(m*n)-harmonic(n)-(m-1)/(2*n)
        rows.append(dict(radiation_qubits=k,mean_entropy_nats=S,max_entropy=math.log(m),mean_purity=(m+n)/(m*n+1)))
    G=.02;c=2.;S0=5.;astar=math.sqrt(c*G)
    f=lambda a:S0+a*a/(2*G)-c*math.log(a)
    fp=lambda a:a/G-c/a
    return dict(parameters=dict(seed=seed,total_qubits=N,G=G,c=c,saddle_offset=S0),metrics=dict(page_curve=rows,toy_island_location=astar,toy_generalized_entropy=f(astar),stationary_residual=abs(fp(astar))),checks={'pure_endpoints':abs(rows[0]['mean_entropy_nats'])<1e-12 and abs(rows[-1]['mean_entropy_nats'])<1e-12,'page_symmetry':all(abs(rows[k]['mean_entropy_nats']-rows[N-k]['mean_entropy_nats'])<1e-12 for k in range(N+1)),'entropy_bound':all(-1e-12<=r['mean_entropy_nats']<=r['max_entropy']+1e-12 for r in rows),'saddle_minimum':abs(fp(astar))<1e-10 and f(astar)<min(f(astar*.9),f(astar*1.1))},limitations='Finite Haar ensemble Page formula and an editorial convex entropy toy. Neither computes a gravitational path integral nor derives the exterior-island distance of the 2024 paper.')
