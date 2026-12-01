# 若每一對近鄰自旋的兩體糾纏都測不到，能否排除多體糾纏？
類別: 參考資料
來源: https://doi.org/10.1038/s41567-023-02259-1
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G05-009
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G05-009/check_fisher.py
關鍵字: G05-009、美國橡樹嶺國家實驗室（ORNL）及合作者、三角晶格、量子糾纏、中子散射、量子費雪資訊
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

不能。KYbSe₂ 在 0.3 K 的近鄰自旋對沒有跨過雙體門檻，同溫度下的集體 Fisher 資訊卻見證至少四體糾纏。

## 研究與證據

第一作者在作者稿列橡樹嶺中子散射部。團隊以 ORNL 的散裂中子源測量低溫三角晶格磁體的動態散射。

0.3 K 的圖表輸出為 nQFI=3.44061，圖 4(c) 所附誤差約 0.141。從圖 4(b) 另作有限窗積分得到 3.52902，相同的四體判讀對這兩種數值都成立。

## 小郭逐步推理

1. 逐對檢查的對象是把其他所有自旋取跡後的約化態。在旋轉對稱條件下，最近鄰的 G≈−0.159 未低於 −0.25。

2. K 點光譜測的是整個晶格的一個集體響應。以熱核加權後，圖 4(c) 的 nQFI≈3.441，跨越三可產生態的上界 3。

3. 歸一化積分隨強度線性變化。中央值若整體降低超過約 12.8%，就會跌至四體門檻以下，這使絕對標定成為實驗的一部分。

## 可以推到哪裡

這個充分判準提供糾纏深度的下限。要推斷特定糾纏拓撲，尚需獨立觀測。

## 自己算一次

若同一條 0.3 K 光譜的強度整體下調 15%，其中央值還能見證多少體？

0.85×3.44061≈2.925，超過 2，仍能見證至少三體。僅憑這個值已無法保證四體。

## 數值核對

原檔模式已實跑出版者圖 4(b) 的三條數列。無參數模式離線加總四段已計算積分。完整執行方法見研究實作。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G05-009/check_fisher.py

## 來源與查閱範圍

A. Scheie, E. A. Ghioldi, J. Xing 等. Proximate spin liquid and fractionalization in the triangular antiferromagnet KYbSe₂ (2023)。線上出版於 2023 年，Nature Physics 20（2024），74–81。核對作者、機構、來源資料索引與研究結論。
https://doi.org/10.1038/s41567-023-02259-1

A. O. Scheie 等. Witnessing quantum criticality and entanglement in the triangular antiferromagnet KYbSe₂ (2021)。2021 年首發的作者稿及補充方法。核讀圖 4 與補充資料的動態響應、兩體見證及歸一化公式。
https://arxiv.org/pdf/2109.11527

A. Scheie 等. Source Data Fig. 4 — static correlations, energy spectra and normalized QFI (2023)。期刊圖 4 的公開來源 ZIP。已下載核對雜湊，讀取 Fig4(a)、三個 (b) 檔及 (c)，用獨立梯形積分比較。
https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-023-02259-1/MediaObjects/41567_2023_2259_MOESM6_ESM.zip

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G05-009
