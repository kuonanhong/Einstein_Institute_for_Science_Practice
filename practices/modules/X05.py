"""Exact bit-flip repetition code, postselection yield and correlated faults."""
import itertools

def run(seed=20261122):
    p=.05; common=.02; logical=0; accept=0; undetected=0
    for bits in itertools.product([0,1],repeat=3):
        errors=sum(bits); probability=p**errors*(1-p)**(3-errors)
        if errors>=2:logical+=probability
        if errors in (0,3):
            accept+=probability
            if errors==3:undetected+=probability
    correlated=(1-common)*logical+common*(1-logical)
    conditional=undetected/accept
    return {'parameters':{'seed':seed,'physical_bit_flip_probability':p,'common_flip_probability':common,'code':'classical three-bit repetition; bit-flip sector only'},
        'metrics':{'corrected_logical_error':logical,'analytic_logical_error':3*p*p-2*p**3,'postselection_acceptance':accept,'conditional_accepted_error':conditional,'correlated_logical_error':correlated,'discard_fraction':1-accept},
        'checks':{'enumeration_matches_polynomial':abs(logical-(3*p*p-2*p**3))<1e-15,'independent_error_suppression':logical<p,'postselection_yield_accounted':abs(accept+3*p*(1-p)-1)<1e-12,'conditional_error_matches_formula':abs(conditional-p**3/(p**3+(1-p)**3))<1e-15,'correlation_harms_code':correlated>logical},
        'limitations':'只精確列舉三位元 bit-flip 模型，無相位錯誤、量子態、測量故障或邏輯閘。非 Harvard [[8,3,2]]、surface code 或 48 邏輯量子位元重現；低條件錯誤必須連同丟棄率報告。'}

if __name__ == "__main__":
    import json
    print(json.dumps(run(), ensure_ascii=False, indent=2))
