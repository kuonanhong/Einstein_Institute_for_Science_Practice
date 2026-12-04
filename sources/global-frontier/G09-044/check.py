"""iTransformer 將注意力轉向變量，計算成本何時下降？
N=24、T=96 時元素比為 1/16，N=192 時為 4。ECL 表列 MSE 相對下降 7.29%。
依據 https://proceedings.iclr.cc/paper_files/paper/2024/hash/2ea18fdc667e0ef2ad82b2b4d65147ad-Abstract-Conference.html 與作者稿 2310.06625v4。"""

ratios = [(n / 96)**2 for n in (24, 192)]
assert ratios == [1/16, 4]
print(ratios, 100 * (1 - 0.178 / 0.192))
