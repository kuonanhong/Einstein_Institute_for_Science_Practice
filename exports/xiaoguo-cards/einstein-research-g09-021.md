# 歷史氣溫缺測大片海域，怎麼檢驗深度學習補出的聖嬰事件？
類別: 參考資料
來源: https://doi.org/10.1126/sciadv.adp0558
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-021
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-021/check.py
關鍵字: G09-021、慕尼黑工業大學（TUM）、空間統計、傅立葉卷積、交叉驗證、歷史氣候補值
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

把完整氣候模擬留在測試集，套用歷史測站實際缺測圖樣，才有可比較的隱藏真值。再以近代觀測做遮蔽試驗，檢查模型能否保留區域振幅和極端事件。

## 研究與證據

Niklas Boers 列 TUM 工程與設計學院 Earth System Modelling。研究由跨校團隊完成。

依表 1，LaMa 的逐格時間 RMSE 再做空間平均為 0.64 °C，克利金法為 0.81 °C，相對降低約 21%。

## 小郭逐步推理

1. 保留實際缺測的地理形狀。隨機挖掉零散格點，通常比重建整片海域容易。

2. 用同一遮罩比較模型，再說明先沿時間或空間計分。表 1 若先逐格算時間誤差，改善約 21%。若先逐月算空間誤差，改善約 16.8%。

3. 最後單獨看熱帶太平洋。即使全球平均誤差小，模型仍可能把一次事件的峰值壓低，或把高峰錯移一個月。

## 可以推到哪裡

測試真值主要來自留出的氣候模擬，歷史缺測處仍無直接觀測可比。非線性開根號及遮罩權重使兩種平均次序各有意義。

## 自己算一次

0.64 與 0.81 °C 的差 0.17 °C，為何報告改善約 21%？

以基準 0.81 為分母，0.17/0.81≈20.99%。溫度差與相對誤差降低有不同單位。

## 數值核對

按表 1 已取整的兩組 RMSE 重算相對改善。 程式輸出 20.988%  16.807%。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-021/check.py

## 來源與查閱範圍

Nils Bochow, Anna Poltronieri, Martin Rypdal, Niklas Boers. Reconstructing historical climate fields with deep learning (2025)。Science Advances 原始研究。查讀期刊全文的研究設計、表 1 和圖 2–5與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。
https://doi.org/10.1126/sciadv.adp0558

Nils Bochow, Anna Poltronieri, Martin Rypdal, Niklas Boers. 作者與機構署名 · Reconstructing historical climate fields with deep learning (2025)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Niklas Boers 列 TUM 工程與設計學院 Earth System Modelling。研究由跨校團隊完成。
https://pmc.ncbi.nlm.nih.gov/articles/PMC11963980/

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-021
