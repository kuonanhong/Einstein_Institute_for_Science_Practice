"""JC69 tree-aware rate inference on synthetic four-taxon alignments."""
import math, random, collections

def run(seed=20261122):
    rng=random.Random(seed); n=2400; true_rate=.2
    def transition(a,b,t,rate):
        z=math.exp(-4*rate*t/3)
        return .25+.75*z if a==b else .25-.25*z
    def mutate(a,t):
        u=rng.random(); total=0
        for b in range(4):
            total+=transition(a,b,t,true_rate)
            if u<=total:return b
        return 3
    patterns=collections.Counter()
    for _ in range(n):
        root=rng.randrange(4); left=mutate(root,.3); right=mutate(root,.3)
        patterns[(mutate(left,.4),mutate(left,.4),mutate(right,.4),mutate(right,.4))]+=1
    def likelihood(rate):
        total=0
        for (a,b,c,d),count in patterns.items():
            prob=0
            for root in range(4):
                left=sum(transition(root,i,.3,rate)*transition(i,a,.4,rate)*transition(i,b,.4,rate) for i in range(4))
                right=sum(transition(root,i,.3,rate)*transition(i,c,.4,rate)*transition(i,d,.4,rate) for i in range(4))
                prob+=.25*left*right
            total+=count*math.log(prob)
        return total
    candidates=[(likelihood(k/100),k/100) for k in range(5,101)]
    ll,rate=max(candidates); neutral=likelihood(1)
    rowsum=sum(transition(0,b,.4,rate) for b in range(4))
    return {'parameters':{'seed':seed,'sites':n,'true_rate':true_rate,'internal_branch':.3,'terminal_branch':.4,'model':'JC69, fixed balanced tree'},
        'metrics':{'estimated_rate':rate,'log_likelihood_mle':ll,'log_likelihood_neutral':neutral,'twice_log_likelihood_gain':2*(ll-neutral),'observed_patterns':len(patterns)},
        'checks':{'transition_stochastic':abs(rowsum-1)<1e-12,'recovers_constrained_rate':abs(rate-true_rate)<.05,'rejects_neutral_in_this_simulation':2*(ll-neutral)>100,'site_count_preserved':sum(patterns.values())==n},
        'limitations':'固定四葉樹、單一 JC69 速率及獨立合成位點；非 Zoonomia 240 物種資料，未建模比對錯誤、GC 偏差、枝長不確定度或多重檢定。此 likelihood gain 不直接當作校準 p 值。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2))
