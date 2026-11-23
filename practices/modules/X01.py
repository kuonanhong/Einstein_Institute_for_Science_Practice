"""Fourier heat-operator surrogate, resolution transfer and gradient check."""
import math, random

def run(seed=20261122):
    rng=random.Random(seed); diffusivity=.15; time=.4; modes=5
    learned={}
    for k in range(modes+1):
        xs=[rng.uniform(-1,1) for _ in range(24)]
        ys=[x*math.exp(-diffusivity*k*k*time) for x in xs]
        learned[k]=sum(x*y for x,y in zip(xs,ys))/sum(x*x for x in xs)
    def values(n,coefficient):
        return [1+sum((1/k)*coefficient[k]*math.cos(k*2*math.pi*j/n) for k in range(1,modes+1)) for j in range(n)]
    raw=values(64,{k:1 for k in learned}); predicted=values(64,learned)
    exact=values(64,{k:math.exp(-diffusivity*k*k*time) for k in learned})
    def energy(v):return sum((x-1)**2 for x in v)/len(v)
    def objective(nu):return sum(math.exp(-2*nu*k*k*time)/k**2 for k in range(1,modes+1))/2
    derivative=-time*sum(math.exp(-2*diffusivity*k*k*time) for k in range(1,modes+1))
    h=1e-5; fd=(objective(diffusivity+h)-objective(diffusivity-h))/(2*h)
    err=max(abs(a-b) for a,b in zip(predicted,exact))
    return {'parameters':{'seed':seed,'diffusivity':diffusivity,'time':time,'modes':modes,'train_samples_per_mode':24,'evaluation_grid':64},
        'metrics':{'max_transfer_error':err,'mean_mass_error':abs(sum(predicted)/64-1),'energy_before':energy(raw),'energy_after':energy(predicted),'gradient_relative_error':abs(fd-derivative)/abs(derivative)},
        'checks':{'mode_map_identified':max(abs(learned[k]-math.exp(-diffusivity*k*k*time)) for k in learned)<1e-12,'resolution_transfer_exact_for_retained_modes':err<1e-12,'mass_conservation':abs(sum(predicted)/64-1)<1e-12,'energy_dissipation':energy(predicted)<energy(raw),'gradient_check':abs(fd-derivative)/abs(derivative)<1e-6},
        'limitations':'可解析熱方程的線性 Fourier 乘子學習；不是 FNO 網路訓練。只在固定擴散係數、週期邊界及保留頻帶內驗證，未保證非線性 PDE、未知頻率、不同邊界或分布外穩定性。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2))
