"""教學算例執行兩種步長的單輪更新，核對錯失後的名目水準與分享機率。
Source links and scope: G09-002 in exports/global-G09.md. Python 3, standard library.
"""

from math import exp, isclose

target, state, boundary = 0.1, 0.1, 0.04
miss = int(state > boundary)
levels = [state + rate * (target - miss) for rate in (0.01, 0.1)]
assert all(isclose(a, b) for a, b in zip(levels, (0.091, 0.010)))
# Compare the updated experts on a second observation.
boundary = 0.03
losses = [target * (boundary - a) + max(a - boundary, 0) for a in levels]
weights = [exp(-loss) for loss in losses]
prob = [0.94 * w / sum(weights) + 0.03 for w in weights]
assert isclose(sum(prob), 1) and min(prob) >= 0.03
print('levels', levels, 'next probabilities', prob)
