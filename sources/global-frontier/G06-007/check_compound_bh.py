"""Enumerate the two independent constructions in Barber & Samworth, Appendix B.1–B.2.
Run with Python 3.8+; all thresholds and probability masses use exact fractions.
"""
from fractions import Fraction as F
from itertools import product


def bh(p_values, alpha):
    m = len(p_values)
    ranks = [r for r, p in enumerate(sorted(p_values), 1) if p <= alpha*r/m]
    threshold = alpha * max(ranks, default=0) / m
    return [i for i, p in enumerate(p_values) if ranks and p <= threshold]


def evaluate(states, true_nulls, alpha):
    m = len(states[0][1])
    assert sum(prob for prob, _ in states) == 1
    # The left side is a step function, so only its jump locations need checking.
    thresholds = {p[i] for _, p in states for i in true_nulls}
    for t in thresholds:
        count = sum(prob*sum(p[i] <= t for i in true_nulls) for prob, p in states)
        assert count <= m*t
    fdr = F(0)
    counts = []
    for prob, p in states:
        selected = bh(p, alpha)
        false = len(true_nulls.intersection(selected))
        fdr += prob * F(false, max(1, len(selected)))
        counts.append((len(selected), false))
    return fdr, counts


def two_state_case(m, k):
    alpha = F(1, 2*k)
    assert m >= 3*k
    low, mid = F(1,m), F(3,2*m)
    null_count = m-3*k+2
    states = [
        (F(1,2), [first, low] + [1]*(null_count-2) + [low]*(2*k-1) + [mid]*(k-1))
        for first in [mid, 1]
    ]
    fdr, counts = evaluate(states, set(range(null_count)), alpha)
    assert counts == [(3*k,2), (2*k,1)] and fdr == F(7,6)*alpha
    return fdr, counts


def global_null_case(m, alpha):
    first = [(alpha/m,alpha), (2*alpha/m,alpha/2), (1,1-3*alpha/2)]
    second = [(2*alpha/m,alpha/2), (1,1-alpha/2)]
    states = [(w*v,[p,q]+[1]*(m-2)) for (p,w),(q,v) in product(first,second)]
    fdr, _ = evaluate(states, set(range(m)), alpha)
    assert fdr == alpha + alpha**2/4
    return fdr


if __name__ == '__main__':
    for k in (5,10,20):
        m, alpha = 4*k, F(1,2*k)
        fdr, counts = two_state_case(m,k)
        print(f'm={m}, alpha={alpha}, (rejections,false)={counts}, FDR={fdr}, ratio={fdr/alpha}')
    print('Global null, m=40, alpha=1/20: FDR =', global_null_case(40,F(1,20)))
