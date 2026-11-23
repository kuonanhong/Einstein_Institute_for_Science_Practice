"""Exact finite collective spin one-axis twisting and Wineland metrology."""
import math, cmath

def run(seed=20261122):
    n=20; j=n/2
    initial=[complex(math.sqrt(math.comb(n,k)/2**n)) for k in range(n+1)]
    def jplus(v):
        out=[0j]*(n+1)
        for k in range(n):out[k+1]=math.sqrt((n-k)*(k+1))*v[k]
        return out
    def jminus(v):
        out=[0j]*(n+1)
        for k in range(1,n+1):out[k-1]=math.sqrt(k*(n-k+1))*v[k]
        return out
    def operators(v):
        p=jplus(v); m=jminus(v)
        return ([(a+b)/2 for a,b in zip(p,m)],[(a-b)/(2j) for a,b in zip(p,m)],[(k-j)*a for k,a in enumerate(v)])
    def inner(a,b):return sum(x.conjugate()*y for x,y in zip(a,b))
    def measure(t):
        state=[a*cmath.exp(-1j*t*(k-j)**2) for k,a in enumerate(initial)]
        x,y,z=operators(state); mx=inner(state,x).real; my=inner(state,y).real; mz=inner(state,z).real
        vy=inner(y,y).real-my*my; vz=inner(z,z).real-mz*mz; cov=inner(y,z).real-my*mz
        minimum=(vy+vz-math.sqrt((vy-vz)**2+4*cov*cov))/2
        xi=n*minimum/(mx*mx)
        return xi,mx,minimum,vy*vz-cov*cov,sum(abs(a)**2 for a in state)
    baseline=measure(0); options=[(measure(k/1000),k/1000) for k in range(1,201)]
    best,t=min(options,key=lambda item:item[0][0]); xi,mx,var,det,norm=best
    return {'parameters':{'seed':seed,'atoms':n,'spin':j,'model':'collective H=chi*Jz^2','chi_t_grid_step':.001},
        'metrics':{'coherent_state_xi_squared':baseline[0],'best_chi_t':t,'best_xi_squared':xi,'metrological_gain_dB':-10*math.log10(xi),'mean_Jx':mx,'minimum_transverse_variance':var,'phase_standard_deviation':math.sqrt(var)/abs(mx),'state_norm':norm,'uncertainty_determinant_margin':det-mx*mx/4},
        'checks':{'state_normalized':abs(norm-1)<1e-12,'coherent_state_sql':abs(baseline[0]-1)<1e-12,'spin_squeezing':0<xi<.5,'robertson_bound':det>=mx*mx/4-1e-10,'improved_phase_sensitivity':math.sqrt(var)/abs(mx)<1/math.sqrt(n)},
        'limitations':'無耗散、全連接單軸扭轉的二十一維精確計算；非有限距離 Rydberg dressing 模型。未含原子損失、雷射相位噪音、光鐘系統偏差或 SI 可追溯校正，故只驗證量子投影噪音收益。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2))
