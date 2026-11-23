"""Carrier recombination versus productive charge-transfer benchmark."""
import math

def run(seed=20261122):
    gen,linear,bimolecular,use=2.,.7,.3,.2
    exact=2*gen/(linear+math.sqrt(linear*linear+4*bimolecular*gen))
    def evolve(dt):
        n=0.
        def f(x):return gen-linear*x-bimolecular*x*x
        for _ in range(round(30/dt)):
            a=f(n);b=f(n+dt*a/2);c=f(n+dt*b/2);d=f(n+dt*c)
            n+=dt*(a+2*b+2*c+d)/6
        return n
    numerical=evolve(.02);flux=use*numerical/2;aqy=2*flux/gen
    high=2*(gen*100)/(linear+math.sqrt(linear*linear+4*bimolecular*gen*100))
    return {'parameters':{'seed':seed,'generation':gen,'linear_loss':linear,'bimolecular_loss':bimolecular,'productive_rate':use},'metrics':{'steady_state':numerical,'analytic_density':exact,'apparent_quantum_yield':aqy,'high_intensity_yield':use*high/(100*gen),'balance_residual':abs(gen-linear*numerical-bimolecular*numerical**2)},'checks':{'analytic_steady_state':abs(numerical-exact)<1e-10,'charge_balance':abs(gen-linear*numerical-bimolecular*numerical**2)<1e-10,'physical_yield':0<aqy<1,'intensity_quenching':use*high/(100*gen)<aqy},'limitations':'無因次均勻載子模型、線性損失含有效利用；未擬合聚合物、犧牲劑、散射或實際量子效率，不等於整體水分解。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(),ensure_ascii=False,indent=2))
