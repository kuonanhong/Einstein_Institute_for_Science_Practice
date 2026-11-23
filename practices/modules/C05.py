"""Diffusion convergence and battery mass-denominator benchmark."""
import math

def diffuse(n):
    dx=1/n;dt=.2*dx*dx;steps=round(.05/dt);dt=.05/steps;r=dt/(dx*dx)
    c=[math.sin(math.pi*i/n) for i in range(n+1)]
    for _ in range(steps):c=[0.]+[c[i]+r*(c[i-1]-2*c[i]+c[i+1]) for i in range(1,n)]+[0.]
    return max(abs(c[i]-math.exp(-math.pi**2*.05)*math.sin(math.pi*i/n)) for i in range(n+1)),r

def run(seed=20261122):
    a,r=diffuse(20);b,_=diffuse(40);qactive=310.;fraction=.2;voltage=2.05
    return {'parameters':{'seed':seed,'grid_sizes':[20,40],'active_mass_fraction':fraction,'active_capacity_mAh_g':qactive,'illustrative_voltage_V':voltage},'metrics':{'coarse_error':a,'fine_error':b,'error_ratio':a/b,'cathode_capacity_mAh_g':fraction*qactive,'active_energy_Wh_kg':qactive*voltage,'cathode_energy_Wh_kg':fraction*qactive*voltage},'checks':{'explicit_diffusion_stable':r<=.5,'grid_convergence':b<a/3,'correct_mass_denominator':abs(fraction*qactive-62)<1e-12,'energy_dilution':fraction*qactive*voltage<qactive*voltage},'limitations':'理想一維 Fick 擴散與示例質量換算；310 mAh/g 活性物質只是所選研究工況參照，2.05 V 為示例，沒有模擬 TAQ 晶體、LPSCl 或完整電池。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(),ensure_ascii=False,indent=2))
