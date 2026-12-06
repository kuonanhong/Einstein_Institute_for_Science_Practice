# 同一場曼德勒地震，淺層影像看見較慢破裂，怎麼能與深部超剪切傳播並存？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-026-77203-x
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-012
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-012/check.py
關鍵字: G10-012、慕尼黑大學（LMU）、彈性波、逆問題、斷層力學、曼德勒地震破裂速度
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

破裂前緣是一張隨深度和走向變化的到時面。地表攝影、近場強震和遠震反投影取樣的位置不同。讓深部前緣先行的動力模型，可以同時解釋多種時間尺度。

## 研究與證據

Thomas Ulrich、Mathilde Marchandon 等署名 LMU 地球與環境科學系。

2025 年緬甸地震沿實皆斷層破裂約 480 km，靜態測地反演對應矩震級 7.81。

## 小郭逐步推理

1. 地震結束後的位移可以約束累計滑移量。要問滑移如何傳開，還需要時間資訊。

2. 地表攝影只看得到一段淺層，遠處波形則混合不同深度的輻射和路徑效應。

3. 把同一動力模型分別投影成各種觀測，才能檢驗深快淺慢是否同時成立。

## 可以推到哪裡

相同總震矩可由多個滑移分布產生。靜態位移本身不決定破裂速度。模型同時符合多類觀測仍可能有替代解。研究不提供發震日期的預測。

## 自己算一次

知道矩震級與斷層總長，足以判定超剪切嗎？

還缺局部破裂到時梯度和當地剪力波速。震矩只約束最終滑移的加權總量。

## 數值核對

由原文震級換算震矩，按文中向北及南段速度估算距離與時間，並檢查 NPW 對應尺度。未執行反演或動力模擬。 程式輸出 靜態震矩約 6.531e+20 N m，向北尺度 50 km，快速段約 25 s，NPW 時間乘速度對應 245 km。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-012/check.py

## 來源與查閱範圍

Thomas Ulrich, Xiaoyu Zou, Mathilde Marchandon, Nico Schliwa 等. On predictability of slip, rupture geometry, and speed of the 2025 M7.8 Mandalay, Myanmar, earthquake (2026)。Nature Communications 原始研究。查讀期刊全文的研究設計、圖 1–4 的測地反演、動力模擬與到時比較與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。
https://doi.org/10.1038/s41467-026-77203-x

Thomas Ulrich, Xiaoyu Zou, Mathilde Marchandon, Nico Schliwa 等. 作者與機構署名 · On predictability of slip, rupture geometry, and speed of the 2025 M7.8 Mandalay, Myanmar, earthquake (2026)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Thomas Ulrich、Mathilde Marchandon 等署名 LMU 地球與環境科學系。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13669319/

Shengji Wei, Xin Wang, Chenglong Li, Hongyu Zeng 等. Supershear rupture sustained through a thick fault zone in the 2025 M w 7.8 Mandalay earthquake (2025)。Science · 延伸文獻。由主文參考資料第 17 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1126/science.adz2101

Felipe Vera, Angela Carrillo-Ponce, Silvia Crosetto, Ehsan Kosari 等. Supershear Rupture Along the Sagaing Fault Seismic Gap: The 2025 Myanmar Earthquake (2025)。The Seismic Record · 延伸文獻。由主文參考資料第 19 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1785/0320250025

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-012
