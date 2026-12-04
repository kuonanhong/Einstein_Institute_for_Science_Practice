# 同一段斷層在一次大地震中為何能停下又重新滑動？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-026-71722-3
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-024
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-024/check.py
關鍵字: G09-024、慕尼黑大學（LMU）、彈性波、斷層摩擦、數值偏微分方程、東北外海地震
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

滑速降低後，摩擦強度可快速恢復，讓局部先停止滑動。鄰區繼續破裂產生的動態應力再度超過恢復後的強度時，原區段便可能重啟。最後的滑移量會把這兩次脈衝加在一起。

## 研究與證據

Alice-Agnes Gabriel 的作者隸屬包含 LMU 地球與環境科學系。論文以日本東北外海地震為研究對象。

2011 年東北外海地震的優選三維模擬在下傾方向形成可重啟的短脈衝，上傾方向則出現較持續的滑動。

## 小郭逐步推理

1. 斷層上的可用剪應力隨鄰區發出的彈性波而改變。局部滑速降低時，摩擦也可能快速恢復。

2. 要判斷能否重啟，需一起看停滑時的強度餘裕、之後增加的摩擦強度，以及新到達的應力擾動。

3. 優選情境在海溝附近可產生約 50 公尺滑移。比較模型時還需檢查高頻波形，它對短脈衝比最終位移敏感。

## 可以推到哪裡

這是可產生觀測特徵的一組物理情境，應力初值與摩擦演化仍有多組可能。局部滑移峰值與空間平均應力降不能直接相乘估總能量。

## 自己算一次

一個 4 秒、峰值 2 m/s 的三角脈衝，與兩個各 2 秒、同峰值的三角脈衝，能用總滑移區分嗎？

兩者面積都是 4 公尺。還要量測停滑時段或由波形限制滑速歷史。

## 數值核對

對兩組自訂滑速時間序列做梯形積分，檢驗相同總滑移對應不同時序。 程式輸出 one pulse 4.0 m, two pulses 4.0 m。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-024/check.py

## 來源與查閱範圍

Jeremy Wing Ching Wong, Alice-Agnes Gabriel, Wenyuan Fan. Dynamic restrengthening and fault heterogeneity explain megathrust earthquake complexity (2026)。Nature Communications 原始研究。查讀期刊全文的研究設計、圖 2–7 與模擬參數與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。
https://doi.org/10.1038/s41467-026-71722-3

Jeremy Wing Ching Wong, Alice-Agnes Gabriel, Wenyuan Fan. 作者與機構署名 · Dynamic restrengthening and fault heterogeneity explain megathrust earthquake complexity (2026)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Alice-Agnes Gabriel 的作者隸屬包含 LMU 地球與環境科學系。論文以日本東北外海地震為研究對象。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13323747/

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-024
