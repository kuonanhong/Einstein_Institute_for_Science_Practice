"""Autoformer 如何從頻域找出值得重用的時間延遲？
教學例在延遲 4 得到 4，在延遲 2 得到 −4。原表該列 MSE 相對減少 30.14%。
依據 https://proceedings.neurips.cc/paper/2021/hash/bcc0d400288793e8bdcd7c19a8ac0c2b-Abstract.html 與作者稿 2106.13008v5。"""

x = [1, 0, -1, 0] * 2
corr = [sum(v * x[(t-lag) % len(x)] for t, v in enumerate(x)) for lag in range(len(x))]
assert corr[4] == 4 and corr[2] == -4
print(corr, 100 * (1 - 0.255 / 0.365))
