"""由 0.5 換得 3 比 1，並驗算人口或輻射速率不同可產生相同偏振。
Source links and scope: G09-005 in exports/global-G09.md. Python 3, standard library.
"""

for population_ratio, rate_ratio in [(3, 1), (1, 3), (1.5, 2)]:
    intensity_ratio = population_ratio * rate_ratio
    polarization = (intensity_ratio - 1) / (intensity_ratio + 1)
    assert polarization == 0.5
    print(population_ratio, rate_ratio, polarization)
