"""用兩種排序的中心值與兩條基線核算第一次真空極值能量。

Joint neutrino oscillation analysis from the T2K and NOvA experiments
https://doi.org/10.1038/s41586-025-09599-3
"""
from math import pi,sin
for m in (.00243,-.00248):
 for L,E in ((295,.6),(810,2)):
  peak=2*1.267*abs(m)*L/pi
  assert abs(sin(1.267*m*L/peak)**2-1)<1e-12
  print('dm2, km, peak GeV, nominal sin²:',m,L,round(peak,4),round(sin(1.267*m*L/E)**2,4))
