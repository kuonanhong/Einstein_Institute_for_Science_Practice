"""核對表 I 總天數、第四期淨率及條件式曝光收益。

Solar neutrino measurements using the full data period of Super-Kamiokande-IV
https://doi.org/10.1103/PhysRevD.109.092001
"""
from math import hypot,sqrt
T=sum([1496,791,548,2970]);s=lambda k:hypot(.014/sqrt(k),.040)
gain=1-s(2)/s(1)
assert T==5805 and .027<gain<.029
print('days',T,'events/day',round(65443/2970,4),'sigma now, doubled',s(1),s(2),'gain',round(gain,5))
