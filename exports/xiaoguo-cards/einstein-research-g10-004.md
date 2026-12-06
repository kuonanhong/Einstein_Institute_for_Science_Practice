# 為何只在 750 kHz 設計的彈性波導，能在更寬頻帶維持八字形路徑？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-026-69888-x
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-004
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-004/check.py
關鍵字: G10-004、巴黎理工學院聯盟（IP Paris）／École polytechnique、Bloch色散、幾何光學、有限元素法、漸變聲子晶格
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

射線沿群速度前進。只要不同頻率下的等頻曲線保持相似形狀，它們的法向就可能近似一致。波長和到達時間可以改變，能量路徑仍可能相近。

## 研究與證據

Vignesh Kannan 署名 École polytechnique、CNRS 與 IP Paris 的固體力學實驗室。

作者以漸變矽樑晶格實作彈性波導。圖 2 的兩個模組化設計分別有 192×192 與 256×256 個單元。

## 小郭逐步推理

1. 先在單一晶格上計算等頻曲線。能量沿曲線法向傳遞，在各向異性材料裡可能偏離波向量。

2. 把逐漸變形的單元接起來，局部法向就能沿路轉向。若兩個頻率看到近似相似的輪廓，便有機會走相同路徑。

3. 圖 2 的模組每邊都對應 64 個單元。拼出更大的圖樣後，仍須用實測位移場檢查能量是否集中在目標路線。

## 可以推到哪裡

模組拼接能擴大設計尺寸，實際傳輸損失仍需量測。作者以近似自相似的等頻輪廓提出解釋。頻帶內每個位置的相位和振幅仍可能不同。

## 自己算一次

把 550 kHz 頻寬除以設計頻率會得到什麼？

約 73.3%。改除以頻帶算術中點則是 104.8%。報告相對頻寬時應寫出分母和通帶判準。

## 數值核對

依圖 2 的模組規模與文中導引頻率上下限，核對單元數和兩種頻寬定義。 程式輸出 兩設計分別有 36864、65536 個單元，頻寬 550 kHz，跨 1.678 倍頻程，以頻帶中點計相對寬度 104.76%。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-004/check.py

## 來源與查閱範圍

Charles Dorn, Vignesh Kannan, Ute Drechsler, Dennis M. Kochmann. Graded phononic metamaterials based on scalable microfabrication and design (2026)。Nature Communications 原始研究。查讀期刊全文的研究設計、圖 1–4 與補充資料第 5 節與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。
https://doi.org/10.1038/s41467-026-69888-x

Charles Dorn, Vignesh Kannan, Ute Drechsler, Dennis M. Kochmann. 作者與機構署名 · Graded phononic metamaterials based on scalable microfabrication and design (2026)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Vignesh Kannan 署名 École polytechnique、CNRS 與 IP Paris 的固體力學實驗室。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13057018/

Charles Dorn, Dennis M. Kochmann. Conformally graded metamaterials for elastic wave guidance (2023)。Extreme Mechanics Letters · 延伸文獻。由主文參考資料第 18 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1016/j.eml.2023.102091

Charles Dorn, Dennis M. Kochmann. Ray theory for elastic wave propagation in graded metamaterials (2022)。Journal of the Mechanics and Physics of Solids · 延伸文獻。由主文參考資料第 26 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1016/j.jmps.2022.105049

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-004
