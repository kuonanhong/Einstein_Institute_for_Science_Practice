"""Two-site gauge-invariant Schwinger sector, exact coherent oscillation."""
import cmath,math

def run(seed=20261122):
    m=.4;g=.8;w=.6;ell=0.;t=2.3;delta=2*m+g*g/2*((ell+1)**2-ell**2);om=math.sqrt(w*w+delta*delta/4)
    def rhs(v):return [-1j*w*v[1],-1j*(w*v[0]+delta*v[1])]
    def solve(n):
        v=[1+0j,0j];h=t/n
        for _ in range(n):
            a=rhs(v);b=rhs([v[i]+h*a[i]/2 for i in range(2)]);c=rhs([v[i]+h*b[i]/2 for i in range(2)]);d=rhs([v[i]+h*c[i] for i in range(2)])
            v=[v[i]+h*(a[i]+2*b[i]+2*c[i]+d[i])/6 for i in range(2)]
        return v
    v=solve(256);pred=w*w/(om*om)*math.sin(om*t)**2;err=abs(abs(v[1])**2-pred)
    sectors=[dict(occupation=[0,1],charges=[0,0],link=ell),dict(occupation=[1,0],charges=[1,-1],link=ell+1)]
    gauss=all(abs(s['link']-ell-s['charges'][0])<1e-12 and abs(ell-s['link']-s['charges'][1])<1e-12 for s in sectors)
    return dict(parameters=dict(seed=seed,sites=2,m=m,g=g,w=w,background_flux=ell,time=t),metrics=dict(pair_probability=abs(v[1])**2,analytic_probability=pred,norm=sum(abs(z)**2 for z in v),probability_error=err,energy_detuning=delta),checks={'gauss_law':gauss,'analytic_dynamics':err<1e-8,'unit_norm':abs(sum(abs(z)**2 for z in v)-1)<1e-8},limitations='Closed two-site zero-total-charge sector; no continuum Schwinger rate, heat bath, neural density operator, string interaction or 32-site reproduction.')
