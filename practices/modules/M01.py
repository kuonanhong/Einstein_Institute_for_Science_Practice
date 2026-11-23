"""Burgers characteristics: pedagogical blow-up benchmark, not 3D Euler."""
import math

def run(seed=20261122):
    times=[0.0,0.25,0.5,0.75,0.9]
    slopes=[-1/(1-t) for t in times]
    errors=[]
    for n in (128,256,512):
        h=2*math.pi/n; t=.5
        # x=a+t*u0(a), u0=-sin(a), centred quotient at a=0.
        slope=-math.sin(h)/(h-t*math.sin(h))
        errors.append(abs(slope+2))
    return dict(parameters=dict(seed=seed,initial='u0(a)=-sin(a)',blowup_time=1,times=times),metrics=dict(minimum_slopes=slopes,finite_difference_errors=errors,halving_ratios=[errors[i]/errors[i+1] for i in range(2)]),checks={'initial_gradient':slopes[0]==-1,'riccati_identity':all(abs(1/slopes[i]+1-times[i])<1e-12 for i in range(5)),'second_order':all(3.9<errors[i]/errors[i+1]<4.1 for i in range(2))},limitations='1D inviscid Burgers before shock only. No pressure, vortex stretching, boundary-assisted Euler proof or Navier–Stokes claim.')
