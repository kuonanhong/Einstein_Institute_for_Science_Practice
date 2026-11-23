"""VLBI closure phase invariance with complex station gains."""
import math,cmath,random

def visibility(u,v,dx=0,dy=0):
    # Asymmetric three-component sky; u,v in cycles per angular unit.
    sky=[(.5,.12,.03),(.3,-.08,.1),(.2,.02,-.09)]
    return sum(f*cmath.exp(-2j*math.pi*(u*(x+dx)+v*(y+dy))) for f,x,y in sky)

def run(seed=20261122):
    rng=random.Random(seed);baselines=[(1.1,.3),(-.2,.8),(-.9,-1.1)];gains=[(1+rng.random())*cmath.exp(1j*rng.uniform(-3,3)) for _ in range(3)]
    true=[visibility(*b) for b in baselines];obs=[gains[i]*gains[(i+1)%3].conjugate()*true[i] for i in range(3)]
    def closure(v):return cmath.phase(v[0]*v[1]*v[2])
    a,b=closure(true),closure(obs);translated=closure([visibility(*v,dx=.37,dy=-.24) for v in baselines])
    def distance(x,y):return abs(cmath.exp(1j*x)-cmath.exp(1j*y))
    return {'parameters':{'seed':seed,'stations':3,'sky_components':3,'baselines':baselines},'metrics':{'sky_closure_radians':a,'observed_closure_radians':b,'gain_invariance_error':distance(a,b),'translation_invariance_error':distance(a,translated),'raw_phase_change':distance(cmath.phase(true[0]),cmath.phase(obs[0]))},'checks':{'station_phases_cancel':distance(a,b)<1e-12,'translation_degeneracy':distance(a,translated)<1e-12,'raw_phase_is_corrupted':distance(cmath.phase(true[0]),cmath.phase(obs[0]))>.01},'limitations':'純量總強度的三站合成閉合相位，不含偏振 Jones 矩陣、洩漏、散射、時間變動或 EHT 原始資料；不能由此重現磁場圖。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(),ensure_ascii=False,indent=2))
