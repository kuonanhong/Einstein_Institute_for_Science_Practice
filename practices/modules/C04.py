"""Photon-limited two-state FRET hidden Markov inference."""
import math,random,itertools

def run(seed=20261122):
    rng=random.Random(seed);p=[.2,.8];switch=.04;nphot=12;truth=[];obs=[];state=0
    for _ in range(700):
        if rng.random()<switch:state=1-state
        truth.append(state);obs.append(sum(rng.random()<p[state] for _ in range(nphot)))
    def emission(k,s):return math.comb(nphot,k)*p[s]**k*(1-p[s])**(nphot-k)
    scores=[math.log(.5*emission(obs[0],s)) for s in range(2)];back=[]
    for k in obs[1:]:
        ns=[];row=[]
        for s in range(2):
            v=[scores[t]+math.log(switch if s!=t else 1-switch) for t in range(2)];t=max(range(2),key=v.__getitem__)
            row.append(t);ns.append(v[t]+math.log(emission(k,s)))
        back.append(row);scores=ns
    s=max(range(2),key=scores.__getitem__);path=[s]
    for row in reversed(back):s=row[s];path.append(s)
    path.reverse();accuracy=sum(a==b for a,b in zip(path,truth))/len(truth)
    a=[.5*emission(obs[0],s) for s in range(2)]
    for k in obs[1:8]:a=[emission(k,s)*sum(a[t]*(switch if s!=t else 1-switch) for t in range(2)) for s in range(2)]
    brute=0.
    for states in itertools.product(range(2),repeat=8):
        v=.5*emission(obs[0],states[0])
        for j in range(1,8):v*=emission(obs[j],states[j])*(switch if states[j]!=states[j-1] else 1-switch)
        brute+=v
    fast_variance=.5*.5/nphot;slow_variance=(p[0]*(1-p[0])+p[1]*(1-p[1]))/(2*nphot)+.3**2
    return {'parameters':{'seed':seed,'bins':700,'photons_per_bin':nphot,'switch_probability':switch,'fret_efficiencies':p},'metrics':{'state_accuracy':accuracy,'forward_bruteforce_error':abs(sum(a)-brute),'slow_variance':slow_variance,'fast_variance':fast_variance},'checks':{'state_recovery':accuracy>.9,'forward_matches_enumeration':abs(sum(a)-brute)<1e-15,'exchange_changes_histogram':slow_variance>3*fast_variance},'limitations':'合成固定光子數二狀態 HMM；不含染劑 blinking、背景、光物理、MD 或 ApoE4 原始 photon trajectories；快交換會使同一平均 FRET 隱藏多態。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(),ensure_ascii=False,indent=2))
