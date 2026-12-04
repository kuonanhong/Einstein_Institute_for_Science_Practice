"""GN-z11 的早期紅移為何被修訂？重查三條候選譜線
按早期紅移換回三個靜止波長，再按 JADES 紅移預測 1908.73 Å 線的位置約 22147 Å。
依據 https://doi.org/10.1038/s41550-020-01275-y 與作者稿 2012.06936。"""

rest = [v / 11.957 for v in (19922, 22797, 22823)]
predicted = 1908.73 * 11.603
assert abs(predicted - 22147) < 1
print(rest, predicted, 22823 - predicted)
