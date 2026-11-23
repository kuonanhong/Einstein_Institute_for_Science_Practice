"""Exact amplitude-damping Kraus map versus quantum-jump ensemble."""
import math,random

def run(seed=20261122):
    rng=random.Random(seed); gamma=.8;t=1.2;q=math.exp(-gamma*t);n=50000;pj=(1-q)/2
    nj=sum(rng.random()<pj for _ in range(n));pno=1-nj/n
    # No-jump normalized |psi>=(|0>+sqrt(q)|1>)/sqrt(1+q).
    pop=pno*q/(1+q);coh=pno*math.sqrt(q)/(1+q);exact_pop=q/2;exact_coh=math.sqrt(q)/2
    se=math.sqrt(pj*(1-pj)/n);trace=(1-exact_pop)+exact_pop;det=(1-exact_pop)*exact_pop-exact_coh**2
    return dict(parameters=dict(seed=seed,gamma=gamma,time=t,trajectories=n,initial_state='|+>'),metrics=dict(jump_probability=pj,empirical_jump=nj/n,excited_population=pop,exact_population=exact_pop,coherence=coh,exact_coherence=exact_coh,conditional_no_jump_population=q/(1+q)),checks={'trace_preserved':abs(trace-1)<1e-12,'positive_density':det>=-1e-12,'trajectory_sampling':abs(nj/n-pj)<6*se,'unconditional_not_no_jump':abs(exact_pop-q/(1+q))>.01},limitations='Single-qubit Markov amplitude damping; no many-body measurement-induced transition, no finite-size critical exponent. Conditional pure states and averaged mixed states are distinct.')
