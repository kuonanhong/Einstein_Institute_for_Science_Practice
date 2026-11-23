"""Synthetic synapse multiplicity against a spatially weighted null."""
import math, random, collections

def run(seed=20261122):
    rng=random.Random(seed); n=35; recall=.8
    pairs=[(i,j) for i in range(n) for j in range(n) if i!=j]
    weights=[math.exp(-abs(i-j)/5) for i,j in pairs]
    def poisson(mu):
        threshold=math.exp(-mu); product=1; k=0
        while product>threshold:k+=1;product*=rng.random()
        return k-1
    truth={pair:poisson(.28*w) for pair,w in zip(pairs,weights)}
    for i in range(0,30,3):truth[(i,i+1)]+=9
    observed={pair:sum(rng.random()<recall for _ in range(count)) for pair,count in truth.items()}
    observed_total=sum(observed.values()); strong=sum(v>=4 for v in observed.values())
    null=[]
    for _ in range(80):
        allocation=collections.Counter(rng.choices(pairs,weights=weights,k=observed_total))
        null.append(sum(v>=4 for v in allocation.values()))
    corrected=observed_total/recall; true_total=sum(truth.values())
    return {'parameters':{'seed':seed,'neurons':n,'recall':recall,'null_repeats':80,'strong_pair_threshold':4},
        'metrics':{'true_synapses':true_total,'observed_synapses':observed_total,'recall_corrected_synapses':corrected,'strong_pairs':strong,'null_mean_strong_pairs':sum(null)/len(null),'permutation_p_plus_one':(1+sum(x>=strong for x in null))/(1+len(null))},
        'checks':{'thinning_does_not_add_synapses':observed_total<=true_total,'recall_correction_within_tolerance':abs(corrected-true_total)/true_total<.2,'multiplicity_exceeds_spatial_null':strong>max(null),'null_sample_resolution_reported':len(null)==80},
        'limitations':'合成有向多重圖；零模型保留距離權重與總突觸數，未保留每個神經元的度數。召回率假定均一且已知，沒有執行 H01 分割或功能推論，突觸多重性不等於強度或記憶。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2))
