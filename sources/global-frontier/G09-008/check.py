"""等角三粒子教學模型以解析解與數值掃描交叉檢查，曲率增八倍時半徑減半。
Source links and scope: G09-008 in exports/global-G09.md. Python 3, standard library.
"""

from math import sqrt

for curvature in (1, 8):
    radius = (1/(sqrt(3)*curvature))**(1/3)
    def energy(r):
        return 1.5*curvature*r*r + sqrt(3)/r
    estimate = min((i/10000 for i in range(1, 20001)), key=energy)
    assert abs(estimate-radius) < 0.0001
    print(curvature, radius, estimate)
