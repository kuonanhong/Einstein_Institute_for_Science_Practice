# 氮化硼奈米管的相干時間延長三百倍，應該拿哪兩個時間相比？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-025-67538-2
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-007
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-007/check.py
關鍵字: G10-007、慕尼黑工業大學（TUM）、自旋回波、雜訊頻譜、對數迴歸、奈米管相干時間
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

要先說明操控序列與分母。表 1 的 CPMG 首末時間比約 264。改用自旋鎖定的約 16 μs 和約 50 ns 的短時間尺度，才會得到約 320。

## 研究與證據

Roberto Rizzato、Andrea Alberdi Hidalgo 等署名 TUM 自然科學學院化學系。

作者量測取向分散的氮化硼奈米管自旋缺陷群。CPMG 脈衝由 1 增到 1024 個，表列相干時間從 45 ns 增至 11871 ns。

## 小郭逐步推理

1. 回波會抵消緩慢相位漂移。縮短翻轉間隔相當於換一段頻帶觀察環境。

2. 每一列 T₂ 已經是一次擬合。當曲線尾端不足，固定形狀會影響下一層的冪律分析。

3. 讀到倍數先查脈衝序列、起點與終點，讀到斜率再查哪些列固定了參數。

## 可以推到哪裡

群體訊號混合多種環境，單一缺陷的相干分布仍待量測。衰減曲線的 R² 與跨列冪律擬合的 R² 衡量不同誤差。指數本身無法唯一識別雜訊浴。

## 自己算一次

若報告 11871/45，能稱為自旋鎖定增益嗎？

這兩列都屬 CPMG。自旋鎖定量的是旋轉座標中的鬆弛，需另列驅動條件與參照時間。

## 數值核對

讀取原文表 1 的 11 列，實際重擬兩組等權對數斜率並核算時間比。未重擬原始回波。 程式輸出 全表對數斜率 0.7971，僅伸展指數自由擬合 8 列為 0.7838，首末時間比 263.80。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-007/check.py

## 來源與查閱範圍

Roberto Rizzato, Andrea Alberdi Hidalgo, Linyan Nie, Elena Blundo 等. Quantum sensing with spin defects in boron nitride nanotubes (2025)。Nature Communications 原始研究。查讀期刊全文的研究設計、圖 3、表 1 與自旋鎖定結果與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。
https://doi.org/10.1038/s41467-025-67538-2

Roberto Rizzato, Andrea Alberdi Hidalgo, Linyan Nie, Elena Blundo 等. 作者與機構署名 · Quantum sensing with spin defects in boron nitride nanotubes (2025)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Roberto Rizzato、Andrea Alberdi Hidalgo 等署名 TUM 自然科學學院化學系。
https://pmc.ncbi.nlm.nih.gov/articles/PMC12722255/

Hannah L. Stern, Qiushi Gu, John Jarman, Simone Eizagirre Barker 等. Room-temperature optically detected magnetic resonance of single defects in hexagonal boron nitride (2022)。Nature Communications · 延伸文獻。由主文參考資料第 41 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1038/s41467-022-28169-z

Hannah L. Stern, Carmem M. Gilardoni, Qiushi Gu, Simone Eizagirre Barker 等. A quantum coherent spin in hexagonal boron nitride at ambient conditions (2024)。Nature Materials · 延伸文獻。由主文參考資料第 42 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1038/s41563-024-01887-z

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-007
