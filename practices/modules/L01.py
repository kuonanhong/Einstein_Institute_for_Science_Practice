"""Synthetic FRAP parameter identifiability; not a FUS experiment reproduction."""
import math, random

def run(seed=20261122):
    rng=random.Random(seed)
    times=[i*2.0 for i in range(51)]
    def fit(mobile,tau):
        y=[mobile*(1-math.exp(-t/tau))+rng.gauss(0,.002) for t in times]
        candidates=[]
        for j in range(1,801):
            trial=j/20
            basis=[1-math.exp(-t/trial) for t in times]
            m=sum(a*b for a,b in zip(basis,y))/sum(a*a for a in basis)
            sse=sum((b-m*a)**2 for a,b in zip(basis,y))
            candidates.append((sse,m,trial))
        return min(candidates)
    dark=fit(.80,8.0); light=fit(.42,20.0)
    return {'parameters':{'seed':seed,'n_times':len(times),'noise_sd':.002,'dark_truth':[.8,8.0],'light_truth':[.42,20.0]},
        'metrics':{'dark_mobile_fraction':dark[1],'dark_tau':dark[2],'light_mobile_fraction':light[1],'light_tau':light[2],'dark_sse':dark[0],'light_sse':light[0]},
        'checks':{'mobile_recovery':abs(dark[1]-.8)<.01 and abs(light[1]-.42)<.01,'tau_recovery':abs(dark[2]-8)<.3 and abs(light[2]-20)<1,'light_lower_mobile_fraction':light[1]<dark[1],'finite_nonnegative_residual':0<=dark[0]<.005 and 0<=light[0]<.005},
        'limitations':'合成單指數 FRAP；未載入 FUS 影像，未估計光漂白、液滴幾何或細胞間變異；恢復率不能單獨證明液態或致病因果。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2))
