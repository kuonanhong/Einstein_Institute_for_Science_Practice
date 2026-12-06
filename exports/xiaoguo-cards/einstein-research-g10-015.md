# 全球碳收支修訂後，為何表中各欄相加與公布殘差差了 0.08 GtC/年？
類別: 參考資料
來源: https://doi.org/10.1038/s41586-025-09802-5
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-015
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-015/check.py
關鍵字: G10-015、慕尼黑大學（LMU）、全球碳循環、質量守恆、誤差傳播、全球碳收支
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

各欄在出版時分別取整，殘差則可用更高精度的原值計算。還要注意陸地碳匯與扣除土地利用排放後的淨陸匯定義不同。這兩項檢查能避免把顯示精度或重複扣帳誤判成遺失碳。

## 研究與證據

Clemens Schwingshackl、Julia Pongratz 等署名 LMU 地理學系。

修訂把表列陸地碳匯從 3.2 調到 2.7，海洋碳匯從 2.9 調到 3.1，單位皆為 GtC/年。

## 小郭逐步推理

1. 先問表格比較的是同一段時間的兩版估計，還是兩個不同年代。這裡是前者。

2. 接著查陸地吸收項有沒有扣土地利用排放，再決定公式裡是否另列 L。

3. 最後分兩層看差值。小數取整可解釋手算與印刷值的差距，實際收支的不確定性還受各項共變影響。

## 可以推到哪裡

改動來自同一時段的預算修訂，不能當作兩個年代之間的實測趨勢。取整足以容許這個差距。確認每一位小數仍須取得未取整資料，接近零的中心值也未消除不確定度。

## 自己算一次

若某份資料只給淨陸匯 N，還要在來源端加 L 嗎？

在本表 N=S−L 的定義下，直接用 F−N−O−A。再加一次 L 會把殘差推高整個土地利用排放量。

## 數值核對

以原文表 1 兩版已取整中心值重算淨陸匯、收支殘差並與印刷值比較。未重跑全球碳循環模型。 程式輸出 GCB2024 淨陸匯 2.1、殘差 -0.5（原表 -0.4），This study 淨陸匯 1.5、殘差 -0.1（原表 -0.02），單位 GtC/年。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-015/check.py

## 來源與查閱範圍

Pierre Friedlingstein, Corinne Le Quéré, Michael O’Sullivan, Judith Hauck 等. Emerging climate impact on carbon sinks in a consolidated carbon budget (2026)。Nature 原始研究。查讀期刊全文的研究設計、表 1 的 2014–2023 年均收支及圖 2 的氣候效應比較與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。
https://doi.org/10.1038/s41586-025-09802-5

Pierre Friedlingstein, Corinne Le Quéré, Michael O’Sullivan, Judith Hauck 等. 作者與機構署名 · Emerging climate impact on carbon sinks in a consolidated carbon budget (2026)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Clemens Schwingshackl、Julia Pongratz 等署名 LMU 地理學系。
https://pmc.ncbi.nlm.nih.gov/articles/PMC12727495/

Nicolas Gruber, Dominic Clement, Brendan R. Carter, Richard A. Feely 等. The oceanic sink for anthropogenic CO 2 from 1994 to 2007 (2019)。Science · 延伸文獻。由主文參考資料第 4 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1126/science.aau5153

Lea Dorgeist, Clemens Schwingshackl, Selma Bultan, Julia Pongratz. A consistent budgeting of terrestrial carbon fluxes (2024)。Nature Communications · 延伸文獻。由主文參考資料第 17 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1038/s41467-024-51126-x

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-015
