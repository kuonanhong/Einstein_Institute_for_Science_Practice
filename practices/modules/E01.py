"""Scalar paleoclimate proxy assimilation with calibration uncertainty."""
import random,math

def run(seed=20261122):
    rng=random.Random(seed);truth=22.;prior=15.;var=25.;sigma=2.;obs=[truth+rng.gauss(0,sigma) for _ in range(30)]
    mean,v=prior,var
    for y in obs:k=v/(v+sigma**2);mean+=k*(y-mean);v*=(1-k)
    exactvar=1/(1/var+len(obs)/sigma**2);exactmean=exactvar*(prior/var+sum(obs)/sigma**2)
    widevar=1/(1/var+len(obs)/(sigma**2+9))
    return {'parameters':{'seed':seed,'synthetic_proxies':len(obs),'prior_mean_C':prior,'prior_variance':var,'proxy_sigma_C':sigma},'metrics':{'posterior_mean_C':mean,'posterior_sd_C':math.sqrt(v),'batch_mean_error':abs(mean-exactmean),'prior_error_C':abs(prior-truth),'posterior_error_C':abs(mean-truth),'calibration_aware_sd_C':math.sqrt(widevar)},'checks':{'sequential_equals_batch':abs(mean-exactmean)<1e-12 and abs(v-exactvar)<1e-12,'posterior_contracts':v<var,'synthetic_accuracy_improves':abs(mean-truth)<abs(prior-truth),'calibration_uncertainty_widens':widevar>v},'limitations':'單一時片的獨立高斯合成代理資料；不含古地理、年代誤差、海水同位素、PhanDA 真實資料或空間模式，不能重建 4.85 億年氣候。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(),ensure_ascii=False,indent=2))
