"""Recomputation trade-off on a Fibonacci DAG; not Williams simulation."""
def run(seed=20261122):
    n=24; memo={0:0,1:1}; calls_m=0
    def m(k):
        nonlocal calls_m
        calls_m+=1
        if k not in memo:memo[k]=m(k-1)+m(k-2)
        return memo[k]
    answer=m(n); calls_r=0; peak=0
    def r(k,depth=1):
        nonlocal calls_r,peak
        calls_r+=1;peak=max(peak,depth)
        return k if k<2 else r(k-1,depth+1)+r(k-2,depth+1)
    recomputed=r(n); a,b=0,1
    for _ in range(n):a,b=b,a+b
    return dict(parameters=dict(seed=seed,n=n),metrics=dict(answer=answer,memo_calls=calls_m,recompute_calls=calls_r,memo_value_slots=len(memo),recursive_peak_frames=peak,rolling_value_slots=2,answer_bits=answer.bit_length()),checks={'equal_outputs':answer==recomputed==a,'recompute_cost':calls_r>100*calls_m,'space_accounting':peak==n and len(memo)==n+1},limitations='Value slots and Python call frames are separately reported, not bit complexity. Fibonacci has special algebraic structure; this is not the general O(sqrt(t log t)) Turing-machine simulation.')
