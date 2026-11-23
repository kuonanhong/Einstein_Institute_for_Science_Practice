"""UV variance and Wick centring for a finite Gaussian Fourier cutoff."""
import math,random

def run(seed=20261122):
    rng=random.Random(seed); cutoffs=[2,4,8,16]; draws=30000; rows=[]
    for n in cutoffs:
        c=sum(1/(1+k*k+l*l) for k in range(-n,n+1) for l in range(-n,n+1))/(4*math.pi**2)
        z=[rng.gauss(0,math.sqrt(c)) for _ in range(draws)]
        mean=sum(x*x-c for x in z)/draws; se=c*math.sqrt(2/draws)
        wick4=sum(x**4-6*c*x*x+3*c*c for x in z)/draws
        rows.append(dict(cutoff=n,variance=c,wick_square_mean=mean,z_score=mean/se,wick_fourth_mean=wick4))
    return dict(parameters=dict(seed=seed,draws=draws,mass=1,cutoffs=cutoffs),metrics=dict(cutoff_results=rows),checks={'variance_grows':all(rows[i]['variance']<rows[i+1]['variance'] for i in range(3)),'wick_centered':all(abs(r['z_score'])<6 for r in rows),'log_not_power_growth':rows[-1]['variance']<4*rows[0]['variance']},limitations='One-point Gaussian contraction diagnostic, not a spatial SPDE solver. Counterterm coefficients depend on Fourier/noise normalization; no nonlinear homogenisation or path-space convergence proved.')
