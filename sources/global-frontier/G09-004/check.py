"""用無因次負載掃描核對匹配點。若維持 350 mW/m² 十小時，條件能量為 3.50 Wh/m²。
Source links and scope: G09-004 in exports/global-G09.md. Python 3, standard library.
"""

def relative_power(ratio):
    return 4 * ratio / (1 + ratio)**2

grid = [i / 100 for i in range(501)]
assert max(grid, key=relative_power) == 1
print('Optimum load/internal resistance = 1')
print('Hypothetical ten-hour energy:', 350 / 1000 * 10, 'Wh/m²')
