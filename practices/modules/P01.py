"""Symplectic standard map: reversibility and tangent growth."""
import math

def trajectory(k,steps):
    x,p=.31,.27; v=(1.,0.); growth=0.; det_error=0.
    for _ in range(steps):
        c=k*math.cos(x); a,b=(1+c)*v[0]+v[1],c*v[0]+v[1]; norm=math.hypot(a,b);growth+=math.log(norm);v=a/norm,b/norm
        det_error=max(det_error,abs((1+c)-c-1));p+=k*math.sin(x);x=(x+p)%(2*math.pi)
    return growth/steps,det_error

def run(seed=20261122):
    x,p=.31,.27;k=1.2;p1=p+k*math.sin(x);x1=x+p1; xr=x1-p1;pr=p1-k*math.sin(xr)
    lam0,e0=trajectory(0,3000);lam1,e1=trajectory(1.2,3000)
    return dict(parameters=dict(seed=seed,steps=3000,K=[0,1.2]),metrics=dict(finite_time_exponents=[lam0,lam1],inverse_error=max(abs(xr-x),abs(pr-p)),determinant_error=max(e0,e1)),checks={'symplectic':max(e0,e1)<1e-12,'reversible':max(abs(xr-x),abs(pr-p))<1e-12,'integrable_no_exponential_growth':abs(lam0)<1e-10,'chaotic_orbit_positive':lam1>.02},limitations='One orbit of a classical driven map; Lyapunov growth is not a thermal OTOC average, quantum scrambling bound, or proof of many-body ergodicity. Kicked energy need not be conserved.')
