"""Transmission-spectrum gas amplitude with cloud-continuum degeneracy."""
import math,random

def fit(template,y,sigma):
    n=len(y);tm=sum(template)/n;ym=sum(y)/n;sxx=sum((t-tm)**2 for t in template)
    a=sum((t-tm)*(z-ym) for t,z in zip(template,y))/sxx;b=ym-a*tm
    chi=sum(((z-a*t-b)/sigma)**2 for t,z in zip(template,y));sd=sigma/math.sqrt(sxx)
    return a,b,sd,chi

def run(seed=20261122):
    rng=random.Random(seed);n=100;sigma=.2;x=[i/(n-1)*4-2 for i in range(n)]
    def normalize(v):
        norm=math.sqrt(sum(z*z for z in v));return [z/norm for z in v]
    raw=[math.exp(-v*v/.18) for v in x];t=normalize(raw);truth=3.
    y=[truth*z+1+rng.gauss(0,sigma) for z in t];a,b,sd,chi=fit(t,y,sigma)
    broad=normalize([1+.01*z for z in raw]);_,_,broad_sd,_=fit(broad,y,sigma)
    known_sd=sigma/math.sqrt(sum(z*z for z in t));broad_known_sd=sigma/math.sqrt(sum(z*z for z in broad))
    shifted=normalize([math.exp(-(v-1)**2/.18) for v in x]);wrong=fit(shifted,y,sigma)[3]
    return {'parameters':{'seed':seed,'spectral_bins':n,'noise_sd':sigma,'injected_amplitude':truth,'fitted_continuum':True},
            'metrics':{'recovered_amplitude':a,'amplitude_sd':sd,'chi2_reduced':chi/(n-2),'wrong_template_delta_chi2':wrong-chi,'broad_template_sd':broad_sd,'narrow_known_continuum_sd':known_sd,'broad_known_continuum_sd':broad_known_sd,'narrow_continuum_inflation':sd/known_sd,'broad_continuum_inflation':broad_sd/broad_known_sd},
            'checks':{'injection_recovery':abs(a-truth)<3*sd,'noise_scale_consistent':.5<chi/(n-2)<1.5,'wrong_molecule_penalized':wrong-chi>20,'equal_template_norm':abs(sum(z*z for z in t)-sum(z*z for z in broad))<1e-12,'known_continuum_equal_error':abs(known_sd-broad_known_sd)<1e-12,'continuum_degeneracy_inflates_error':broad_sd/broad_known_sd>50*(sd/known_sd)},
            'limitations':'相同 L2 範數之合成線性譜線與常數雲連續背景；比較已知和擬合背景的誤差膨脹；未用 JWST 光譜、分子截面或非線性輻射傳輸，Δχ² 不等於 Bayes factor，不能判定 DMS、DMDS 或生命存在。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(),ensure_ascii=False,indent=2))
