"""Finite abelian Fourier/Hecke analogy, not geometric Langlands proof."""
import cmath, math, random

def run(seed=20261122):
    rng=random.Random(seed); n=11; f=[complex(rng.random(),rng.random()) for _ in range(n)]
    ft=lambda f:[sum(f[x]*cmath.exp(-2j*math.pi*k*x/n) for x in range(n))/math.sqrt(n) for k in range(n)]
    fh=ft(f); back=[sum(fh[k]*cmath.exp(2j*math.pi*k*x/n) for k in range(n))/math.sqrt(n) for x in range(n)]
    shift=3; shifted=[f[(x-shift)%n] for x in range(n)]; sh=ft(shifted)
    inversion=max(abs(a-b) for a,b in zip(f,back)); hecke=max(abs(sh[k]-cmath.exp(-2j*math.pi*k*shift/n)*fh[k]) for k in range(n))
    norm=abs(sum(abs(x)**2 for x in f)-sum(abs(x)**2 for x in fh))
    return dict(parameters=dict(seed=seed,cyclic_group_order=n,translation=shift),metrics=dict(inversion_error=inversion,hecke_intertwining_error=hecke,parseval_error=norm),checks={'inverse':inversion<1e-10,'intertwining':hecke<1e-10,'unitarity':norm<1e-10},limitations='Finite abelian function spaces only; no D-modules, derived stacks, singular support or nonabelian categorical equivalence.')
