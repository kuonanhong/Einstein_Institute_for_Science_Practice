"""核算作者所報效率對應的臨界電流比

A scaling relation of vortex-induced rectification effects in a superconducting thin-film heterostructure
https://doi.org/10.1038/s42005-025-02118-w
"""
eta = 0.15
ratio = (1 + eta) / (1 - eta)
assert abs((ratio - 1) / (ratio + 1) - eta) < 1e-14
print(f"Critical-current ratio {ratio:.6f}, reversed {1/ratio:.6f}")
