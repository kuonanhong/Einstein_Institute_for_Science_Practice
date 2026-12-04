"""以合成三刺激座標核對加白反解，白光份額 0.75 時匹配誤差放大四倍。
Source links and scope: G09-007 in exports/global-G09.md. Python 3, standard library.
"""

from math import isclose

target = (0.10, 0.85, 0.05)
white = (1/3, 1/3, 1/3)
fraction = 0.75
matched = [(1-fraction)*t + fraction*w for t, w in zip(target, white)]
inferred = [(m-fraction*w)/(1-fraction) for m, w in zip(matched, white)]
assert all(isclose(x, y) for x, y in zip(inferred, target))
print('Synthetic recovery:', inferred, 'error amplification:', 1/(1-fraction))
