# 鈣鈦礦太陽能電池經過 16 次冷熱循環仍保有 84% 效能，怎麼判斷受損來自溫差還是時間？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-026-70293-7
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-027
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-027/check.py
關鍵字: G09-027、慕尼黑大學（LMU）、薄膜彈性、疲勞力學、光電轉換、鈣鈦礦太陽能電池
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

玻璃與吸收層的熱膨脹係數不同，溫度改變會在薄膜累積應變。若只增加循環次數，總暴露時間也會增加。要分辨循環疲勞與時間老化，必須在相同總時間下改變循環數，並量界面和晶界的損傷。

## 研究與證據

Cem Yilmaz、Ali Buyruk 等署名 LMU 化學系。研究將界面力學量測與元件熱循環測試相連。

在 −80 至 +80 °C 的試驗下，封裝且加入 DMSLA 的電池經 16 次循環保有初始效能的 84%，對照組為 79%。

## 小郭逐步推理

1. 玻璃限制薄膜自由伸縮。線彈性近似下，熱失配應變隨溫差增加，儲存能量則隨失配應變平方增加。

2. 16 圈、每圈約 90 分鐘，總時間約一天。若所有試驗每圈同樣長，時間與圈數完全共線，單靠終點無法拆分兩項係數。

3. 改良組與對照組各損失 16% 和 21%。保持率提高 5 個百分點，以原損失為分母則減少約 23.8%。要再加入獨立元件，才能估計批次差異。

## 可以推到哪裡

該循環比較每條件一個元件、各六個像素。跨批次推論仍需更多獨立元件。標準照明下的穩態效率與循環後的相對保持率是兩個指標，跨樣本相乘可能失真。

## 自己算一次

若每圈約 90 分鐘，16 圈約多久？能用終點反推固定每圈損耗嗎？

約 24 小時。終點可算等效平均，但早期損失較大，固定衰退率缺乏逐圈證據。

## 數值核對

依圖 4 報告值換算總測試時間、保持率差及相對損失減幅。 程式輸出 about 24 h, 5.0 percentage points, relative loss reduction 23.81%。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-027/check.py

## 來源與查閱範圍

Cem Yilmaz, Ali Buyruk, Yating Shi, Sergej Levashov 等. Perovskite solar cells with enhanced thermal fatigue resistance under extreme temperature cycling (2026)。Nature Communications 原始研究。查讀期刊全文的研究設計、圖 1–4 的力學與熱疲勞對照與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。
https://doi.org/10.1038/s41467-026-70293-7

Cem Yilmaz, Ali Buyruk, Yating Shi, Sergej Levashov 等. 作者與機構署名 · Perovskite solar cells with enhanced thermal fatigue resistance under extreme temperature cycling (2026)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Cem Yilmaz、Ali Buyruk 等署名 LMU 化學系。研究將界面力學量測與元件熱循環測試相連。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13100044/

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-027
