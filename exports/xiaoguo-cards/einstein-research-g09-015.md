# 相機只有一張散斑影像，怎麼分辨不同顏色的波前斜率？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-025-66847-w
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-015
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-015/check.py
關鍵字: G09-015、巴黎理工學院聯盟（IP Paris）／École polytechnique、傅立葉光學、反問題、最小平方法、高光譜波前
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

多芯光纖在不同波長產生可校準的散斑。小角度傾斜會局部平移圖樣。只要這些圖樣及其空間導數足夠獨立，就能從同一個視窗估計各色亮度和兩個方向的位移。

## 研究與證據

Nathalie Lebas、Dimitrios Papadopoulos 署名 LULI，隸屬 École polytechnique、IP Paris、CNRS、CEA 與 Sorbonne Université 等合作單位。

研究以多芯光纖在 Apollon 單脈衝量測中恢復多波長波前，並用稜鏡的差分偏折檢驗。

## 小郭逐步推理

1. 先逐色校準光纖散斑，找出哪些波長的圖樣已可區分。

2. 在小視窗內，圖樣的平移可拆成兩個方向導數。每個波段需估一個亮度和兩個位移係數，三個波段至少要九個獨立約束。

3. 位移除以有效傳播距離得到偏折角，乘波數得到相位梯度。積分後仍需指定參考相位，才能比較微球內外的光程差。

## 可以推到哪裡

波前斜率僅約束相對空間相位，每個波段仍有未知常數。顯微資料與雷射單脈衝展示使用不同光學條件。

## 自己算一次

若兩個歸一化模板相關係數為 0.98，其設計矩陣條件數有多大？

Gram 矩陣特徵值為 1±0.98，設計矩陣條件數為 √99，約 9.95。三波段的完整問題還有梯度模板。

## 數值核對

以兩個自訂模板相關係數核對條件數對光譜重疊的敏感度。 程式輸出 correlation 0.5, condition 1.7321  correlation 0.98, condition 9.9499。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-015/check.py

## 來源與查閱範圍

Baptiste Blochet, Nathalie Lebas, Pascal Berto, Dimitrios Papadopoulos 等. Single-shot hyperspectral wavefront imaging (2025)。Nature Communications 原始研究。查讀期刊全文的研究設計、圖 1–4與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。
https://doi.org/10.1038/s41467-025-66847-w

Baptiste Blochet, Nathalie Lebas, Pascal Berto, Dimitrios Papadopoulos 等. 作者與機構署名 · Single-shot hyperspectral wavefront imaging (2025)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Nathalie Lebas、Dimitrios Papadopoulos 署名 LULI，隸屬 École polytechnique、IP Paris、CNRS、CEA 與 Sorbonne Université 等合作單位。
https://pmc.ncbi.nlm.nih.gov/articles/PMC12774951/

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-015
