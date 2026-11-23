"""Geometric phase around a two-state conical intersection."""
import math,cmath,random

def phase(m,n,gauge=False,seed=0,orientation=1):
    rng=random.Random(seed);vectors=[]
    for j in range(n):
        theta=orientation*2*math.pi*j/n;r=math.sqrt(1+m*m)
        v=(-cmath.exp(-1j*theta),m+r);norm=math.sqrt(sum(abs(x)**2 for x in v))
        z=cmath.exp(1j*rng.uniform(-math.pi,math.pi)) if gauge else 1
        vectors.append(tuple(z*x/norm for x in v))
    prod=1+0j
    for a,b in zip(vectors,vectors[1:]+vectors[:1]):
        z=sum(x.conjugate()*y for x,y in zip(a,b));prod*=z/abs(z)
    return -cmath.phase(prod)  # A = i<u|grad u>; Berry phase is minus the overlap phase.

def run(seed=20261122):
    p=phase(0,200);q=phase(.5,400);g=phase(.5,400,True,seed)
    reverse=phase(.5,400,orientation=-1)
    exact=math.pi*(1-.5/math.sqrt(1.25));error=abs(q-exact)
    return {'parameters':{'seed':seed,'closed_loop_points':400,'gap_mass':.5},
            'metrics':{'conical_phase_abs':abs(p),'gapped_phase_signed':q,'reverse_phase_signed':reverse,'solid_angle_error':error,'gauge_error':abs(cmath.exp(1j*q)-cmath.exp(1j*g))},
            'checks':{'pi_phase':abs(abs(p)-math.pi)<1e-10,'signed_solid_angle_agreement':error<3e-5,'loop_reversal_changes_sign':abs(q+reverse)<1e-10,'gauge_invariant':abs(cmath.exp(1j*q)-cmath.exp(1j*g))<1e-10,'gap_changes_phase':abs(q)<abs(p)},
            'limitations':'採 A=i⟨u|∇u⟩ 與 γ=−arg重疊積的兩態 Berry holonomy，沒有囚禁離子、核波包傳播或實際分子動力學；π 相位不代表已重現原論文的密度干涉圖。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(),ensure_ascii=False,indent=2))
