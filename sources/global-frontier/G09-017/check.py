"""比較自訂六片鏈的解析乘積與複數傳遞，驗證純延遲只改變單節相位。

來源 10.1038/s41467-024-47525-9，圖 2–5。算例範圍見同目錄 manifest.json。
"""

from cmath import exp
from math import isclose

omega = mass = stiffness = 1.0
damping = 1 / 1.2
for delay in [0, 0.4]:
    gain = stiffness * exp(-1j * omega * delay) / (stiffness - mass * omega**2 + 1j * damping * omega)
    ratio = abs(gain**5)
    assert isclose(ratio, 1.2**5)
print(f"sixth / first = {ratio:.5f}")
