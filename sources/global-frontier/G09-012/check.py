"""用三種合成斷層方向驗證 Σ→3Σ+7I 保留滑移方向及 R=0.5。
Source links and scope: G09-012 in exports/global-G09.md. Python 3, standard library.
"""

from math import sqrt, isclose

def unit(vector):
    length = sqrt(sum(x*x for x in vector))
    return [x/length for x in vector]

def direction(stress, normal):
    n = unit(normal)
    traction = [s*x for s, x in zip(stress, n)]
    pressure = sum(t*x for t, x in zip(traction, n))
    return unit([t-pressure*x for t, x in zip(traction, n)])

original = (9, 5, 1)
changed = tuple(3*x + 7 for x in original)
for a, b, c in (original, changed):
    assert (a-b)/(a-c) == 0.5
for normal in ((1, 2, 3), (1, -1, 2), (2, 1, 0)):
    first, second = direction(original, normal), direction(changed, normal)
    assert all(isclose(a, b, abs_tol=1e-12) for a, b in zip(first, second))
    print(normal, first)
