"""Exact good-prime point counts for y^2=x^3-x and Frobenius factors."""
import math

def run(seed=20261122):
    rows=[]
    for p in [5,7,11,13,17,19,23,29,31]:
        count=1+sum(1 for x in range(p) for y in range(p) if (y*y-x*x*x+x)%p==0)
        a=p+1-count
        # Recurrence for power sums of Frobenius eigenvalues.
        a2=a*a-2*p
        rows.append(dict(p=p,points=count,a_p=a,euler_coefficients=[1,-a,p],points_over_p2=p*p+1-a2))
    return dict(parameters=dict(seed=seed,curve='y^2=x^3-x',discriminant=64),metrics=dict(local_factors=rows),checks={'good_reduction':all(64%r['p'] for r in rows),'hasse':all(abs(r['a_p'])<=2*math.sqrt(r['p']) for r in rows),'cm_inert_trace':all(r['a_p']==0 for r in rows if r['p']%4==3),'known_count_p5':rows[0]['points']==8},limitations='Exact finite-field invariants only; no construction of prismatic sites, crystalline lattices, local-system equivalences, conductor at p=2, or L-function special values.')
