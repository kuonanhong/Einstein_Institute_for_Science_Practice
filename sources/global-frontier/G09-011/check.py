"""逐一枚舉十種留一方式。目標 0.25 時，預留規則的平均損失為 0.2，直接校準則為 0.3。
Source links and scope: G09-011 in exports/global-G09.md. Python 3, standard library.
"""

from fractions import Fraction

# A finite population without ties; the unseen position is uniformly random.
thresholds = list(range(1, 11))
alpha = Fraction(1, 4)
losses = []
naive = []
for held in thresholds:
    calibration = [x for x in thresholds if x != held]
    choices = []
    for reserve in (1, 0):
        size = len(calibration) + reserve
        chosen = next((v for v in range(11)
                       if sum(x > v for x in calibration) + reserve <= alpha*size), 10)
        choices.append(chosen)
    losses.append(int(held > choices[0]))
    naive.append(int(held > choices[1]))
assert Fraction(sum(losses), 10) < alpha < Fraction(sum(naive), 10)
assert (sum(losses), sum(naive)) == (2, 3)
assert Fraction(1, 10)*100-1 == 9
print('Expected loss, corrected and naive:', sum(losses)/10, sum(naive)/10)
