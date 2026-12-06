# 用水分子結構分辨兩個溫度時，AUC 達 0.991 究竟保證什麼？
類別: 參考資料
來源: https://doi.org/10.1038/s42004-026-02097-1
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-041
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-041/check.py
關鍵字: G10-041、大阪大學、過冷水、氫鍵、LSI、ROC-AUC
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

0.991 表示成對排序極佳。它沒有指定單一決策門檻，也無法告訴你溫度預測誤差是幾度。

## 研究與證據

大阪大學基礎工學研究科吉川航平、四方志、金鋼、松林伸幸研究過冷水的分子結構描述量。

作者對 200 至 300 K 的 TIP4P/2005 水進行比較。LSI 的 AUC 在等容至少 0.991，等壓至少 0.963。

## 小郭逐步推理

1. 先看配位殼間距

2. 用正負樣本對理解面積

3. 另查跨軌跡泛化

## 可以推到哪裡

等容與等壓是不同物理路徑，不能把兩個下界的差直接當成因果效應。

## 自己算一次

把所有分數取指數後，AUC 與機率校準會怎樣？

排序不變，AUC 不變。新分數未必仍是校準機率。

## 數值核對

換算表 1 後三個 AUC 下界的每千對逆序當量，另用自訂平手分數核對秩公式。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-041/check.py

## 來源與查閱範圍

Kohei Yoshikawa, Kokoro Shikata, Kang Kim, Nobuyuki Matubayasi. Machine learning evaluation of structural descriptors for supercooled water (2026)。Communications Chemistry 原始研究。核對 TIP4P/2005 模擬條件、表 1 後的 LSI 與 ζ 分類下界及 ROC-AUC 定義。
https://doi.org/10.1038/s42004-026-02097-1

Kohei Yoshikawa, Kokoro Shikata, Kang Kim, Nobuyuki Matubayasi. 開放全文 · 過冷水的局部結構能把溫度排得多準 (2026)。同篇公開版本。與主文同一研究，供定位公式與圖表。核對 TIP4P/2005 模擬條件、表 1 後的 LSI 與 ζ 分類下界及 ROC-AUC 定義。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13338221/

J. R. Errington、P. G. Debenedetti. Relationship between structural order and the anomalies of liquid water (2001)。延伸論文。對照局部序參數與水異常之間的物理問題。
https://doi.org/10.1038/35053024

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-041
