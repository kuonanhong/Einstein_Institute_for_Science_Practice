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

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-004) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-004.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-004.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-004.vtt)

- 0:00 研究問題
- 0:26 研究證據
- 0:57 逐步推導
- 2:39 數值核對
- 3:38 證據限制
- 3:54 延伸研究
- 4:02 自我測驗
- 4:16 解答與來源

## 研究與證據

Vignesh Kannan 署名 École polytechnique、CNRS 與 IP Paris 的固體力學實驗室。

作者以漸變矽樑晶格實作彈性波導。圖 2 的兩個模組化設計分別有 192×192 與 256×256 個單元。

## 小郭逐步推理

1. 先在單一晶格上計算等頻曲線。能量沿曲線法向傳遞，在各向異性材料裡可能偏離波向量。

2. 把逐漸變形的單元接起來，局部法向就能沿路轉向。若兩個頻率看到近似相似的輪廓，便有機會走相同路徑。

3. 圖 2 的模組每邊都對應 64 個單元。拼出更大的圖樣後，仍須用實測位移場檢查能量是否集中在目標路線。

## 公式與成立條件

1. 建立局部色散

   det[K(k,θ)−ω²M(k,θ)]=0

   對凍結幾何的週期單元施加 Bloch 邊界，可把大區域的波動問題縮成局部本徵值表。

   條件　單元幾何在數個晶格間距內變化緩慢。

2. 從等頻曲線讀方向

   v_g=∇_kω_b，v_g·dk=0

   沿等頻曲線移動時 dω=0，所以能量傳輸方向垂直於曲線切線。

   條件　局部單一可微分支、弱損耗。

3. 推導射線彎曲

   dr/dt=∂ω_b/∂k，dk/dt=−(∂ω_b/∂θ)∇θ

   空間漸變使波向量沿路調整。靜態結構中代回全導數可得 dω/dt=0。

   條件　射線近似，忽略模式轉換及強反射。

4. 檢驗跨頻方向穩定性

   k₂(s)=a k₁(s) ⇒ ∂sk₂=a∂sk₁

   若兩條等頻輪廓只相差正的比例常數，對應切線和法向方向一致。需沿整條路徑檢查近似程度。

   條件　各位置須能匹配同一傳播分支，幾何相似本身不保證相同耦入。

5. 量化寬頻的兩種尺度

   B_oct=log₂(800/250)，B_rel=(800−250)/525

   頻寬為 550 kHz，約 1.68 倍頻程。以兩端算術中點 525 kHz 為分母，相對頻寬約 105%。

   條件　這裡使用可見導引的報告區間。若採功率衰減門檻，頻帶需重新界定。

## 未解與延伸問題

- 等頻曲線法向偏差累積到多少會使八字交叉點的能量轉入另一支？（編者延伸）
- 若最佳化目標同時限制到達時間展寬，原本的寬頻範圍會縮小多少？（編者延伸）

## 重算範圍

依圖 2 的模組規模與文中導引頻率上下限，核對單元數和兩種頻寬定義。 其餘研究流程尚待執行。

設計頻率為 750 kHz，實驗與模擬在約 250–800 kHz 都見導引。較高頻率出現不同響應。 作者以近似自相似的等頻輪廓提出解釋。頻帶內每個位置的相位和振幅仍可能不同。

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

. ETH Zürich 漸變晶格設計、實測與分析程式。論文所列公開入口。依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。
https://doi.org/10.3929/ethz-c-000785222

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-004
