"""Synthetic molecular-family leakage and group-holdout benchmark."""
import random, math

def run(seed=20261122):
    rng=random.Random(seed); families=24; per_family=20
    offsets=[rng.gauss(0,2) for _ in range(families)]
    data=[(g, rng.gauss(0,1)) for g in range(families) for _ in range(per_family)]
    rows=[(g,x,.5*x+offsets[g]+rng.gauss(0,.12)) for g,x in data]
    random_train=[r for i,r in enumerate(rows) if i%5!=0]; random_test=[r for i,r in enumerate(rows) if i%5==0]
    group_train=[r for r in rows if r[0]<18]; group_test=[r for r in rows if r[0]>=18]
    def evaluate(train,test):
        # Known physical slope isolates the effect of learned family offsets.
        offsets={}
        for g in {r[0] for r in train}:
            values=[y-.5*x for h,x,y in train if h==g]
            offsets[g]=sum(values)/len(values)
        fallback=sum(y-.5*x for g,x,y in train)/len(train)
        error=[(.5*x+offsets.get(g,fallback)-y) for g,x,y in test]
        return math.sqrt(sum(e*e for e in error)/len(error))
    random_rmse=evaluate(random_train,random_test); group_rmse=evaluate(group_train,group_test)
    shared={r[0] for r in random_train}&{r[0] for r in random_test}
    disjoint={r[0] for r in group_train}.isdisjoint({r[0] for r in group_test})
    return {'parameters':{'seed':seed,'families':families,'members_per_family':per_family,'true_slope':.5,'noise_sd':.12,'family_offset_sd':2},
        'metrics':{'random_split_rmse':random_rmse,'group_holdout_rmse':group_rmse,'optimism_ratio':group_rmse/random_rmse,'random_split_shared_families':len(shared),'held_out_families':6},
        'checks':{'group_split_is_disjoint':disjoint,'random_split_leaks_family_identity':len(shared)==families,'distribution_shift_detected':group_rmse>3*random_rmse,'in_distribution_residual_small':random_rmse<.25},
        'limitations':'合成化學系列與家族截距回歸，已知斜率用來隔離切分影響；沒有下載 Boltz 權重或實驗親和力。此結果不衡量 Boltz-2 成績，也無法排除任何大型模型的預訓練洩漏。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2))
