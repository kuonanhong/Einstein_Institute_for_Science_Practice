"""Planetary albedo forcing and transient energy-balance benchmark."""
import math

def run(seed=20261122):
    solar=1361.;delta_alpha=-.002;forcing=-solar*delta_alpha/4;capacity=8.;feedback=1.2;dt=.001;temp=0.;balance=0.;years=20
    for _ in range(round(years/dt)):
        incoming=forcing-feedback*temp;temp+=dt*incoming/capacity;balance+=dt*incoming
    exact=forcing/feedback*(1-math.exp(-feedback*years/capacity))
    equilibrium=forcing/feedback
    return {'parameters':{'seed':seed,'solar_constant_W_m2':solar,'albedo_change':delta_alpha,'capacity_W_year_m2_K':capacity,'feedback_W_m2_K':feedback,'duration_years':years},'metrics':{'forcing_W_m2':forcing,'temperature_K':temp,'analytic_temperature_K':exact,'energy_closure':abs(capacity*temp-balance),'equilibrium_K':equilibrium},'checks':{'lower_albedo_positive_forcing':forcing>0,'analytic_transient':abs(temp-exact)<1e-5,'energy_conserved':abs(capacity*temp-balance)<1e-10,'transient_below_equilibrium':0<temp<equilibrium},'limitations':'全球零維線性能量平衡且反照率階躍為合成指定；未分離雲、氣膠、內部變率或估計原文 2023 歸因，不能把平衡升溫當年溫度。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(),ensure_ascii=False,indent=2))
