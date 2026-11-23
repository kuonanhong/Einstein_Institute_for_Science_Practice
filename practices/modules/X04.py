"""OU critical-slowing indicators versus increased-noise confounding."""
import math, random

def run(seed=20261122):
    rng=random.Random(seed); n=80000
    def simulate(rate,sigma):
        phi=math.exp(-rate); innovation=sigma*math.sqrt((1-phi*phi)/(2*rate)); x=0; values=[]
        for i in range(n+1000):
            x=phi*x+rng.gauss(0,innovation)
            if i>=1000:values.append(x)
        mean=sum(values)/n; variance=sum((v-mean)**2 for v in values)/n
        ac=sum((values[i]-mean)*(values[i+1]-mean) for i in range(n-1))/sum((v-mean)**2 for v in values[:-1])
        return variance,ac
    base=simulate(.4,.3); slow=simulate(.1,.3); noisy=simulate(.4,.6)
    return {'parameters':{'seed':seed,'sample_count_per_scenario':n,'baseline_rate':.4,'slow_rate':.1,'baseline_sigma':.3,'noise_control_sigma':.6,'time_step':1},
        'metrics':{'baseline_variance':base[0],'baseline_ar1':base[1],'slow_variance':slow[0],'slow_ar1':slow[1],'noise_only_variance':noisy[0],'noise_only_ar1':noisy[1],'theory_baseline_ar1':math.exp(-.4),'theory_slow_ar1':math.exp(-.1)},
        'checks':{'baseline_autocorrelation_calibrated':abs(base[1]-math.exp(-.4))<.02,'slow_autocorrelation_calibrated':abs(slow[1]-math.exp(-.1))<.02,'slowing_increases_both_indicators':slow[0]>base[0]*3 and slow[1]>base[1]+.15,'noise_increases_variance_without_slowing':noisy[0]>base[0]*3 and abs(noisy[1]-base[1])<.03},
        'limitations':'三個平穩合成 OU 區段；未載入 AMOC 海溫代理，沒有估計或預測崩潰年份。實際系統的有色噪音、觀測誤差與非平穩強迫也會改變自相關，故兩指標仍不足以確立臨界點。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2))
