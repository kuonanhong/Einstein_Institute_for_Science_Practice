"""把石墨烯量子點拉成橢圓，為何 s 與 d 軌域開始混合？
原圖半徑給 η≈0.158。教學例反推耦合 4 meV，若忽略失諧會估成 5 meV。
依據 https://doi.org/10.1038/s41586-025-08620-z 與作者稿 2509.04012。"""

from math import sqrt

shape = (11 - 8) / (11 + 8)
coupling = sqrt(10**2 - 6**2) / 2
assert coupling == 4
print(shape, coupling)
