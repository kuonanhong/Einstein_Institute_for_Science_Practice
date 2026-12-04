# 全球前沿第九輯 · 博士級論文導讀

# 伴星最暗時的幾個測點，怎麼縮小中子星質量的誤差？

PSR J0952-0607: Tightening a Record-high Neutron Star Mass

學門：E05, P01, M06
機構：史丹佛大學與加州大學柏克萊分校
關係：Romani、Beleznay 列史丹佛物理系，Filippenko、Brink、Zheng 列柏克萊天文系。團隊結合 Keck 光度與光譜。
機構 ni2026-021：Romani、Beleznay 列史丹佛物理系，Filippenko、Brink、Zheng 列柏克萊天文系。團隊結合 Keck 光度與光譜。 [1](<https://doi.org/10.3847/1538-4357/ae28c5>) [2](<https://profiles.stanford.edu/roger-romani>) [3](<https://arxiv.org/html/2512.05099v1>)
機構 ni2026-025：Filippenko、Brink、Zheng 列柏克萊天文系。 [1](<https://doi.org/10.3847/1538-4357/ae28c5>) [3](<https://arxiv.org/html/2512.05099v1>)
狀態：由作者稿表一重算兩種樣本的質量差 8.61%，並算出傾角在 60.2° 附近每度約影響質量 3.0%。
查核：2026-12-05

## 研究問題

為什麼量黑寡婦伴星最暗時的亮度，有助於秤中子星？

黑寡婦脈衝星加熱伴星的一面。望遠鏡看到的譜線偏向發亮的表面，伴星的質心速度還得經模型校正。新研究補進軌道最暗相位的雙色測光，並重新處理徑向速度，讓同一個約 2.35 太陽質量的估計更精確。

## 前沿意義

大質量中子星限制緻密物質的狀態方程。要判斷哪一條理論曲線真的被排除，必須追蹤表面加熱、幾何傾角與異常譜點如何共同影響質量尾端。

## 先備理論

- 克卜勒第三定律
- 都卜勒光譜
- 誤差傳播

## 形式系統

```text
Mₙ=P K꜀(Kₙ+K꜀)²/(2πG sin³i)
```

- P 是週期，Kₙ、K꜀ 是脈衝星與伴星的質心視向速度半振幅。
- i=90° 表示側視，Mₙ 為中子星質量，G 為重力常數。

假設：
- 近圓軌道，忽略單圈內質量轉移。
- 用加熱模型修正譜線的光心偏移。

光譜只給投影速度。對傾角的誤判會透過三次方放大。

## 核心理論推導

### 1. 量出軌道投影

```text
a sin i=P(Kₙ+K꜀)/(2π)
```

兩天體繞質心反向運行，軌道半徑相加就是兩者間距 a。 [1](<https://doi.org/10.3847/1538-4357/ae28c5>) [3](<https://arxiv.org/html/2512.05099v1>)

成立條件：兩條速度曲線使用相同週期與相位零點。

### 2. 分配總質量

```text
Mₙ/(Mₙ+M꜀)=K꜀/(Kₙ+K꜀)
```

質心兩側的動量大小相等，速度較小的一側質量較大。 [1](<https://doi.org/10.3847/1538-4357/ae28c5>) [3](<https://arxiv.org/html/2512.05099v1>)

成立條件：伴星振幅須回到質心。

### 3. 消去半長軸

```text
G(Mₙ+M꜀)=4π²a³/P²
```

代入前兩式，得到開頭的質量式。脈衝計時固定 Kₙ 後，光學量測主導剩餘不確定度。 [1](<https://doi.org/10.3847/1538-4357/ae28c5>) [3](<https://arxiv.org/html/2512.05099v1>)

成立條件：牛頓二體近似。

### 4. 對傾角與速度線性化

```text
δln Mₙ≈(1+2K꜀/(Kₙ+K꜀))δln K꜀−3 cot(i)δi
```

在 60.2°，一度的傾角誤差單獨就對應約 3% 質量差。最暗時露出的冷側面積對傾角敏感。 [3](<https://arxiv.org/html/2512.05099v1>)

成立條件：δi 換成弧度，估聯合誤差時還要加入共變異。

### 5. 以兩種樣本檢查穩健性

```text
2.549/2.347−1≈8.61%
```

表一保留全部譜點時的質量較高。比較其約化卡方及速度殘差，才能解讀剔除方式。 [3](<https://arxiv.org/html/2512.05099v1>) [4](<https://arxiv.org/abs/2207.05124>)

成立條件：兩次擬合共享資料，差值不可當成獨立檢定。

## 證據與結果

更新估計為 2.35±0.11 個太陽質量，早期為 2.35±0.17。 [1](<https://doi.org/10.3847/1538-4357/ae28c5>) [3](<https://arxiv.org/html/2512.05099v1>) [4](<https://arxiv.org/abs/2207.05124>)

證據閱讀範圍：full-text
限制：誤差縮小反映觀測及擬合更新，仍倚賴加熱分布。

表一精選樣本的質心半振幅為 377.6±3.8 km/s，全部樣本為 387.9±6.6 km/s。 [3](<https://arxiv.org/html/2512.05099v1>)

證據閱讀範圍：full-text
限制：兩欄的傾角接近，質量差多來自速度。低訊雜比譜線可能有系統偏差。

## 方法

- 用最暗相位雙色測光限制受熱面的可見比例。
- 跨觀測夜校正比較星的波長漂移，將光心速度換回質心速度。
- 對照表一的全樣本與精選樣本，把統計誤差和樣本選擇敏感度分開列出。

## 未解問題

- 以厚尾混合模型取代硬性剔除後，質量後驗的低端會移動多少？（編輯延伸提案）[3](<https://arxiv.org/html/2512.05099v1>)
- 若冷側有非對稱熱斑，哪些相位的多色光度能打破熱斑與傾角退化？（編輯延伸提案）[3](<https://arxiv.org/html/2512.05099v1>) [4](<https://arxiv.org/abs/2207.05124>)

## 重現研究設計：再估速度異常點的影響

輸入：表一、圖二、分相位光度與原始抽取光譜，後兩者需向團隊核實可得性。

1. 對齊計時相位
2. 以比較星移除波長漂移
3. 以表面亮度加權生成譜線速度
4. 對全樣本、剔除及厚尾模型聯合抽樣

基線：按表一兩欄分別擬合。

診斷：
- 檢查殘差對相位
- 逐夜留一驗證

交付：
- 質量後驗圖
- 異常點敏感度表

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。
範圍：已從表一算兩欄質量差及傾角導數。完整光度與光譜聯合擬合待做。
預期用途：應能區別誤差棒縮小與異常點處理造成的中心值移動。

## 已執行的數值核對

由作者稿表一重算兩種樣本的質量差 8.61%，並算出傾角在 60.2° 附近每度約影響質量 3.0%。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-001/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-001/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.3847/1538-4357/ae28c5>) 以期刊卷期辨認正式版，數值依作者稿表一。
- [2](<https://profiles.stanford.edu/roger-romani>) 核對 Romani 的研究領域，完整署名見作者稿首頁。
- [3](<https://arxiv.org/html/2512.05099v1>) 查讀第二節、圖一至二及表一的全樣本與剔除離群點兩欄。
- [4](<https://arxiv.org/abs/2207.05124>) 對照早期質量與誤差，辨識兩次分析沿用的光譜。

## 參考文獻

[1] Roger W. Romani, Maya Beleznay, Alexei V. Filippenko, Thomas G. Brink, WeiKang Zheng. PSR J0952-0607: Tightening a Record-high Neutron Star Mass. 2026. The Astrophysical Journal 996, 101（2025-12-31 線上，2026 年卷期）. https://doi.org/10.3847/1538-4357/ae28c5
DOI: 10.3847/1538-4357/ae28c5
查核範圍：以期刊卷期辨認正式版，數值依作者稿表一。

[2] Stanford University. Roger Romani’s Profile. 頁面未標年份. 校方研究者名錄. https://profiles.stanford.edu/roger-romani
DOI: 未提供
查核範圍：核對 Romani 的研究領域，完整署名見作者稿首頁。

[3] Roger W. Romani 等. PSR J0952-0607: Tightening a Record-High Neutron Star Mass. 2025. 作者稿 v1. https://arxiv.org/html/2512.05099v1
DOI: 未提供
查核範圍：查讀第二節、圖一至二及表一的全樣本與剔除離群點兩欄。

[4] Roger W. Romani 等. PSR J0952-0607: The Fastest and Heaviest Known Galactic Neutron Star. 2022. 前期觀測作者稿. https://arxiv.org/abs/2207.05124
DOI: 10.48550/arXiv.2207.05124
查核範圍：對照早期質量與誤差，辨識兩次分析沿用的光譜。


---

# 預測區間連續失準時，該調得多快？

Conformal Inference for Online Prediction with Arbitrary Distribution Shifts

學門：M06, X02, M01
機構：史丹佛大學統計研究團隊
關係：Isaac Gibbs 與 Emmanuel Candès 在 JMLR 作者頁均列 Stanford University。
機構 ni2026-021：Isaac Gibbs 與 Emmanuel Candès 在 JMLR 作者頁均列 Stanford University。 [1](<https://www.jmlr.org/papers/v25/22-1218.html>) [2](<https://profiles.stanford.edu/emmanuel-candes>)
狀態：教學算例執行兩種步長的單輪更新，核對錯失後的名目水準與分享機率。
查核：2026-12-05

## 研究問題

預測有九成長期覆蓋率，為何這一週仍可能天天失準？

固定步長可以控制長期錯失率，卻可能讓一整段轉折期承受大量失準。Gibbs 與 Candès 讓不同反應速度同時預測，根據近期分位損失重分配抽取機率。

## 前沿意義

時間序列無法任意交換順序。分辨整段平均、短窗誤差與給定此刻資訊的條件風險，才能讀懂分布改變時仍成立的保證。

## 先備理論

- 分位數迴歸
- 線上最佳化
- 序列預測

## 形式系統

```text
aₜ₊₁=aₜ+γ(α−eₜ)
```

- α 是目標錯失率，aₜ 是實際送進區間生成器的名目錯失率。
- γ>0 是步長，eₜ 為未覆蓋指標。

假設：
- 區間隨 a 增加而縮小，超界時依原規則延伸。

一次錯失使 a 降低，下一輪區間因此放寬。

## 核心理論推導

### 1. 整理成分位問題

```text
βₜ=sup{a : yₜ∈Cₜ(a)}
```

標籤揭曉後，可反推剛好還覆蓋它的界線，所有候選步長共用這筆資訊。 [1](<https://www.jmlr.org/papers/v25/22-1218.html>)

成立條件：區間巢狀且臨界點包含標籤。

### 2. 求次梯度

```text
ℓ=α(β−a)+max(a−β,0)，∂ₐℓ=e−α
```

對界線兩側分段微分，下降一步就得到 ACI。 [1](<https://www.jmlr.org/papers/v25/22-1218.html>) [5](<https://papers.neurips.cc/paper_files/paper/2021/file/0d441de75945e5acbc865406fc9a2559-Paper.pdf>)

成立條件：相等時選與覆蓋約定一致的次梯度。

### 3. 消去中間狀態

```text
Σ(eₜ−α)=(a₁−aₜ₊₁)/γ
```

對更新式求和。只要狀態有界，平均誤差就隨時間縮小，但短窗的分母很小。 [1](<https://www.jmlr.org/papers/v25/22-1218.html>) [5](<https://papers.neurips.cc/paper_files/paper/2021/file/0d441de75945e5acbc865406fc9a2559-Paper.pdf>)

成立條件：同一專家固定步長，更新未額外截斷。

### 4. 根據損失重新配重

```text
vᵢ=wᵢ exp(−ηℓᵢ)
```

每個專家都看到當輪結果，分位損失大的候選在下一輪較少被抽中。 [1](<https://www.jmlr.org/papers/v25/22-1218.html>) [4](<https://github.com/isgibbs/DtACI>)

成立條件：η>0，當輪預測先於觀察標籤。

### 5. 替慢專家保留機會

```text
pᵢ′=(1−σ)vᵢ/Σvⱼ+σ/K
```

K 個候選各有 σ/K 的機率下限。環境再變時，先前落後的速度仍可重新被採用。 [1](<https://www.jmlr.org/papers/v25/22-1218.html>)

成立條件：0≤σ≤1，依分布抽一個專家。

## 證據與結果

DtACI 動態選步長，論文分析局部時間區間的分位損失。 [1](<https://www.jmlr.org/papers/v25/22-1218.html>) [3](<https://arxiv.org/abs/2208.08401>)

證據閱讀範圍：full-text
限制：轉換成最佳名目水準的追蹤誤差時還須額外分布條件。

原文的平穩模擬中，MVP 與 AgACI 可略優於 DtACI。 [1](<https://www.jmlr.org/papers/v25/22-1218.html>)

證據閱讀範圍：full-text
限制：這一排序受生成過程與比較指標影響。

## 方法

- 以巢狀預測集合定義每一時點的臨界水準。
- 讓各候選固定步長獨立更新，依分位損失調整抽取機率。
- 分別記錄短窗失準和整段平均覆蓋，搭配區間寬度判斷代價。

## 未解問題

- 若標籤延遲且延遲取決於誤差大小，如何修正專家權重？（編輯延伸提案）[1](<https://www.jmlr.org/papers/v25/22-1218.html>)
- 能否在季節週期中保留專家記憶，同時縮短突變後恢復時間？（編輯延伸提案）[1](<https://www.jmlr.org/papers/v25/22-1218.html>) [5](<https://papers.neurips.cc/paper_files/paper/2021/file/0d441de75945e5acbc865406fc9a2559-Paper.pdf>)

## 重現研究設計：比較波動突增前後的覆蓋

輸入：作者程式、合成殘差及固定亂數種子。

1. 在序列中段提高變異
2. 逐時保存預測再揭曉標籤
3. 同步更新專家與機率
4. 按轉折對齊短窗覆蓋率和寬度

基線：固定 γ 的 ACI。

診斷：
- 查時間洩漏
- 報告不同種子的分位數

交付：
- 恢復曲線
- 寬度與覆蓋表

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。
範圍：只執行一次合成更新。作者實驗及其長序列保證另見原文。
預期用途：分別估計追蹤延遲與平穩期多付出的區間寬度。

## 已執行的數值核對

教學算例執行兩種步長的單輪更新，核對錯失後的名目水準與分享機率。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-002/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-002/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://www.jmlr.org/papers/v25/22-1218.html>) 核對出版紀錄，閱讀演算法一及模擬對照。
- [2](<https://profiles.stanford.edu/emmanuel-candes>) 對照作者與 JMLR 著作。
- [3](<https://arxiv.org/abs/2208.08401>) 辨認同一研究的作者稿。
- [4](<https://github.com/isgibbs/DtACI>) 查找重跑實驗的程式入口。
- [5](<https://papers.neurips.cc/paper_files/paper/2021/file/0d441de75945e5acbc865406fc9a2559-Paper.pdf>) 從原始 ACI 更新理解固定步長。

## 參考文獻

[1] Isaac Gibbs, Emmanuel Candès. Conformal Inference for Online Prediction with Arbitrary Distribution Shifts. 2024. JMLR 25. https://www.jmlr.org/papers/v25/22-1218.html
DOI: 未提供
查核範圍：核對出版紀錄，閱讀演算法一及模擬對照。

[2] Stanford University. Emmanuel Candes’ Profile. 頁面未標年份. 校方名錄. https://profiles.stanford.edu/emmanuel-candes
DOI: 未提供
查核範圍：對照作者與 JMLR 著作。

[3] Isaac Gibbs, Emmanuel Candès. Conformal Inference for Online Prediction with Arbitrary Distribution Shifts. 2022. 作者稿初次提交年份. https://arxiv.org/abs/2208.08401
DOI: 10.48550/arXiv.2208.08401
查核範圍：辨認同一研究的作者稿。

[4] Isaac Gibbs. DtACI. 頁面未標年份. 作者程式庫. https://github.com/isgibbs/DtACI
DOI: 未提供
查核範圍：查找重跑實驗的程式入口。

[5] Isaac Gibbs, Emmanuel Candès. Adaptive Conformal Inference Under Distribution Shift. 2021. NeurIPS. https://papers.neurips.cc/paper_files/paper/2021/file/0d441de75945e5acbc865406fc9a2559-Paper.pdf
DOI: 未提供
查核範圍：從原始 ACI 更新理解固定步長。


---

# 把氣溫地圖換成「距離升溫兩度還有幾年」

Combining climate models and observations to predict the time remaining until regional warming thresholds are reached

學門：E03, X04, X02
機構：史丹佛大學、科羅拉多州立大學與蘇黎世聯邦理工學院
關係：Barnes、Diffenbaugh、Seneviratne 合作研究，作者程式庫及校方訪談均列 Diffenbaugh 所屬的史丹佛團隊。
機構 ni2026-021：Barnes、Diffenbaugh、Seneviratne 合作研究，作者程式庫及校方訪談均列 Diffenbaugh 所屬的史丹佛團隊。 [1](<https://doi.org/10.1088/1748-9326/ad91ca>) [2](<https://news.stanford.edu/stories/2024/12/ai-predicts-earths-peak-warming>)
機構 ni2026-022：校方訪談列共同作者 Sonia Seneviratne 為 ETH Zürich 研究者，作者程式庫亦列 ETH。 [1](<https://doi.org/10.1088/1748-9326/ad91ca>) [3](<https://github.com/eabarnes1010/paper_regional_thresholds_erl2024>) [2](<https://news.stanford.edu/stories/2024/12/ai-predicts-earths-peak-warming>)
狀態：核對摘要的 31/34=91.18% 及 17 年跨度，另用合成序列示範時間平滑如何改變越界年。
查核：2026-12-05

## 研究問題

「31 個區域到 2040 年升溫兩度」等於有 91% 機率嗎？

同一張全球溫度圖對不同區域意味著不同的剩餘時間。研究先從多模式模擬學習，再用觀測調整模型。閱讀時要追蹤基準期、區域統計與時間平滑如何進入標籤。

## 前沿意義

只有一條地球觀測歷史，模型偏差與內部變率很難分開。區域閾值的估計需要跨模式留出，還得處理未在模擬期間達標的右設限樣本。

## 先備理論

- 氣候異常值
- 卷積網路
- 設限統計

## 形式系統

```text
Tᵣ(θ)=inf{t : Aᵣ(t)≥θ}，Y=Tᵣ−t₀
```

- Aᵣ 是按研究時間規則處理的區域溫度異常，θ 是暖化門檻。
- t₀ 是預測起年。

假設：
- 固定排放情境、基準期與區域遮罩。

先在每條模擬歷史定義越界年，再學習由空間場預測剩餘年數。下列是便於稽核的記號。

## 核心理論推導

### 1. 建立可比場

```text
xᵢ(t)=Tᵢ(t)−Bᵢ
```

各格扣除一致基準的參考溫度，否則基準差會被學成暖化訊號。 [1](<https://doi.org/10.1088/1748-9326/ad91ca>) [3](<https://github.com/eabarnes1010/paper_regional_thresholds_erl2024>)

成立條件：資料產品需先對齊基準期。

### 2. 分開輸入與目標

```text
Aᵣ=Smooth(Σᵢwᵣᵢxᵢ/Σᵢwᵣᵢ)
```

輸入可保留空間紋理，區域目標則先聚合。平滑窗的年份標記會移動首次越界年。 [1](<https://doi.org/10.1088/1748-9326/ad91ca>) [3](<https://github.com/eabarnes1010/paper_regional_thresholds_erl2024>)

成立條件：權重含面積與區域覆蓋，復算須沿用作者平滑規則。

### 3. 建立剩餘時間標籤

```text
Yₘᵣ(t)=Tₘᵣ(θ)−t
```

對每一模擬歷史 m 分別找門檻年。同一路徑相鄰標籤高度相依。 [1](<https://doi.org/10.1088/1748-9326/ad91ca>) [3](<https://github.com/eabarnes1010/paper_regional_thresholds_erl2024>)

成立條件：未越界者須註記設限，勿任意填入 2100。

### 4. 用觀測調整映射

```text
ŷᵣ=fᵣ(x(t₀)；w預訓練+Δw觀測)
```

每區有各自的映射。應比較更新前後在留出模式的誤差，檢查調整是否過度配合特定歷史。 [1](<https://doi.org/10.1088/1748-9326/ad91ca>) [3](<https://github.com/eabarnes1010/paper_regional_thresholds_erl2024>) [4](<https://doi.org/10.5281/zenodo.14045995>)

成立條件：此式表達參數變化，訓練細節見作者程式。

### 5. 統計區域數

```text
31/34=91.18%，2040−2023=17 年
```

計數事件為區域中央估計的年份不晚於 2040。這個比例的分母是區域數。 [1](<https://doi.org/10.1088/1748-9326/ad91ca>)

成立條件：只涵蓋可作該比較的區域，沒有面積或人口加權。

## 證據與結果

以 2023 觀測異常為輸入，可做遷移學習的區域之 1.5 °C 中央估計都在 2040 年或以前。 [1](<https://doi.org/10.1088/1748-9326/ad91ca>) [2](<https://news.stanford.edu/stories/2024/12/ai-predicts-earths-peak-warming>)

證據閱讀範圍：abstract
限制：這是條件預測，區域門檻與全球平均門檻定義不同。

同一研究報告 34 區中有 31 區的 2 °C 中央估計落在上述時段。 [1](<https://doi.org/10.1088/1748-9326/ad91ca>)

證據閱讀範圍：abstract
限制：單一中央年份無法給出跨區聯合越界機率。

## 方法

- 從 CMIP6 SSP3-7.0 多成員模擬建立各區越界時間標籤。
- 按區域訓練卷積網路，再用可取得的觀測進行遷移學習。
- 輸入 2023 年溫度異常場，依各區中央年份計數。

## 未解問題

- 若以整個模式家族為留出單位，觀測微調能否繼續改善尾端年份偏差？（編輯延伸提案）[1](<https://doi.org/10.1088/1748-9326/ad91ca>) [3](<https://github.com/eabarnes1010/paper_regional_thresholds_erl2024>)
- 將未達標軌跡明列為右設限後，高門檻的區域排序會如何改變？（編輯延伸提案）[1](<https://doi.org/10.1088/1748-9326/ad91ca>)

## 重現研究設計：留出氣候模式檢查越界年

輸入：固定作者典藏、CMIP6 SSP3-7.0 多成員場、觀測異常與區域遮罩。

1. 記錄基準期與平滑窗對齊規則
2. 整個留出一個模式家族
3. 以留出成員模擬觀測並微調
4. 逐區評估越界年誤差與缺值

基線：同一網路微調前的預測。

診斷：
- 查同家族洩漏
- 比較不同設限處理

交付：
- 區域年份圖
- 誤差分位表

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。
範圍：已算摘要的區域比例與年份差，模型再訓練待做。
預期用途：可判斷微調改善是否集中在少數區域。

## 已執行的數值核對

核對摘要的 31/34=91.18% 及 17 年跨度，另用合成序列示範時間平滑如何改變越界年。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-003/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-003/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1088/1748-9326/ad91ca>) 核對摘要中 2023 起點、31/34 與方法中的 CMIP6 情境。
- [2](<https://news.stanford.edu/stories/2024/12/ai-predicts-earths-peak-warming>) 讀文中第二篇區域研究，與全球單年峰值研究分開。
- [3](<https://github.com/eabarnes1010/paper_regional_thresholds_erl2024>) 查讀研究團隊、資料處理、訓練入口及環境說明。
- [4](<https://doi.org/10.5281/zenodo.14045995>) 依論文資料可得性段落定位固定典藏版本。

## 參考文獻

[1] Elizabeth A Barnes, Noah S Diffenbaugh, Sonia I Seneviratne. Combining climate models and observations to predict the time remaining until regional warming thresholds are reached. 2025. Environmental Research Letters（2024-12-10 線上，2025 年卷期）. https://doi.org/10.1088/1748-9326/ad91ca
DOI: 10.1088/1748-9326/ad91ca
查核範圍：核對摘要中 2023 起點、31/34 與方法中的 CMIP6 情境。

[2] Stanford Report. AI predicts Earth’s peak warming. 2024. 校方訪談. https://news.stanford.edu/stories/2024/12/ai-predicts-earths-peak-warming
DOI: 未提供
查核範圍：讀文中第二篇區域研究，與全球單年峰值研究分開。

[3] Elizabeth A. Barnes. paper_regional_thresholds_erl2024. 2024. 作者程式庫，年份依下列固定典藏. https://github.com/eabarnes1010/paper_regional_thresholds_erl2024
DOI: 未提供
查核範圍：查讀研究團隊、資料處理、訓練入口及環境說明。

[4] Elizabeth Barnes. eabarnes1010/paper_regional_thresholds_erl2024: Publication. 2024. 作者程式典藏. https://doi.org/10.5281/zenodo.14045995
DOI: 10.5281/zenodo.14045995
查核範圍：依論文資料可得性段落定位固定典藏版本。


---

# 朝夜空散熱，怎樣同時保住溫差和電流？

Nighttime electric power generation at a density of 350 mW/m² via radiative cooling

學門：P04, P02, X06
機構：史丹佛大學電機研究團隊
關係：Shanhui Fan 的史丹佛研究室將此文列為 2025 年第 752 號成果。前期熱電研究亦列 Ginzton Laboratory。
機構 ni2026-021：Shanhui Fan 的史丹佛研究室將此文列為 2025 年第 752 號成果。前期熱電研究亦列 Ginzton Laboratory。 [1](<https://doi.org/10.1016/j.xcrp.2024.102362>) [2](<https://shanhui.people.stanford.edu/publications-1/2025>)
狀態：用無因次負載掃描核對匹配點。若維持 350 mW/m² 十小時，條件能量為 3.50 Wh/m²。
查核：2026-12-05

## 研究問題

夜裡朝天散熱也能發電，為何把熱電元件做得更導熱未必有利？

天空在部分紅外波段相當透明，朝天的放射面可以比周圍空氣冷。熱電元件跨接環境與冷面，電壓隨兩端溫差上升。元件導熱過強也會把冷面重新加熱。

## 前沿意義

輻射光譜、漏熱、元件尺寸與電負載互相牽制。比較功率密度時必須寫清楚面積分母和熱源溫度，才能辨別改良來自哪個環節。

## 先備理論

- 黑體輻射
- 熱阻網路
- 戴維寧等效

## 形式系統

```text
Pₘₐₓ=S²ΔT²/(4R)
```

- S 是元件等效 Seebeck 係數，R 為內阻。
- ΔT=T熱−T冷，P 為送往外部負載的功率。

假設：
- 先將 ΔT 視為已知，接著檢查熱回饋。

負載匹配後，保持其他量固定，溫差減半會讓電功率僅餘四分之一。

## 核心理論推導

### 1. 定義天空淨冷卻

```text
q₀=∫ε(λ,Ω)[Bλ(Tₐ)−L天空]cosθ dΩ dλ
```

在環境溫度 Tₐ 評估可用的向外淨通量。天空回輻射強的方向貢獻較小。 [3](<https://doi.org/10.1016/j.isci.2022.104858>) [4](<https://doi.org/10.1364/OE.397714>)

成立條件：依基爾霍夫定律用同一方向放射率計吸收。

### 2. 平衡漏熱

```text
Aq₀≈(A h輻+A h漏+K)ΔT
```

冷面降溫後外放變小，環境補熱變大。K 是元件熱導，A 是放射面積。 [3](<https://doi.org/10.1016/j.isci.2022.104858>) [4](<https://doi.org/10.1364/OE.397714>)

成立條件：暖端貼近環境，穩態小溫差，簡化模型略去負載依賴的熱流。

### 3. 把溫差接上負載

```text
I=SΔT/(R+Rᴸ)，P=I²Rᴸ
```

開路電壓最高時電流為零，短路則外部端電壓為零。 [3](<https://doi.org/10.1016/j.isci.2022.104858>)

成立條件：電阻為正，S 近似常數。

### 4. 求電匹配

```text
dP/dRᴸ=(SΔT)²(R−Rᴸ)/(R+Rᴸ)³
```

導數在 Rᴸ=R 改號。若實際負載會改變溫差，還要重解熱平衡。 [3](<https://doi.org/10.1016/j.isci.2022.104858>) [4](<https://doi.org/10.1364/OE.397714>)

成立條件：此偏導固定 ΔT。

### 5. 換算部署尺度

```text
E/A=0.350×10=3.50 Wh/m²
```

假設整晚十小時都維持摘要所報功率密度，才得到這個條件能量。 [1](<https://doi.org/10.1016/j.xcrp.2024.102362>)

成立條件：沿用論文面積定義，忽略轉換損失；十小時是教學假設。

## 證據與結果

研究報告夜間持續功率密度達 350 mW/m²。 [1](<https://doi.org/10.1016/j.xcrp.2024.102362>) [2](<https://shanhui.people.stanford.edu/publications-1/2025>)

證據閱讀範圍：abstract
限制：雲量、濕度、風與覆蓋面積會改變每夜積分。

暖端另有高於環境的熱源時達約 1000 mW/m²。 [1](<https://doi.org/10.1016/j.xcrp.2024.102362>)

證據閱讀範圍：abstract
限制：提高暖端改變熱力邊界，兩數之比無法單獨識別元件效率提升。

## 方法

- 以波長及方向積分估算夜空淨冷卻通量。
- 用熱阻平衡檢查元件尺寸與漏熱如何改變冷端溫度。
- 用功率密度比較原型，額外暖源條件獨立列出。

## 未解問題

- 若逐分鐘套用實測下行紅外光譜，寬頻與選頻表面在哪些濕度下互換優勢？（編輯延伸提案）[1](<https://doi.org/10.1016/j.xcrp.2024.102362>) [4](<https://doi.org/10.1364/OE.397714>)
- 負載改變 Peltier 熱流後，最佳電阻會偏離內阻多少？（編輯延伸提案）[3](<https://doi.org/10.1016/j.isci.2022.104858>) [4](<https://doi.org/10.1364/OE.397714>)

## 重現研究設計：分開檢查電匹配與每夜能量

輸入：需逐時兩端溫度、放射面積、天候與負載曲線。

1. 統一面積分母
2. 依暖端條件分組
3. 從電壓電流估內阻與功率
4. 逐時積分並比較不同濕度

基線：固定溫差的匹配預測。

診斷：
- 核對開路電壓
- 標記結露及缺測

交付：
- 功率對負載曲線
- 每夜能量表

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。
範圍：已算固定溫差的負載最適值與條件能量。未重建戶外時序。
預期用途：可辨識電匹配模型失準時是否伴隨溫差變化。

## 已執行的數值核對

用無因次負載掃描核對匹配點。若維持 350 mW/m² 十小時，條件能量為 3.50 Wh/m²。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-004/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-004/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1016/j.xcrp.2024.102362>) 讀出版摘要的兩種熱源與實測功率。
- [2](<https://shanhui.people.stanford.edu/publications-1/2025>) 核對卷號、作者與年度。
- [3](<https://doi.org/10.1016/j.isci.2022.104858>) 查讀早期熱電實驗、熱流與面積設計。
- [4](<https://doi.org/10.1364/OE.397714>) 對照光譜與熱電耦合的理論最適化。

## 參考文獻

[1] Sid Assawaworrarit, Ming Zhou, Lingling Fan, Shanhui Fan. Nighttime electric power generation at a density of 350 mW/m² via radiative cooling. 2025. Cell Reports Physical Science 6, 102362. https://doi.org/10.1016/j.xcrp.2024.102362
DOI: 10.1016/j.xcrp.2024.102362
查核範圍：讀出版摘要的兩種熱源與實測功率。

[2] Shanhui Fan. 2025 publications, item 752. 2025. 史丹佛研究室論文目錄. https://shanhui.people.stanford.edu/publications-1/2025
DOI: 未提供
查核範圍：核對卷號、作者與年度。

[3] Zunaid Omair 等. Radiative-cooling-based nighttime electricity generation with power density exceeding 100 mW/m². 2022. iScience. https://doi.org/10.1016/j.isci.2022.104858
DOI: 10.1016/j.isci.2022.104858
查核範圍：查讀早期熱電實驗、熱流與面積設計。

[4] Lingling Fan, Wei Li, Weiliang Jin, Meir Orenstein, Shanhui Fan. Maximal nighttime electrical power generation via optimal radiative cooling. 2020. Optics Express. https://doi.org/10.1364/OE.397714
DOI: 10.1364/OE.397714
查核範圍：對照光譜與熱電耦合的理論最適化。


---

# 圓偏振度 0.5，能從中讀出多少能谷動力學？

Room-temperature valley-selective emission in Si-MoSe₂ heterostructures enabled by high-quality-factor chiroptical cavities

學門：P03, P07, C04
機構：史丹佛大學與合作團隊
關係：原文列 Feng Pan、Jennifer Dionne 等的史丹佛隸屬。校方訪談說明材料、光譜與設計團隊的合作。
機構 ni2026-021：原文列 Feng Pan、Jennifer Dionne 等的史丹佛隸屬。校方訪談說明材料、光譜與設計團隊的合作。 [1](<https://doi.org/10.1038/s41467-025-66502-4>) [2](<https://news.stanford.edu/stories/2025/12/quantum-communication-room-temperature-breakthrough-research>)
狀態：由 0.5 換得 3 比 1，並驗算人口或輻射速率不同可產生相同偏振。
查核：2026-12-05

## 研究問題

室溫 MoSe₂ 發光的圓偏振度達 0.5，兩個能谷的人口比就是三比一嗎？

單層 MoSe₂ 的兩個能谷偏好發出相反旋向的光。手性矽光腔改變可供發光的局域光學態，讓室溫下收集的兩個旋向強度拉開。要推回能谷人口，還須分辨輻射速率與收光效率。

## 前沿意義

光譜、時間解析衰減及反向手性對照對應不同未知量。一個穩態偏振數字可由多組速率產生，適合用來研究逆問題的可識別性。

## 先備理論

- 偏振光學
- 速率方程
- 局域光學態密度

## 形式系統

```text
D=(I₊−I₋)/(I₊+I₋)
```

- I± 是經背景扣除的兩旋向發光強度。
- N±、Γ±、η± 分別代表能谷人口、輻射率、收光效率。

假設：
- 採用指定手性正號，旋向通道可分離。

以下以簡化雙能谷速率模型說明為何單一偏振量測不足以反算人口。

## 核心理論推導

### 1. 把偏振換成比例

```text
I₊/I₋=(1+D)/(1−D)
```

將定義交叉相乘。D=0.5 對應 3 比 1，強通道佔總光的四分之三。 [1](<https://doi.org/10.1038/s41467-025-66502-4>) [3](<https://escholarship.org/uc/item/2ts2g2gw>)

成立條件：弱通道強度大於零。

### 2. 拆開強度的來源

```text
I±=η±Γ±N±
```

每秒偵測到的光子數同時依賴人口、每粒子的輻射率與光路。 [3](<https://escholarship.org/uc/item/2ts2g2gw>)

成立條件：線性偵測，略去串擾。

### 3. 寫出交換與耗散

```text
dN±/dt=G±−(Γ±+γ±+k)N±+kN∓
```

生成率 G 補入人口，γ 描述非輻射損失，對稱散射 k 轉移兩谷人口。 [3](<https://escholarship.org/uc/item/2ts2g2gw>)

成立條件：弱激發，忽略多粒子湮滅。

### 4. 取快速交換極限

```text
k≫Γ±+γ± ⇒ N₊≈N₋
```

穩態的大交換項迫使兩人口接近。光學環境若偏好一個旋向，發光仍能不對稱。 [1](<https://doi.org/10.1038/s41467-025-66502-4>) [3](<https://escholarship.org/uc/item/2ts2g2gw>)

成立條件：生成有限，觀測長於交換時間。

### 5. 設計可識別的比較

```text
τ⁻¹≈Γ+γ
```

在獨立單通道極限，壽命提供總損失率。再以量子產率或參考樣品拆分，交換顯著時則須擬合兩個衰減模態。 [3](<https://escholarship.org/uc/item/2ts2g2gw>) [4](<https://zenodo.org/records/17196344>)

成立條件：跨樣品比較需校正激發、收光與背景。

## 證據與結果

作者報告可見光共振 Q 最高約 450，室溫圓偏振度可達 0.5。 [1](<https://doi.org/10.1038/s41467-025-66502-4>) [3](<https://escholarship.org/uc/item/2ts2g2gw>)

證據閱讀範圍：full-text
限制：兩個最大值描述不同物理量，套用到個別樣品前須核對同一模態。

作者結合光譜與時間解析結果，估計特定能谷輻射躍遷率增強約 13 倍。 [1](<https://doi.org/10.1038/s41467-025-66502-4>) [3](<https://escholarship.org/uc/item/2ts2g2gw>)

證據閱讀範圍：full-text
限制：增強倍數需指定參考速率。單憑 3 比 1 的強度比也無法認定量子糾纏。

## 方法

- 比較兩個圓偏振通道的發光強度。
- 對照共振及激發偏振條件，檢查選擇性來自哪一階段。
- 以時間解析衰減補充穩態光譜，限制速率模型。

## 未解問題

- 若互換腔的手性並固定激發，偏振反號的程度能否限制儀器偏差？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-025-66502-4>) [3](<https://escholarship.org/uc/item/2ts2g2gw>)
- 跨溫度同時擬合兩個衰減模態時，交換與非輻射速率的後驗還有多強相關？（編輯延伸提案）[3](<https://escholarship.org/uc/item/2ts2g2gw>) [4](<https://zenodo.org/records/17196344>)

## 重現研究設計：聯合檢查偏振比與壽命

輸入：作者繪圖資料、手性標記、光路校正與儀器響應。

1. 對齊旋向正號
2. 扣背景並傳播計數誤差
3. 重算各波段 D
4. 比較單指數與雙模態衰減

基線：等人口且兩通道效率相同。

診斷：
- 檢查通道交換
- 比較離共振背景

交付：
- 旋向光譜比表
- 壽命擬合殘差

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。
範圍：只驗算偏振定義和兩組同解，尚未擬合作者衰減曲線。
預期用途：可列出哪些額外觀測有助於拆分人口與速率。

## 已執行的數值核對

由 0.5 換得 3 比 1，並驗算人口或輻射速率不同可產生相同偏振。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-005/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-005/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-025-66502-4>) 核對共振品質因子、圓偏振度與躍遷速率的不同定義。
- [2](<https://news.stanford.edu/stories/2025/12/quantum-communication-room-temperature-breakthrough-research>) 核對研究人員分工。
- [3](<https://escholarship.org/uc/item/2ts2g2gw>) 讀光致發光與時間解析量測、署名及資料聲明。
- [4](<https://zenodo.org/records/17196344>) 連結取自原文 Data availability 與 Code availability，範圍為繪圖材料。

## 參考文獻

[1] Feng Pan, Xin Li, Amalya C. Johnson, Scott Dhuey, Ashley Saunders, Meng-Xia Hu, Jefferson P. Dixon, Sahil Dagli, Sze-Cheung Lau, Tingting Weng, Chih-Yi Chen, Jun-Hao Zeng, Rajas Apte, Tony F. Heinz, Fang Liu, Zi-Lan Deng, Jennifer A. Dionne. Room-temperature valley-selective emission in Si-MoSe₂ heterostructures enabled by high-quality-factor chiroptical cavities. 2025. Nature Communications. https://doi.org/10.1038/s41467-025-66502-4
DOI: 10.1038/s41467-025-66502-4
查核範圍：核對共振品質因子、圓偏振度與躍遷速率的不同定義。

[2] Stanford Report. Scientists achieve breakthrough on quantum signaling. 2025. 校方訪談. https://news.stanford.edu/stories/2025/12/quantum-communication-room-temperature-breakthrough-research
DOI: 未提供
查核範圍：核對研究人員分工。

[3] Feng Pan, Xin Li, Amalya C. Johnson, Scott Dhuey, Ashley Saunders, Meng-Xia Hu, Jefferson P. Dixon, Sahil Dagli, Sze-Cheung Lau, Tingting Weng, Chih-Yi Chen, Jun-Hao Zeng, Rajas Apte, Tony F. Heinz, Fang Liu, Zi-Lan Deng, Jennifer A. Dionne. Room-temperature valley-selective emission in Si-MoSe₂ heterostructures enabled by high-quality-factor chiroptical cavities. 2025. 加州大學典藏全文. https://escholarship.org/uc/item/2ts2g2gw
DOI: 10.1038/s41467-025-66502-4
查核範圍：讀光致發光與時間解析量測、署名及資料聲明。

[4] Pan, Feng. "Room-temperature valley-selective emission in Si-MoSe2 heterostructures enabled by high-quality-factor chiroptical cavities"--Dataset and code. 2025. 作者指定資料與程式. https://zenodo.org/records/17196344
DOI: 10.5281/zenodo.17196344
查核範圍：連結取自原文 Data availability 與 Code availability，範圍為繪圖材料。


---

# 光能在兩面鏡間往返幾百萬次，怎樣從衰減曲線讀出來？

Optically accessible high-finesse millimeter-wave resonator for cavity quantum electrodynamics with atom arrays

學門：P03, X05, X06
機構：史丹佛大學、SLAC 與 Jefferson Lab
關係：期刊列 Tony Zhang、Monika Schleier-Smith 等的史丹佛物理系及 SLAC 隸屬，亦列應用物理系與 Jefferson Lab 合作者。
機構 ni2026-021：期刊列 Tony Zhang、Monika Schleier-Smith 等的史丹佛物理系及 SLAC 隸屬，亦列應用物理系與 Jefferson Lab 合作者。 [1](<https://doi.org/10.1103/4b8v-qdcj>) [2](<https://qfarm.stanford.edu/news/optically-accessible-high-finesse-millimeter-wave-resonator-cavity-quantum-electrodynamics>)
狀態：核算作者稿圖四的能量壽命 2.89 ms、品質因子約 1.71×10⁹ 與約 953 萬次往返。
查核：2026-12-05

## 研究問題

精細度接近六千萬的毫米波腔，能量衰減到 1/e 之前往返幾次？

毫米波腔既要把能量留住，又要讓外部光束抵達腔內的原子陣列。團隊微調近共焦幾何，避開不同橫模混合帶來的額外損失。從一條衰減曲線可以分別讀出線寬、品質因子與單圈損失。

## 前沿意義

有限孔徑、鏡面粗糙和超導損耗都會拓寬譜線。掃描幾何與溫度可分辨模態混合造成的窄谷和跨模態共享的損失上限。

## 先備理論

- 傅立葉轉換
- 共振腔模態
- 指數衰減

## 形式系統

```text
ℱ=FSR/Δν，Q=ν₀/Δν
```

- FSR 是相鄰縱模的頻率間距，Δν 為功率半高全寬。
- ν₀ 是共振頻率，κ 是能量衰減率。

假設：
- 以單一孤立洛侖茲共振近似，損失每圈相同。

兩個無因次數共享線寬，分子分別對應往返時間與載波週期。

## 核心理論推導

### 1. 先分辨振幅與能量

```text
U(t)=U₀exp(−κt)，振幅∝exp(−κt/2)
```

平方之後才得到能量。若直接對振幅套能量公式，衰減率會少一半。 [3](<https://arxiv.org/html/2506.05804v1>)

成立條件：關閉驅動後自由衰減。

### 2. 轉換成頻域線寬

```text
功率∝1/[(κ/2)²+(2πδν)²]，Δν=κ/(2π)
```

對單邊指數振幅作傅立葉轉換並取絕對值平方，兩個半高點之間即全寬。 [3](<https://arxiv.org/html/2506.05804v1>)

成立條件：背景已扣除，無拍頻。

### 3. 核對圖四單模

```text
τ=1/(2π×55.1 Hz)≈2.89 ms
```

作者稿圖四在 0.4 K 的一條曲線給出 κ/(2π)=55.1 Hz。代入 94.073 GHz 得 Q 約 1.71×10⁹。 [3](<https://arxiv.org/html/2506.05804v1>)

成立條件：僅使用該曲線的數字。

### 4. 改以往返為時間單位

```text
Nₑ=τ FSR=ℱ/(2π)
```

時間常數乘每秒往返次數，得到能量降到 1/e 的圈數。圖四 ℱ=5.99×10⁷，約為 953 萬圈。 [3](<https://arxiv.org/html/2506.05804v1>)

成立條件：FSR 對應同一模態族。

### 5. 求單圈總損失

```text
L=1−exp(−1/Nₑ)≈1.05×10⁻⁷
```

這個數包括輸出耦合與內損。要拆解機制，需再比較幾何、溫度與不同橫模。 [1](<https://doi.org/10.1103/4b8v-qdcj>) [3](<https://arxiv.org/html/2506.05804v1>)

成立條件：弱損時才可用 1/Nₑ 近似。

## 證據與結果

期刊摘要報告 1 K 時精細度 5.8(1)×10⁷，橫向光學數值孔徑 0.56。 [1](<https://doi.org/10.1103/4b8v-qdcj>) [3](<https://arxiv.org/html/2506.05804v1>)

證據閱讀範圍：full-text
限制：摘要條件與作者稿圖四單次衰減的 0.4 K 應分列。

圖四顯示高頻區的兩種幾何趨近共同精細度平台，低頻仍受混模影響。 [3](<https://arxiv.org/html/2506.05804v1>)

證據閱讀範圍：full-text
限制：腔體表徵可供估算原子耦合，量子閘保真度還需獨立實驗。

## 方法

- 比較偏離共焦條件時的橫向模態分布。
- 從驅動關閉後的場或能量衰減求線寬。
- 對照不同幾何與溫度下的精細度平台，檢查損失機制。

## 未解問題

- 掃過近簡併點時，雙模拍頻能否解釋單指數擬合的殘差？（編輯延伸提案）[3](<https://arxiv.org/html/2506.05804v1>)
- 固定模態幾何後，重複熱循環所引入的損失散布是否超過鏡面粗糙預測？（編輯延伸提案）[1](<https://doi.org/10.1103/4b8v-qdcj>) [3](<https://arxiv.org/html/2506.05804v1>)

## 重現研究設計：比較衰盪與掃頻的半高全寬

輸入：圖四、作者典藏、對應溫度與探針耦合設定。

1. 辨認振幅或功率讀出
2. 改變擬合起始時間
3. 用同一模態 FSR 換算精細度
4. 與頻域掃描和雙模殘差對讀

基線：單模指數加背景。

診斷：
- 檢查拍頻
- 區分外部與內部損失

交付：
- 逐模態線寬表
- 殘差頻譜

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。
範圍：已核算圖四標示量的物理換算，衰減時序重擬合待做。
預期用途：若單模假設合理，兩種線寬在量測誤差內應一致。

## 已執行的數值核對

核算作者稿圖四的能量壽命 2.89 ms、品質因子約 1.71×10⁹ 與約 953 萬次往返。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-006/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-006/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1103/4b8v-qdcj>) 核對作者隸屬、1 K 精細度與數值孔徑。
- [2](<https://qfarm.stanford.edu/news/optically-accessible-high-finesse-millimeter-wave-resonator-cavity-quantum-electrodynamics>) 對照腔體照片及光學通道。
- [3](<https://arxiv.org/html/2506.05804v1>) 核對圖四的指定模態、溫度、線寬及精細度。
- [4](<https://doi.org/10.5281/zenodo.16922976>) 依期刊參考文獻第 63 筆定位典藏。

## 參考文獻

[1] Tony Zhang, Michelle Wu, Sam R. Cohen, Lin Xin, Debadri Das, Kevin K.S. Multani, Nolan Peard, Anne-Marie Valente-Feliciano, Paul B. Welander, Amir H. Safavi-Naeini, Emilio A. Nanni, Monika Schleier-Smith. Optically accessible high-finesse millimeter-wave resonator for cavity quantum electrodynamics with atom arrays. 2025. Physical Review Applied 24, L041001. https://doi.org/10.1103/4b8v-qdcj
DOI: 10.1103/4b8v-qdcj
查核範圍：核對作者隸屬、1 K 精細度與數值孔徑。

[2] Stanford Q-FARM. Optically accessible high-finesse millimeter-wave resonator for cavity quantum electrodynamics with atom arrays. 2025. 研究中心介紹. https://qfarm.stanford.edu/news/optically-accessible-high-finesse-millimeter-wave-resonator-cavity-quantum-electrodynamics
DOI: 未提供
查核範圍：對照腔體照片及光學通道。

[3] Tony Zhang 等. Optically accessible high-finesse millimeter-wave resonator for cavity quantum electrodynamics with atom arrays. 2025. 作者稿 v1. https://arxiv.org/html/2506.05804v1
DOI: 未提供
查核範圍：核對圖四的指定模態、溫度、線寬及精細度。

[4] Zhang, Tony, Wu, Michelle, Cohen, Sam R., Xin, Lin, Das, Debadri, Multani, Kevin, Peard, Nolan, Valente-Feliciano, Anne-Marie, Welander, Paul, Safavi-Naeini, Amir H., Nanni, Emilio Alessandro, Schleier-Smith, Monika. Optically accessible high-finesse millimeter-wave resonator for cavity quantum electrodynamics with atom arrays. 2025. Zenodo. https://doi.org/10.5281/zenodo.16922976
DOI: 10.5281/zenodo.16922976
查核範圍：依期刊參考文獻第 63 筆定位典藏。


---

# 一種螢幕畫不出的顏色，怎樣用配色實驗檢驗？

Novel color via stimulation of individual photoreceptors at population scale

學門：L06, P03, M04
機構：加州大學柏克萊分校與華盛頓大學
關係：柏克萊新聞與論文列 James Fong、Ren Ng 等的研究團隊，並記錄華盛頓大學參與的視覺量測。
機構 ni2026-025：柏克萊新聞與論文列 James Fong、Ren Ng 等的研究團隊，並記錄華盛頓大學參與的視覺量測。 [1](<https://doi.org/10.1126/sciadv.adu1052>) [2](<https://news.berkeley.edu/2025/04/22/scientists-trick-the-eye-into-seeing-new-color-olo/>)
狀態：以合成三刺激座標核對加白反解，白光份額 0.75 時匹配誤差放大四倍。
查核：2026-12-05

## 研究問題

無法直接顯示 olo，如何檢驗它超出一般混光能配出的色域？

一般光譜同時推動多類視錐，限制人能用均勻光場配出的顏色。Oz 研究用受試者配色判斷色域是否向中波視錐方向擴張。最有辨識力的證據是達成匹配時必須把白光加在哪一側。

## 前沿意義

把主觀色名轉成可檢驗的幾何命題，還要處理配色誤差在外推時放大、個體差異與同一人重複試次的相依性。

## 先備理論

- 色度座標
- 凸組合
- 重複量測

## 形式系統

```text
c=(L,M,S)/(L+M+S)
```

- L、M、S 分別為長、中、短波視錐的有效反應。
- c 為三角形中的重心座標。

假設：
- 採固定適應狀態與線性三刺激表示，總反應正。

色度把亮度尺度消去，同一位置可能對應不同光譜。

## 核心理論推導

### 1. 由光譜取得反應

```text
v=∫E(λ)s(λ)dλ
```

將非負光譜 E 依三類靈敏度 s 加權。三種靈敏度重疊使單一波長也同時激發多類。 [1](<https://doi.org/10.1126/sciadv.adu1052>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12007580/>)

成立條件：各類視錐接收同一光譜。

### 2. 求自然色域

```text
c=∫w(λ)cλ dλ，w≥0，∫w=1
```

權重正比 E 乘該波長的總反應。因此所有一般混光色度都落在單色軌跡的凸包。 [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12007580/>)

成立條件：忽略總反應為零的波長。

### 3. 觀察純中波極限

```text
c理想=(0,1,0)
```

若反應只在 M，座標落在頂點。實際漏光會把量到的位置拉回三角形內部。 [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12007580/>)

成立條件：頂點用作理論參考。

### 4. 反推加白前的色度

```text
c測=(c配−f c白)/(1−f)
```

若測試色加白後才匹配，以三刺激總和定義白光份額 f，移項可求原色位置。 [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12007580/>) [4](<https://zenodo.org/records/14015371>)

成立條件：0≤f<1，白點和匹配點在相同座標。

### 5. 傳播外推誤差

```text
∂c測/∂c配=I/(1−f)
```

加白占一半時，配色座標誤差加倍。若白點與份額也不確定，還需傳播它們的誤差。 [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12007580/>)

成立條件：固定 f 及白點的局部導數。

## 證據與結果

五名受試者完成 222 次配色。研究以加白才能匹配及色度位置支持色域擴張。 [1](<https://doi.org/10.1126/sciadv.adu1052>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12007580/>)

證據閱讀範圍：full-text
限制：同一人的多次作答具有相依性，母體推論受人數限制。

抖動對照使色度向刺激波長收縮。受試者稱 olo 類似高飽和藍綠色。 [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12007580/>) [2](<https://news.berkeley.edu/2025/04/22/scientists-trick-the-eye-into-seeing-new-color-olo/>)

證據閱讀範圍：full-text
限制：文字與螢幕近似色只傳達色相線索，理想純 M 頂點仍是參考。

## 方法

- 將三類視錐反應轉到同一重心座標。
- 由配色時加入的白光份額反解測試色位置。
- 逐人對照目標與抖動條件，檢查色度是否朝一般色域收縮。

## 未解問題

- 以受試者為重抽樣單位，越過個人色域邊界的距離有多穩健？（編輯延伸提案）[3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12007580/>) [4](<https://zenodo.org/records/14015371>)
- 把白點與加白份額的共變異一起傳播後，哪一種匹配系統提供較窄區間？（編輯延伸提案）[3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12007580/>)

## 重現研究設計：以公開配色結果估邊界距離

輸入：作者配色紀錄、白點、份額與對應色域曲線。

1. 按受試者及波長分層
2. 統一三刺激歸一化
3. 反解加白前位置
4. 比較有號邊界距離並逐人留一

基線：同一人抖動對照。

診斷：
- 檢查座標和
- 比較份額誤差傳播

交付：
- 個別色度圖
- 逐人敏感度表

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。
範圍：只用合成座標檢查反解。延伸限公開配色資料的數學分析。
預期用途：可顯示每個人的越界估計是否對白點敏感。

## 已執行的數值核對

以合成三刺激座標核對加白反解，白光份額 0.75 時匹配誤差放大四倍。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-007/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-007/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1126/sciadv.adu1052>) 核對圖二至三的理論色域、配色與抖動對照。
- [2](<https://news.berkeley.edu/2025/04/22/scientists-trick-the-eye-into-seeing-new-color-olo/>) 對照團隊分工與受試者描述。
- [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12007580/>) 讀取配色樣本數、座標、白光修正及限制。
- [4](<https://zenodo.org/records/14015371>) 核對作者與資料典藏紀錄，供配色再分析。

## 參考文獻

[1] James Fong, Hannah K. Doyle, Congli Wang, Alexandra E. Boehm, Sofie R. Herbeck, Vimal Prabhu Pandiyan, Brian P. Schmidt, Pavan Tiruveedhula, John E. Vanston, William S. Tuten, Ramkumar Sabesan, Austin Roorda, Ren Ng. Novel color via stimulation of individual photoreceptors at population scale. 2025. Science Advances. https://doi.org/10.1126/sciadv.adu1052
DOI: 10.1126/sciadv.adu1052
查核範圍：核對圖二至三的理論色域、配色與抖動對照。

[2] UC Berkeley News. Scientists trick the eye into seeing new color ‘olo’. 2025. 校方研究報導. https://news.berkeley.edu/2025/04/22/scientists-trick-the-eye-into-seeing-new-color-olo/
DOI: 未提供
查核範圍：對照團隊分工與受試者描述。

[3] James Fong, Hannah K. Doyle, Congli Wang, Alexandra E. Boehm, Sofie R. Herbeck, Vimal Prabhu Pandiyan, Brian P. Schmidt, Pavan Tiruveedhula, John E. Vanston, William S. Tuten, Ramkumar Sabesan, Austin Roorda, Ren Ng. Novel color via stimulation of individual photoreceptors at population scale. 2025. PubMed Central 全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC12007580/
DOI: 10.1126/sciadv.adu1052
查核範圍：讀取配色樣本數、座標、白光修正及限制。

[4] Fong, James, Doyle, Hannah, Wang, Congli, Boehm, Alexandra, Herbeck, Sofie, Pandiyan, Vimal Prabhu, Schmidt, Brian, Tiruveedhula, Pavan, Vanston, John Erik, Tuten, William, Sabesan, Ramkumar, Roorda, Austin, Ng, Ren. Data from: Novel color via stimulation of individual photoreceptors at population scale. 2025. Zenodo v1. https://zenodo.org/records/14015371
DOI: 10.5281/zenodo.14015371
查核範圍：核對作者與資料典藏紀錄，供配色再分析。


---

# 勢阱中心能量最低，三個電子為什麼在外圍排成三角形？

Wigner molecular crystals from multielectron moiré artificial atoms

學門：P07, P05, M04
機構：加州大學柏克萊分校、勞倫斯柏克萊國家實驗室與 MIT
關係：期刊及加州大學典藏列柏克萊物理團隊、國家實驗室材料科學部及 MIT 物理系合作者。
機構 ni2026-025：期刊及加州大學典藏列柏克萊物理團隊、國家實驗室材料科學部及 MIT 物理系合作者。 [1](<https://doi.org/10.1126/science.adk1348>) [2](<https://kavli.berkeley.edu/publications/wigner-molecular-crystals-multielectron-moir%C3%A9-artificial-atoms>)
機構 ni2026-093：作者署名含 Lawrence Berkeley National Laboratory 材料科學部。 [1](<https://doi.org/10.1126/science.adk1348>) [3](<https://escholarship.org/uc/item/6rg4t3rw>)
機構 ni2026-019：研究合作者列 MIT 物理系。 [1](<https://doi.org/10.1126/science.adk1348>) [3](<https://escholarship.org/uc/item/6rg4t3rw>)
狀態：等角三粒子教學模型以解析解與數值掃描交叉檢查，曲率增八倍時半徑減半。
查核：2026-12-05

## 研究問題

三個電子困在同一個最低點附近，為什麼影像有三個峰？

扭轉雙層 WS₂ 形成重複的莫爾勢阱。每格三電子時，穿隧圖出現三個分離峰。先用三粒子經典模型理解間距，再問量子展寬、三重對稱及局部應變如何影響能否看見三峰。

## 前沿意義

若只給每格一個總佔據數與單一排斥能，格內結構就消失了。實驗提供可區分有效哈密頓量的空間資訊。

## 先備理論

- 簡諧振子
- 變分法
- 穿隧態密度

## 形式系統

```text
E(r)=3kr²/2+√3 C/r
```

- k=m*ω² 是單阱近中心曲率，r 是各粒子離中心距離。
- C=e²/(4πε)，ε 取有效介電常數。

假設：
- 教學模型限制在正三角形構形、二維等向拋物阱與未屏蔽的 1/d 排斥。

第一項懲罰離心，第二項懲罰相互靠近。此模型只估尺度，完整量子密度見原文。

## 核心理論推導

### 1. 由圓心角求間距

```text
d²=2r²(1−cos120°)=3r²
```

等角排列使每一對的距離相同。 [1](<https://doi.org/10.1126/science.adk1348>) [4](<https://arxiv.org/abs/2301.00799>)

成立條件：三個粒子都在半徑 r 上。

### 2. 加總三對排斥

```text
U=3C/d=√3 C/r
```

每對只計一次。靠近中心的單體優勢會被發散的成對排斥抵銷。 [4](<https://arxiv.org/abs/2301.00799>)

成立條件：暫略有限厚度及閘極屏蔽。

### 3. 求平衡半徑

```text
3kr−√3 C/r²=0 ⇒ r³=C/(√3 k)
```

對總能量微分。曲率提高一倍，平衡半徑縮至約 0.794 倍。 [1](<https://doi.org/10.1126/science.adk1348>) [4](<https://arxiv.org/abs/2301.00799>)

成立條件：k、C 皆正。

### 4. 檢查穩定方向

```text
E″=3k+2√3 C/r³=9k
```

徑向同步呼吸方向是極小值。等向模型對整體旋轉沒有偏好，實際定向需考慮晶格。 [3](<https://escholarship.org/uc/item/6rg4t3rw>) [4](<https://arxiv.org/abs/2301.00799>)

成立條件：只檢查等角族中的徑向變分。

### 5. 和量子寬度比較

```text
ℓ=√(ℏ/(m*ω))，r/ℓ∝ω⁻¹ᐟ⁶
```

增強束縛時粒距相對振子寬度縮小，峰可能更難分開。三葉是否可見還受探針解析度影響。 [3](<https://escholarship.org/uc/item/6rg4t3rw>) [4](<https://arxiv.org/abs/2301.00799>)

成立條件：固定有效質量及介電環境。

## 證據與結果

每格三電子的圖二出現三峰且中心為局部低谷。 [1](<https://doi.org/10.1126/science.adk1348>) [3](<https://escholarship.org/uc/item/6rg4t3rw>)

證據閱讀範圍：full-text
限制：穿隧權重受偏壓與探針擾動影響，無法沿時間標記各電子軌跡。

圖三縮短週期時三峰轉弱，在 8.4 nm 範例已難個別辨識。 [3](<https://escholarship.org/uc/item/6rg4t3rw>)

證據閱讀範圍：full-text
限制：這是特定樣品與觀測條件，無法直接讀成普適臨界週期。

## 方法

- 以掃描穿隧影像比較每格不同填充下的局部電荷分布。
- 對照三粒子理論與中心峰、環狀或三葉形貌。
- 比較莫爾週期和局部應變，並評估探針擾動。

## 未解問題

- 把不同週期的理論密度套用相同點擴散函數，三峰何時仍可分辨？（編輯延伸提案）[3](<https://escholarship.org/uc/item/6rg4t3rw>) [4](<https://arxiv.org/abs/2301.00799>)
- 局部應變若選定三角形方向，取向關聯能跨越幾個莫爾晶格常數？（編輯延伸提案）[3](<https://escholarship.org/uc/item/6rg4t3rw>)

## 重現研究設計：從圖二與圖三量化三葉結構

輸入：等填充影像、比例尺、偏壓與局部應變標記。

1. 依晶格配準各格
2. 計算第三角向諧波
3. 對不同解析度做匹配模糊
4. 按樣品區塊比較峰谷差

基線：單一中心峰加相同儀器模糊。

診斷：
- 檢查漂移與偏壓
- 旋轉對齊前後比較

交付：
- 角向係數圖
- 週期敏感度表

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。
範圍：已算等向經典變分半徑，影像分析與量子多體求解仍待做。
預期用途：同時評估三重對稱訊號和中心是否空心。

## 已執行的數值核對

等角三粒子教學模型以解析解與數值掃描交叉檢查，曲率增八倍時半徑減半。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-008/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-008/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1126/science.adk1348>) 核對圖二、圖三的填充與週期比較。
- [2](<https://kavli.berkeley.edu/publications/wigner-molecular-crystals-multielectron-moir%C3%A9-artificial-atoms>) 核對研究歸屬和原論文連結。
- [3](<https://escholarship.org/uc/item/6rg4t3rw>) 讀取圖二的中心低谷、圖三的 8.4 nm 條件與探針效應。
- [4](<https://arxiv.org/abs/2301.00799>) 比對三電子時三葉電荷密度的理論預測。

## 參考文獻

[1] Hongyuan Li, Ziyu Xiang, Aidan P. Reddy, Trithep Devakul, Renee Sailus, Rounak Banerjee, Takashi Taniguchi, Kenji Watanabe, Sefaattin Tongay, Alex Zettl, Liang Fu, Michael F. Crommie, Feng Wang. Wigner molecular crystals from multielectron moiré artificial atoms. 2024. Science 385, 86–91. https://doi.org/10.1126/science.adk1348
DOI: 10.1126/science.adk1348
查核範圍：核對圖二、圖三的填充與週期比較。

[2] Kavli ENSI. Wigner molecular crystals from multielectron moiré artificial atoms. 2024. 柏克萊研究中心書目. https://kavli.berkeley.edu/publications/wigner-molecular-crystals-multielectron-moir%C3%A9-artificial-atoms
DOI: 未提供
查核範圍：核對研究歸屬和原論文連結。

[3] Hongyuan Li, Ziyu Xiang, Aidan P. Reddy, Trithep Devakul, Renee Sailus, Rounak Banerjee, Takashi Taniguchi, Kenji Watanabe, Sefaattin Tongay, Alex Zettl, Liang Fu, Michael F. Crommie, Feng Wang. Wigner molecular crystals from multielectron moiré artificial atoms. 2024. 加州大學典藏作者全文. https://escholarship.org/uc/item/6rg4t3rw
DOI: 10.1126/science.adk1348
查核範圍：讀取圖二的中心低谷、圖三的 8.4 nm 條件與探針效應。

[4] Aidan P. Reddy, Trithep Devakul, Liang Fu. Artificial atoms, Wigner molecules, and emergent Kagome lattice in semiconductor moiré superlattices. 2023. 先行理論作者稿. https://arxiv.org/abs/2301.00799
DOI: 10.48550/arXiv.2301.00799
查核範圍：比對三電子時三葉電荷密度的理論預測。


---

# 原子力預測偏小，為何高頻聲子也可能偏低？

Systematic softening in universal machine learning interatomic potentials

學門：X01, C05, P07, M02
機構：加州大學柏克萊分校與勞倫斯柏克萊國家實驗室
關係：Deng、Ceder 等在原文列柏克萊與勞倫斯柏克萊國家實驗室隸屬。
機構 ni2026-025：Deng、Ceder 等在原文列柏克萊與勞倫斯柏克萊國家實驗室隸屬。 [1](<https://doi.org/10.1038/s41524-024-01500-6>) [2](<https://kavli.berkeley.edu/node/2308>)
機構 ni2026-093：研究室典藏正文列 Lawrence Berkeley National Laboratory。 [1](<https://doi.org/10.1038/s41524-024-01500-6>) [3](<https://ceder.berkeley.edu/publications/2025_Bowen_PES-softening.pdf>)
狀態：已核對作者公開檔案，讀得 979 個材料鍵、9,308 個構形與 214,554 個 DFT 力分量。原檔沒有三模型的預測力。
查核：2026-12-05

## 研究問題

如果模型把恢復力低估 19%，聲子頻率也低 19% 嗎？

在偏離平衡的原子構形，三個通用機器學習勢常低估力的幅度。沿單一正常模切開勢能面，可將力的縮小與聲子頻率偏差連起來。跨構形的統計斜率仍需逐模檢驗。本次另逐筆查核作者典藏，追蹤從抽樣設計到可用構形的數量差。

## 前沿意義

模型在鬆弛結構附近能量很準，離開極小值時卻可能系統性低估曲率。這會影響從振動到遷移能障的不同預測。

## 先備理論

- 簡諧振動
- 最小平方法
- 質量加權矩陣

## 形式系統

```text
ω²=k/m，s=ΣF參 F模/ΣF參²
```

- k 是單一模式剛度，m 是等效質量，s 是過原點的力回歸斜率。

假設：
- 比較相同結構、座標、力單位與質量，模式近似不旋轉。

若同一模的力處處按 s 縮放，其頻率會按 √s 改變。

## 核心理論推導

### 1. 局部展開

```text
E(q)≈E₀+kq²/2
```

在平衡點一次項消失。加上常數偏差不改變力。 [1](<https://doi.org/10.1038/s41524-024-01500-6>) [3](<https://ceder.berkeley.edu/publications/2025_Bowen_PES-softening.pdf>)

成立條件：只保留簡諧項。

### 2. 由力求剛度

```text
F(q)=−kq，k≈−[F(h)−F(−h)]/(2h)
```

正負位移的差消掉常數力偏置。改變 h 可檢查非線性。 [3](<https://ceder.berkeley.edu/publications/2025_Bowen_PES-softening.pdf>)

成立條件：固定參考結構。

### 3. 直接估比例

```text
argminₛ Σ(F模−sF參)²=ΣF參F模/ΣF參²
```

對 s 微分並令零。大力樣本權重大，需另看小力區域。 [3](<https://ceder.berkeley.edu/publications/2025_Bowen_PES-softening.pdf>) [4](<https://doi.org/10.6084/m9.figshare.27307776>)

成立條件：教學採零截距，分母非零。

### 4. 連到頻率

```text
ω模/ω參=√s
```

若 k模=s k參，s=0.81 只讓頻率降約一成。跨模式不等比例時需對角化質量加權 Hessian。 [1](<https://doi.org/10.1038/s41524-024-01500-6>) [3](<https://ceder.berkeley.edu/publications/2025_Bowen_PES-softening.pdf>)

成立條件：同一穩定模式且 s>0。

### 5. 先查清楚計數分母

```text
Σₘ nₘ=9308，Σₘ 1{nₘ=10}=821
```

原文圖五描述抽取 1000 種材料。公開檔可辨認 979 個材料鍵，其中 821 個有十筆，另 158 個有一至九筆。圖四則另用 229 種材料比較最高聲子頻率。 [3](<https://ceder.berkeley.edu/publications/2025_Bowen_PES-softening.pdf>) [4](<https://doi.org/10.6084/m9.figshare.27307776>)

成立條件：逐鍵計數，不把缺少的構形補成零力，也不從四捨五入的百分比倒推圖五實際樣本數。

## 證據與結果

圖五中，M3GNet、CHGNet、MACE 的力軟化比例依序為 93.0%、98.1%、96.5%。 [1](<https://doi.org/10.1038/s41524-024-01500-6>) [3](<https://ceder.berkeley.edu/publications/2025_Bowen_PES-softening.pdf>) [4](<https://doi.org/10.6084/m9.figshare.27307776>)

證據閱讀範圍：full-text
限制：各比例對應本文模型版本與高能態抽樣。

圖四比較 229 種材料，三模型在多數材料低估最高聲子頻率。 [3](<https://ceder.berkeley.edu/publications/2025_Bowen_PES-softening.pdf>)

證據閱讀範圍：full-text
限制：單一最高頻率無法反映所有振動模的偏差。

已核對作者公開檔案，讀得 979 個材料鍵、9,308 個構形與 214,554 個 DFT 力分量。原檔沒有三模型的預測力。 [4](<https://doi.org/10.6084/m9.figshare.27307776>) [3](<https://ceder.berkeley.edu/publications/2025_Bowen_PES-softening.pdf>)

證據閱讀範圍：full-text
限制：僅憑公開檔案無法確定篩選或缺漏原因，也無法直接重算三個模型各自的軟化率。

## 方法

- 逐一核對 WBM 構形的原子數、DFT 力與迴歸分母。
- 逐材料將模型預測力對參考力回歸，估計軟化尺度。
- 另對聲子基準比較最高頻率比值，檢查簡諧近似能解釋的範圍。

## 未解問題

- 依力幅度分層估斜率後，缺陷附近與平衡附近是否仍可共用縮放係數？（編輯延伸提案）[3](<https://ceder.berkeley.edu/publications/2025_Bowen_PES-softening.pdf>) [4](<https://doi.org/10.6084/m9.figshare.27307776>)
- 若按化學家族留出，少量微調對低頻不穩定模是否也有改善？（編輯延伸提案）[1](<https://doi.org/10.1038/s41524-024-01500-6>)

## 重現研究設計：分離力幅偏差與模態偏差

輸入：WBM 高能態、模型版本與對齊的 DFT 力，聲子另取原文基準。 以 python3 check.py 檢查隨附摘要。從 Figshare 取得原 JSON 後，另執行 python3 check.py --source WBM_high_energy_states.json 比對雜湊、欄位、原子與力的數量及逐材料平方和。

1. 統一力方向與單位
2. 逐化合物估斜率
3. 按構形分塊重抽
4. 另對匹配模態比較頻率比與平方根預測

基線：過原點單斜率。

診斷：
- 加入截距重算
- 標示虛頻和模態交叉

交付：
- 斜率分布
- 逐模殘差圖

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。
範圍：已按材料核對構形、力分量數與過原點回歸的分母，並驗算單模例。未重跑模型或 DFT。
預期用途：定位等比例近似在哪些構形失準。

## 已執行的數值核對

已核對作者公開檔案，讀得 979 個材料鍵、9,308 個構形與 214,554 個 DFT 力分量。原檔沒有三模型的預測力。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-009/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-009/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41524-024-01500-6>) 核對圖四聲子與圖五高能態力的不同樣本。
- [2](<https://kavli.berkeley.edu/node/2308>) 核對機構與論文標題。
- [3](<https://ceder.berkeley.edu/publications/2025_Bowen_PES-softening.pdf>) 讀圖四、圖五及資料說明，核對基準與分母。
- [4](<https://doi.org/10.6084/m9.figshare.27307776>) 下載並核對 Figshare 原檔 50005317。逐構形檢查欄位、原子數及力分量，按材料計算迴歸分母。

## 參考文獻

[1] Bowen Deng, Yunyeong Choi, Peichen Zhong, Janosh Riebesell, Shashwat Anand, Zhuohan Li, KyuJung Jun, Kristin A. Persson, Gerbrand Ceder. Systematic softening in universal machine learning interatomic potentials. 2025. npj Computational Materials 11, 9. https://doi.org/10.1038/s41524-024-01500-6
DOI: 10.1038/s41524-024-01500-6
查核範圍：核對圖四聲子與圖五高能態力的不同樣本。

[2] Kavli ENSI. Systematic softening in universal machine learning interatomic potentials. 2025. 柏克萊研究中心目錄. https://kavli.berkeley.edu/node/2308
DOI: 未提供
查核範圍：核對機構與論文標題。

[3] Bowen Deng, Yunyeong Choi, Peichen Zhong, Janosh Riebesell, Shashwat Anand, Zhuohan Li, KyuJung Jun, Kristin A. Persson, Gerbrand Ceder. Systematic softening in universal machine learning interatomic potentials. 2025. 研究室典藏全文. https://ceder.berkeley.edu/publications/2025_Bowen_PES-softening.pdf
DOI: 10.1038/s41524-024-01500-6
查核範圍：讀圖四、圖五及資料說明，核對基準與分母。

[4] Deng, Bowen. WBM high energy states. 2024. Figshare. https://doi.org/10.6084/m9.figshare.27307776
DOI: 10.6084/m9.figshare.27307776
查核範圍：下載並核對 Figshare 原檔 50005317。逐構形檢查欄位、原子數及力分量，按材料計算迴歸分母。


---

# 鄰星造成的一毫角秒偏差，怎樣改變孤立黑洞的質量估計？

A Reanalysis of the Isolated Black Hole Candidate OGLE-2011-BLG-0462/MOA-2011-BLG-191

學門：E05, P06, X06
機構：加州大學柏克萊分校天文系
關係：作者稿首頁列 Casey Y. Lam、Jessica R. Lu 均屬柏克萊天文系。另列 Sahu 團隊的後續獨立分析供比較。
機構 ni2026-025：作者稿首頁列 Casey Y. Lam、Jessica R. Lu 均屬柏克萊天文系。另列 Sahu 團隊的後續獨立分析供比較。 [1](<https://doi.org/10.3847/1538-4357/aced4a>) [2](<https://news.berkeley.edu/2022/06/10/astronomers-may-have-detected-a-dark-free-floating-black-hole/>)
狀態：從 4.79 mas 與 0.10 重得最大光心偏移 1.69 mas，代入質量約 5.88 個太陽質量。
查核：2026-12-05

## 研究問題

附近亮星造成一毫角秒的位置偏差，真的足以改變黑洞秤重嗎？

透鏡事件的亮度持續時間同時取決於質量、距離與橫向運動。哈伯影像提供光心偏移，年度視差再給一個幾何約束。OB110462 的爭議說明，事件退亮後量錯基線也能大幅改寫質量。

## 前沿意義

暗透鏡的質量分布關係到恆星演化。若混光偏差與訊號同量級，重做逐幅點擴散函數校正，可能比多加幾個光變點更重要。

## 先備理論

- 弱場重力透鏡
- 天球視差
- 聯合後驗

## 形式系統

```text
M=θE/(κπE)，κ≈8.144 mas/M☉
```

- θE 是角愛因斯坦半徑，πE 是無因次微透鏡視差向量的長度。
- mas 表示毫角秒。

假設：
- 近似暗點透鏡、點源，兩像無法分辨且額外混光已校正。

角偏折與軌道視差結合可解除部分質量、距離和速度退化。

## 核心理論推導

### 1. 寫下幾何尺度

```text
θE²=κMπ相對
```

距離因子收進透鏡與源的視差差值，單靠 θE 仍只能固定乘積。 [1](<https://doi.org/10.3847/1538-4357/aced4a>) [3](<https://arxiv.org/pdf/2308.03302>)

成立條件：透鏡較近，視差差為正。

### 2. 由光變約束運動

```text
tE=θE/μ相對，πE=π相對/θE
```

長事件也可能源自低自行。地球軌道造成的光變偏離可約束視差。 [3](<https://arxiv.org/pdf/2308.03302>)

成立條件：需在同一參考系處理自行。

### 3. 由兩像加權求光心

```text
δθ=θE u/(u²+2)
```

以兩像的正通量作權重後扣除無透鏡的源位置。u 是源與鏡的角距除以 θE。 [3](<https://arxiv.org/pdf/2308.03302>)

成立條件：不計透鏡自發光。

### 4. 找偏移峰值

```text
dδθ/du=θE(2−u²)/(u²+2)²
```

u=√2 時達 θE/(2√2)。代入 4.79 mas 得 1.69 mas，正好可與表列尺度比對。 [3](<https://arxiv.org/pdf/2308.03302>)

成立條件：軌跡需能通過這個 u 才達到峰值。

### 5. 消去相對視差

```text
M/M☉≈4.79/(8.144×0.10)=5.88
```

以表列邊際中位數代入可檢查量級。正式質量應逐筆變換聯合後驗再取分位數。 [1](<https://doi.org/10.3847/1538-4357/aced4a>) [3](<https://arxiv.org/pdf/2308.03302>)

成立條件：比值的中位數一般不等於中位數的比值，表值另有四捨五入。

## 證據與結果

Lam 與 Lu 重分析得約 6.0 個太陽質量，68% 區間約 5.0 至 7.2。相隔約 0.4 角秒的亮星能使退亮期位置估計改變約 1 mas。 [1](<https://doi.org/10.3847/1538-4357/aced4a>) [3](<https://arxiv.org/pdf/2308.03302>) [5](<https://arxiv.org/abs/2202.01903>)

證據閱讀範圍：full-text
限制：鄰星偏差須逐時建模，不能把 1 mas 直接從峰值相減。

Sahu 等 2025 作者稿用更新資料報告 7.15±0.83 個太陽質量。 [4](<https://arxiv.org/abs/2503.07820>)

證據閱讀範圍：abstract
限制：兩組使用部分相同觀測，直接按獨立高斯權重平均會低估不確定度。

## 方法

- 用鄰星點擴散函數校正哈伯影像中的光心位置。
- 聯合擬合 OGLE 光變與跨期測位，限制視差和角愛因斯坦半徑。
- 在聯合後驗內換算質量，對讀不同團隊的鄰星處理。

## 未解問題

- 在相同底片注入人工星時，偏差會如何隨望遠鏡姿態與亮度比變化？（編輯延伸提案）[3](<https://arxiv.org/pdf/2308.03302>) [4](<https://arxiv.org/abs/2503.07820>)
- 若讓不同濾鏡各有色依位置偏差，微透鏡視差和自行的相關性改變多少？（編輯延伸提案）[3](<https://arxiv.org/pdf/2308.03302>)

## 重現研究設計：檢查混光校正對質量後驗的影響

輸入：哈伯各期測位、OGLE 光變、鄰星點擴散函數與擬合樣本。

1. 校正鄰星並注入人工源
2. 同時擬合自行與年度視差
3. 逐筆轉換質量
4. 分濾鏡及年代重做

基線：作者表列中位數及單點透鏡。

診斷：
- 留出退亮期測點
- 檢查位置殘差與望遠鏡方向

交付：
- 偏差地圖
- 質量分位表

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。
範圍：已換算表列角尺度與質量量級。尚未從底片重做測位。
預期用途：可直接量化基線校正對後驗尾部的影響。

## 已執行的數值核對

從 4.79 mas 與 0.10 重得最大光心偏移 1.69 mas，代入質量約 5.88 個太陽質量。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-010/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-010/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.3847/1538-4357/aced4a>) 核對重分析的質量與亮鄰星問題。
- [2](<https://news.berkeley.edu/2022/06/10/astronomers-may-have-detected-a-dark-free-floating-black-hole/>) 辨認團隊與早期不確定度，更新結果見 2023 原文。
- [3](<https://arxiv.org/pdf/2308.03302>) 查讀參數表的 θE、πE、最大光心偏移與圖十二的位置偏差。
- [4](<https://arxiv.org/abs/2503.07820>) 核對更新質量與逐幅鄰星扣除的重要性。
- [5](<https://arxiv.org/abs/2202.01903>) 回查最初的低質量解。

## 參考文獻

[1] Casey Y. Lam, Jessica R. Lu. A Reanalysis of the Isolated Black Hole Candidate OGLE-2011-BLG-0462/MOA-2011-BLG-191. 2023. The Astrophysical Journal 955, 116. https://doi.org/10.3847/1538-4357/aced4a
DOI: 10.3847/1538-4357/aced4a
查核範圍：核對重分析的質量與亮鄰星問題。

[2] UC Berkeley News. Astronomers may have detected a ‘dark’ free-floating black hole. 2022. 早期研究訪談. https://news.berkeley.edu/2022/06/10/astronomers-may-have-detected-a-dark-free-floating-black-hole/
DOI: 未提供
查核範圍：辨認團隊與早期不確定度，更新結果見 2023 原文。

[3] Casey Y. Lam, Jessica R. Lu. A re-analysis of the isolated black hole candidate OGLE-2011-BLG-0462/MOA-2011-BLG-191. 2023. 作者全文. https://arxiv.org/pdf/2308.03302
DOI: 未提供
查核範圍：查讀參數表的 θE、πE、最大光心偏移與圖十二的位置偏差。

[4] Kailash C. Sahu 等. OGLE-2011-BLG-0462: An Isolated Stellar-Mass Black Hole Confirmed Using New HST Astrometry and Updated Photometry. 2025. 後續獨立作者稿. https://arxiv.org/abs/2503.07820
DOI: 10.48550/arXiv.2503.07820
查核範圍：核對更新質量與逐幅鄰星扣除的重要性。

[5] Casey Y. Lam 等. An isolated mass gap black hole or neutron star detected with astrometric microlensing. 2022. 前期作者稿. https://arxiv.org/abs/2202.01903
DOI: 10.48550/arXiv.2202.01903
查核範圍：回查最初的低質量解。


---

# 只看校準樣本，怎樣替下一筆資料預留風險？

Conformal Risk Control

學門：M06, X02, M08
機構：加州大學柏克萊分校與 MIT、史丹佛等合作團隊
關係：ICLR 正式稿列第一作者 Anastasios N. Angelopoulos 屬柏克萊，Bates、Fisch 屬 MIT，Lei 屬史丹佛，Schuster 屬 Google Research。
機構 ni2026-025：ICLR 正式稿列第一作者 Anastasios N. Angelopoulos 屬柏克萊，Bates、Fisch 屬 MIT，Lei 屬史丹佛，Schuster 屬 Google Research。 [1](<https://openreview.net/forum?id=33XGfHLtZg>) [2](<https://www2.eecs.berkeley.edu/Pubs/TechRpts/2024/EECS-2024-226.html>)
機構 ni2026-019：正式稿列 Stephen Bates 與 Adam Fisch 屬 MIT。 [1](<https://openreview.net/forum?id=33XGfHLtZg>) [3](<https://openreview.net/pdf?id=33XGfHLtZg>)
機構 ni2026-021：正式稿列 Lihua Lei 屬史丹佛。 [1](<https://openreview.net/forum?id=33XGfHLtZg>) [3](<https://openreview.net/pdf?id=33XGfHLtZg>)
狀態：逐一枚舉十種留一方式。目標 0.25 時，預留規則的平均損失為 0.2，直接校準則為 0.3。
查核：2026-12-05

## 研究問題

想把下一筆的平均漏標損失控制在一成，99 筆校準資料可以用滿一成預算嗎？

任務損失可以是漏掉的標籤比例。只要擴大預測集合會單調降低損失，便可把未知下一筆暫按最壞情況記帳，再以可交換性把全體平均連到新樣本的期望損失。

## 前沿意義

這個有限樣本論證容許連續或多階損失，適合檢查研究者常混用的平均風險、逐群條件保證和高機率界。

## 先備理論

- 條件期望
- 可交換性
- 順序統計

## 形式系統

```text
λ̂=inf{λ : (Σᵢ₌₁ⁿLᵢ(λ)+B)/(n+1)≤α}
```

- L 是損失，B 是其共同上界，α 為目標風險。
- λ 越大，集合越寬且損失不增加。

假設：
- n+1 條損失函數可交換、右連續且單調不增。
- 最大 λ 存在且每筆在此損失至多 α，空集合回退到此端點。

定理控制校準與新資料一起平均的下一筆期望損失。以下直接在有限參數格點上證明。

## 核心理論推導

### 1. 預留最壞一筆

```text
R̂ₙ≤α−(B−α)/n
```

把式四移項。n=99、B=1、α=0.1 時校準平均至多 9/99，二元損失最多錯九筆。 [1](<https://openreview.net/forum?id=33XGfHLtZg>) [3](<https://openreview.net/pdf?id=33XGfHLtZg>)

成立條件：若門檻為負，依端點規則處理。

### 2. 引入全知比較值

```text
λ*=min{λ : Σᵢ₌₁ⁿ⁺¹Lᵢ(λ)≤(n+1)α}
```

為證明暫時看見新樣本。比較值對全部次序置換不變。 [3](<https://openreview.net/pdf?id=33XGfHLtZg>)

成立條件：在有限有序格點，最大端點可行。

### 3. 比較可行集合

```text
Lₙ₊₁≤B ⇒ λ̂≥λ*
```

凡通過最壞預留的參數都通過全知檢查。若找不到，最大端點亦至少等於比較值。 [3](<https://openreview.net/pdf?id=33XGfHLtZg>)

成立條件：B 同時界住全部參數的損失。

### 4. 利用單調方向

```text
Lₙ₊₁(λ̂)≤Lₙ₊₁(λ*)
```

較保守的參數不會增加測試損失。若加入對集合大小的處罰，這一步可能失效。 [3](<https://openreview.net/pdf?id=33XGfHLtZg>) [5](<https://arxiv.org/abs/2602.20151>)

成立條件：對每條損失曲線逐點單調。

### 5. 對最後位置取平均

```text
E[Lₙ₊₁(λ*)∣無序樣本]=ΣLᵢ(λ*)/(n+1)≤α
```

給定無序集合，任何一筆都等可能在最後，且比較值固定。與前式合併再取總期望即得結論。 [1](<https://openreview.net/forum?id=33XGfHLtZg>) [3](<https://openreview.net/pdf?id=33XGfHLtZg>)

成立條件：交換性用在 λ*，直接固定依賴校準順序的 λ̂ 會破壞論證。

## 證據與結果

定理一對可交換的有界單調損失給出下一筆期望損失上界。 [1](<https://openreview.net/forum?id=33XGfHLtZg>) [3](<https://openreview.net/pdf?id=33XGfHLtZg>)

證據閱讀範圍：full-text
限制：固定某次校準集後的條件風險可能超標。

論文將方法用於假陰性率等任務，並討論非單調時原規則失效。 [1](<https://openreview.net/forum?id=33XGfHLtZg>) [3](<https://openreview.net/pdf?id=33XGfHLtZg>) [5](<https://arxiv.org/abs/2602.20151>)

證據閱讀範圍：full-text
限制：更換損失必須重新檢查單調性，後續一般化另有條件。

## 方法

- 以巢狀集合形成單調損失曲線。
- 以未知一筆的損失上界修正可行門檻。
- 透過全知比較值證明期望界，再以十種留一位置檢查有限樣本行為。

## 未解問題

- 若不同群體各有少量校準資料，分層與合併預留各付出多少集合大小？（編輯延伸提案）[1](<https://openreview.net/forum?id=33XGfHLtZg>) [3](<https://openreview.net/pdf?id=33XGfHLtZg>)
- 把漏標率改成同時懲罰誤報的損失後，原證明哪個比較步驟先失效？可如何建上包絡？（編輯延伸提案）[3](<https://openreview.net/pdf?id=33XGfHLtZg>) [5](<https://arxiv.org/abs/2602.20151>)

## 重現研究設計：枚舉最後一筆以驗證風險保證

輸入：程式附十條門檻型二元損失，以整數算術比較。

1. 輪流留一筆為測試
2. 用其餘九筆搜尋最小參數
3. 比較有無最壞預留
4. 平均十次的測試損失

基線：直接令校準平均不超過 0.25。

診斷：
- 核對端點回退
- 替換重複門檻檢查同分

交付：
- 逐次決策表
- 平均損失比較

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。
範圍：已完整枚舉十筆教學例，未重跑論文影像及語言資料。
預期用途：目標 0.25 時，預留規則的平均損失為 0.2，直接用校準平均則為 0.3。

## 已執行的數值核對

逐一枚舉十種留一方式。目標 0.25 時，預留規則的平均損失為 0.2，直接校準則為 0.3。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-011/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-011/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://openreview.net/forum?id=33XGfHLtZg>) 讀正式稿式四、定理一與非單調反例。
- [2](<https://www2.eecs.berkeley.edu/Pubs/TechRpts/2024/EECS-2024-226.html>) 查核作者在校內的研究脈絡。
- [3](<https://openreview.net/pdf?id=33XGfHLtZg>) 由首頁核對隸屬，逐行對讀定理一的交換性步驟。
- [4](<https://github.com/aangelopoulos/conformal-risk>) 定位單調任務的實作。
- [5](<https://arxiv.org/abs/2602.20151>) 查核延伸提出的非單調問題，原定理仍按原假設讀。

## 參考文獻

[1] Anastasios N. Angelopoulos, Stephen Bates, Adam Fisch, Lihua Lei, Tal Schuster. Conformal Risk Control. 2024. ICLR 2024. https://openreview.net/forum?id=33XGfHLtZg
DOI: 未提供
查核範圍：讀正式稿式四、定理一與非單調反例。

[2] Anastasios Angelopoulos. Statistical Guarantees for Black-Box Models. 2024. 柏克萊 EECS 研究報告. https://www2.eecs.berkeley.edu/Pubs/TechRpts/2024/EECS-2024-226.html
DOI: 未提供
查核範圍：查核作者在校內的研究脈絡。

[3] Anastasios N. Angelopoulos, Stephen Bates, Adam Fisch, Lihua Lei, Tal Schuster. Conformal Risk Control. 2024. 會議全文，與主文同篇. https://openreview.net/pdf?id=33XGfHLtZg
DOI: 未提供
查核範圍：由首頁核對隸屬，逐行對讀定理一的交換性步驟。

[4] Anastasios N. Angelopoulos 等. conformal-risk. 頁面未標年份. 作者程式. https://github.com/aangelopoulos/conformal-risk
DOI: 未提供
查核範圍：定位單調任務的實作。

[5] Anastasios N. Angelopoulos. Conformal Risk Control for Non-Monotonic Losses. 2026. 延伸作者稿. https://arxiv.org/abs/2602.20151
DOI: 10.48550/arXiv.2602.20151
查核範圍：查核延伸提出的非單調問題，原定理仍按原假設讀。


---

# 八十一萬個小地震機制解，能反推出地殼承受幾兆帕嗎？

Stress Model of California: Fault-Stress Interactions Across a Complex Plate Boundary System From Focal Mechanisms of Small Earthquakes

學門：E02, M02, P01
機構：加州大學柏克萊分校、同濟大學與合作團隊
關係：期刊首頁列 Bürgmann、Taira、Allen 的柏克萊地震實驗室隸屬，第一作者 Cheng 列同濟大學。
機構 ni2026-025：期刊首頁列 Bürgmann、Taira、Allen 的柏克萊地震實驗室隸屬，第一作者 Cheng 列同濟大學。 [1](<https://doi.org/10.1029/2025JB032164>) [2](<https://rallen.berkeley.edu/pub/>)
狀態：用三種合成斷層方向驗證 Σ→3Σ+7I 保留滑移方向及 R=0.5。
查核：2026-12-05

## 研究問題

有八十一萬個小地震機制解，為什麼仍難讀出絕對應力？

震源機制提供可能的破裂平面及滑移方向。把許多不同方向的斷層合起來，可以估計主應力方向與相對大小。即使機制解再多，有兩種改變應力張量的方式仍不影響預測的滑移方向。

## 前沿意義

沿聖安地列斯斷層，局部應力可隨幾何轉折旋轉。要判斷這是物理訊號還是反演解析度的結果，需要同時追蹤節面歧義、取樣密度與空間平滑。

## 先備理論

- 張量投影
- 特徵分解
- 反問題

## 形式系統

```text
t=Σn，τ=(I−nnᵀ)Σn，R=(σ₁−σ₂)/(σ₁−σ₃)
```

- Σ 是對稱應力張量，n 是斷層單位法向量。
- t 是牽引，τ 是面內剪牽引，σ₁≥σ₂≥σ₃ 採壓縮為正。

假設：
- 每一空間格內應力近似均勻，選定節面後以剪牽引方向預測滑移。

只觀察方向時，可以估主軸與一個應力比。絕對尺度和等向偏移需要其他資料。

## 核心理論推導

### 1. 取出面內分量

```text
τ=t−(nᵀt)n
```

將沿法向的牽引扣掉，留下與斷層面平行的向量。 [1](<https://doi.org/10.1029/2025JB032164>) [3](<https://rallen.berkeley.edu/pub/2026Cheng/ChengEtAl-CAstress-JGR-2026.pdf>)

成立條件：n 已歸一化。

### 2. 把模型轉成角殘差

```text
cos δ=sᵀτ/‖τ‖
```

選定兩個候選節面中的一個，將觀測單位滑移 s 與模型方向比較。 [3](<https://rallen.berkeley.edu/pub/2026Cheng/ChengEtAl-CAstress-JGR-2026.pdf>)

成立條件：剪牽引非零，符號依同一滑移約定；節面選擇另有不確定度。

### 3. 找出看不見的方向

```text
Σ′=aΣ+bI ⇒ τ′=aτ
```

等向項 bI 投影後消失，正倍數 a 又在歸一化時消失。 [3](<https://rallen.berkeley.edu/pub/2026Cheng/ChengEtAl-CAstress-JGR-2026.pdf>)

成立條件：a>0，這裡限定只用方向的反演。

### 4. 數可識別參數

```text
6−1−1=4
```

對稱 3×3 矩陣有六個自由度。扣掉等向平移和尺度後，通常留下三個主軸姿態參數與一個應力比。 [3](<https://rallen.berkeley.edu/pub/2026Cheng/ChengEtAl-CAstress-JGR-2026.pdf>)

成立條件：特徵值互異且斷層取向足夠多樣；這是上限。

### 5. 檢查不變量

```text
R=(σ₁−σ₂)/(σ₁−σ₃)=(σ₁′−σ₂′)/(σ₁′−σ₃′)
```

差值消 b，比值消 a。將 (9,5,1) 變為 (34,22,10) 後 R 仍是 0.5。 [3](<https://rallen.berkeley.edu/pub/2026Cheng/ChengEtAl-CAstress-JGR-2026.pdf>) [4](<https://doi.org/10.17632/2np9vw5v7w.2>)

成立條件：依本文式三，其他文獻可能用互補比值。

## 證據與結果

研究取得 810,562 個高品質機制解，約佔 1981 至 2021 年已重新定位地震的 51.5%，並建立二維、三維模型。 [1](<https://doi.org/10.1029/2025JB032164>) [3](<https://rallen.berkeley.edu/pub/2026Cheng/ChengEtAl-CAstress-JGR-2026.pdf>)

證據閱讀範圍：full-text
限制：全州事件數很大，個別網格仍可能缺少多樣取向。

作者辨認約五十公里尺度的局部旋轉，並評估 350 條主要斷層的相對取向與失穩指標。 [3](<https://rallen.berkeley.edu/pub/2026Cheng/ChengEtAl-CAstress-JGR-2026.pdf>)

證據閱讀範圍：full-text
限制：指標受摩擦及節面假設影響，單靠取向無法給出下一次地震時間。

## 方法

- 從初動極性及振幅比取得雙節面候選。
- 在空間網格內估主軸和相對應力，追蹤節面選定與品質條件。
- 比較主軸旋轉和斷層走向，將幾何失穩指標與絕對應力區分。

## 未解問題

- 將單一最佳節面改為兩節面加權後，主軸旋轉仍集中在相同斷層彎折嗎？（編輯延伸提案）[3](<https://rallen.berkeley.edu/pub/2026Cheng/ChengEtAl-CAstress-JGR-2026.pdf>)
- 以空間區塊留出檢驗時，哪些網格的旋轉會隨平滑尺度消失？（編輯延伸提案）[3](<https://rallen.berkeley.edu/pub/2026Cheng/ChengEtAl-CAstress-JGR-2026.pdf>) [4](<https://doi.org/10.17632/2np9vw5v7w.2>)

## 重現研究設計：以公開機制解檢查張量不可識別性

輸入：作者第二版目錄、網格、節面與應力軸。

1. 挑取幾何多樣的網格
2. 重建歸一化應力張量
3. 對各節面計算角殘差
4. 改變尺度及等向偏移再比較，另調整節面權重

基線：固定網格與原文節面選擇。

診斷：
- 檢查正負號與近零剪力
- 分深度比較方位

交付：
- 角殘差分布
- 網格敏感度圖

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。
範圍：已用合成張量驗證不變性。未重新反演全州目錄。
預期用途：固定節面時，正尺度與等向平移應保留方向。改變節面則可能旋轉主軸。

## 已執行的數值核對

用三種合成斷層方向驗證 Σ→3Σ+7I 保留滑移方向及 R=0.5。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-012/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-012/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1029/2025JB032164>) 核對摘要機制解數、研究範圍及式三。
- [2](<https://rallen.berkeley.edu/pub/>) 辨認研究者與論文，署名見期刊首頁。
- [3](<https://rallen.berkeley.edu/pub/2026Cheng/ChengEtAl-CAstress-JGR-2026.pdf>) 對讀第三節的節面選擇、應力比定義與網格品質條件。
- [4](<https://doi.org/10.17632/2np9vw5v7w.2>) 依期刊資料引文固定第二版，供逐格檢查。

## 參考文獻

[1] Yifang Cheng, Roland Bürgmann, Taka'aki Taira, Zonghu Liao, Richard M. Allen. Stress Model of California: Fault-Stress Interactions Across a Complex Plate Boundary System From Focal Mechanisms of Small Earthquakes. 2026. JGR Solid Earth 131. https://doi.org/10.1029/2025JB032164
DOI: 10.1029/2025JB032164
查核範圍：核對摘要機制解數、研究範圍及式三。

[2] Richard M. Allen. Richard M. Allen — Publications. 頁面未標年份. 柏克萊研究者著作目錄. https://rallen.berkeley.edu/pub/
DOI: 未提供
查核範圍：辨認研究者與論文，署名見期刊首頁。

[3] Yifang Cheng, Roland Bürgmann, Taka'aki Taira, Zonghu Liao, Richard M. Allen. California stress model, author-hosted journal article. 2026. 柏克萊作者全文. https://rallen.berkeley.edu/pub/2026Cheng/ChengEtAl-CAstress-JGR-2026.pdf
DOI: 10.1029/2025JB032164
查核範圍：對讀第三節的節面選擇、應力比定義與網格品質條件。

[4] Cheng, Yifang, Burgmann, Roland, Taira, Takaaki, Liao, Zonghu, Allen, Richard. Statewide California focal mechanism catalog and stress model (1981-2021). 2025. Mendeley Data v2. https://doi.org/10.17632/2np9vw5v7w.2
DOI: 10.17632/2np9vw5v7w.2
查核範圍：依期刊資料引文固定第二版，供逐格檢查。


---

# 鋨氧化物摻入電子後仍然絕緣，核磁共振怎麼辨認局域電荷的跳遷？

Spin-orbital Jahn-Teller bipolarons

學門：P07, P05, C04
機構：巴黎理工學院聯盟（IP Paris）／École polytechnique
關係：Dario Fiore Mosca 與 Leonid V. Pourovskii 列 CPHT、CNRS、École polytechnique、IP Paris。研究結合多校電子結構與局部磁性量測。

狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-05

## 研究問題

鋨氧化物摻入電子後仍然絕緣，核磁共振怎麼辨認局域電荷的跳遷？

在 Ba₂Na₁₋ₓCaₓOsO₆ 中，計算得到 d¹ 與 d² 位點共存，後者比例隨摻雜增加，整個系列仍保持絕緣。 鈣取代鈉增加電子數。局部晶格畸變可降低把額外電子留在特定鋨位點的能量。電子偶爾跨越能障時會擾動附近核自旋，於是絕緣體仍有能測到的電荷動力學。

## 前沿意義

從弛豫峰看到的時間尺度，如何和計算所得的局部多重態及整體能隙接起來，決定了雙極化子解釋的說服力。

## 先備理論

- 晶場分裂
- 自旋軌道耦合
- 核磁弛豫

## 形式系統

```text
τ(100 K)/τ(130 K)=exp[(E_a/k_B)(1/100−1/130)]
```

- Q 為局部畸變，K 為有效彈性常數，g 為線性耦合。
- ω 是核自旋角頻率，τ 是局部場相關時間，k_B 為波茲曼常數。

假設：
- 氧化學計量固定，價數為離子計數。
- 沿用圖 2 擬合能障，時間比是外推算例。

代入 74 meV 得約 7.26。降溫使跳遷變慢，峰高卻可能在穿越共振後下降。

## 核心理論推導

### 1. 用電中性固定平均價數

```text
2×2+(1−x)+2x+v−12=0，v=7−x
```

每個 Ca²⁺ 取代 Na⁺ 多供一電子，名義 5d 佔據為 1+x。 [1](<https://doi.org/10.1038/s41467-024-46621-0>)

成立條件：氧化學計量固定，價數為離子計數。

### 2. 估計局部晶格鬆弛

```text
E(Q)=KQ²/2−gQ，Q*=g/K，ΔE=−g²/(2K)
```

對 Q 微分為零得到畸變後的能量收益。局域化還要與動能損失競爭。 [1](<https://doi.org/10.1038/s41467-024-46621-0>)

成立條件：單一諧振座標示意，K>0。

### 3. 把跳遷時間轉成可測訊號

```text
J(ω)=2⟨δB²⟩τ/(1+ω²τ²)
```

指數衰減的局部場自相關做傅立葉轉換後，在固定 ω 下對 τ 有極大值。 [1](<https://doi.org/10.1038/s41467-024-46621-0>)

成立條件：平穩、單相關時間，先忽略高次諧波。

### 4. 用峰溫排除未知前因子

```text
ωτ(T_p)=1，ln(ω₂/ω₁)=(E_a/k_B)(1/T_p1−1/T_p2)
```

把 τ=τ₀ exp(E_a/k_BT) 代入兩個共振條件，再相除，即可規劃變磁場交叉檢驗。 [1](<https://doi.org/10.1038/s41467-024-46621-0>)

成立條件：兩場共用 τ₀ 和 E_a，弛豫由單個譜項主導。

### 5. 把能障換成時間尺度比

```text
τ(100 K)/τ(130 K)=exp[(E_a/k_B)(1/100−1/130)]
```

代入 74 meV 得約 7.26。降溫使跳遷變慢，峰高卻可能在穿越共振後下降。 [1](<https://doi.org/10.1038/s41467-024-46621-0>)

成立條件：沿用圖 2 擬合能障，時間比是外推算例。

## 證據與結果

在 Ba₂Na₁₋ₓCaₓOsO₆ 中，計算得到 d¹ 與 d² 位點共存，後者比例隨摻雜增加，整個系列仍保持絕緣。 [1](<https://doi.org/10.1038/s41467-024-46621-0>)

證據閱讀範圍：full-text
限制：局部有效角動量由含關聯與自旋軌道耦合的模型指認。

核磁自旋晶格弛豫異常峰的熱活化擬合給出 74 ± 2 meV，作者用局部結構與磁性探針交叉判讀。 [1](<https://doi.org/10.1038/s41467-024-46621-0>)

證據閱讀範圍：full-text
限制：單一弛豫峰的位置同時依賴嘗試時間與能障。

## 方法

- 用電中性固定平均價數
- 把跳遷時間轉成可測訊號
- 把能障換成時間尺度比

## 未解問題

- 若分布式能障取代單一 τ，變磁場峰寬能否分離無序與熱活化？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-024-46621-0>)
- 固定載子數施加單軸應變，局部 d² 比例與跳遷能障會同步改變嗎？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-024-46621-0>)

## 重現研究設計：從局部核算到原文檢驗 · 雙極化子

輸入：圖 2 弛豫點、外場與誤差，及維也納大學 PHAIDRA 結構檔。完整能帶計算另需作者所列授權軟體。

1. 先以 Python 3 執行隨附的 check.py，核對本頁算例。以下為延伸實作設計。
2. 按探針分開讀取峰位與背景。
3. 以單能障和能障分布分別擬合，保存 τ₀ 與 E_a 的共變異。
4. 留出一個外場，以其他峰位預測其峰溫。
5. 在相同晶胞比較允許和禁止局部畸變時的能量與能隙。

基線：圖 1–4。在 Ba₂Na₁₋ₓCaₓOsO₆ 中，計算得到 d¹ 與 d² 位點共存，後者比例隨摻雜增加，整個系列仍保持絕緣。

診斷：
- 留出一個外場，以其他峰位預測其峰溫。
- 在相同晶胞比較允許和禁止局部畸變時的能量與能隙。

交付：
- 雙極化子的參數、單位與輸入版本表
- 圖 1–4的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：將圖 2 的 74 ± 2 meV 代入熱活化式，換算 100 K 與 130 K 的時間比及端點。 其餘研究流程尚待執行。
預期用途：將圖 2 的 74 ± 2 meV 代入熱活化式，換算 100 K 與 130 K 的時間比及端點。 程式輸出 72 meV gives ratio 6.877  74 meV gives ratio 7.255  76 meV gives ratio 7.654。

## 已執行的數值核對

將圖 2 的 74 ± 2 meV 代入熱活化式，換算 100 K 與 130 K 的時間比及端點。 程式輸出 72 meV gives ratio 6.877  74 meV gives ratio 7.255  76 meV gives ratio 7.654。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-013/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-013/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-024-46621-0>) 先看圖 1–4，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11258125/>) 對照署名、方法與圖說。按探針分開讀取峰位與背景。
- [3](<https://doi.org/10.1021/acs.jpcc.0c04807>) 追溯主文的背景文獻「Doping Evolution of the Local Electronic and Structural Properties of the Double Perovskite Ba2Na1–xCaxOsO6」。
- [4](<https://doi.org/10.1103/PhysRevMaterials.7.084409>) 追溯主文的背景文獻「Effects of charge doping on Mott insulator with strong spin-orbit coupling, Ba2Na1−xCaxOsO6」。

## 參考文獻

[1] Lorenzo Celiberti, Dario Fiore Mosca, Giuseppe Allodi, Leonid V Pourovskii 等. Spin-orbital Jahn-Teller bipolarons. 2024. Nature Communications 原始研究. https://doi.org/10.1038/s41467-024-46621-0
DOI: 10.1038/s41467-024-46621-0
查核範圍：查讀期刊全文的研究設計、圖 1–4與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。

[2] Lorenzo Celiberti, Dario Fiore Mosca, Giuseppe Allodi, Leonid V Pourovskii 等. 作者與機構署名 · Spin-orbital Jahn-Teller bipolarons. 2024. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC11258125/
DOI: 10.1038/s41467-024-46621-0
查核範圍：依 XML 作者標記對照機構編號。Dario Fiore Mosca 與 Leonid V. Pourovskii 列 CPHT、CNRS、École polytechnique、IP Paris。研究結合多校電子結構與局部磁性量測。

[3] Jagadesh Kopula Kesavan, Dario Fiore Mosca, Samuele Sanna, Francesco Borgatti 等. Doping Evolution of the Local Electronic and Structural Properties of the Double Perovskite Ba2Na1–xCaxOsO6. 2020. The Journal of Physical Chemistry C · 延伸文獻. https://doi.org/10.1021/acs.jpcc.0c04807
DOI: 10.1021/acs.jpcc.0c04807
查核範圍：由主文參考資料第 36 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Rong Cong, Erick Garcia, Paola C. Forino, Anna Tassetti 等. Effects of charge doping on Mott insulator with strong spin-orbit coupling, Ba2Na1−xCaxOsO6. 2023. Physical Review Materials · 延伸文獻. https://doi.org/10.1103/PhysRevMaterials.7.084409
DOI: 10.1103/PhysRevMaterials.7.084409
查核範圍：由主文參考資料第 39 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[5] Lorenzo Celiberti, Dario Fiore Mosca, Giuseppe Allodi, Leonid V Pourovskii 等. 作者存放的晶體結構檔. 頁面未標年份. 論文所列公開入口. https://phaidra.univie.ac.at/o:2045864
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。


---

# 關掉磁場後，怎麼判斷籠目超導體的橫向溫差來自時間反演對稱破缺？

Observation of anomalous thermal Hall effect in a Kagome superconductor

學門：P07, P04, X06
機構：巴黎理工學院聯盟（IP Paris）／École polytechnique
關係：Marcin Konczykowski 列 École polytechnique 所屬 Laboratoire des Solides Irradiés，並列 CEA、CNRS 與 IP Paris。

狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-05

## 研究問題

關掉磁場後，怎麼判斷籠目超導體的橫向溫差來自時間反演對稱破缺？

CsV₃Sb₅ 在超導轉變以下出現零外場異常熱霍爾訊號，相同裝置上的 2H-NbS₂ 對照沒有相應訊號。 先用正負磁場分別冷卻，再回到同一讀出場。兩次橫向訊號的半差會消去與訓練方向無關的縱向漏訊。被困磁通也能記住歷史，所以還要直接量殘磁，並與傳統超導體對照。

## 前沿意義

從訓練方向可逆的熱流推到手徵配對，途中必須量化渦旋、雜質和接點偏移各自能產生的訊號。

## 先備理論

- 熱傳導張量
- 時間反演對稱
- 散射理論

## 形式系統

```text
δκ_xy≈(∂κ_xy/∂B)₀ δB
```

- j 是熱流密度，κ 是熱導張量，x 沿熱流，y 橫向。
- ± 指訓練場方向，讀出時外場相同。

假設：
- 樣品側面漏熱可忽略。
- 線性近似只限制平滑背景，局部渦旋需另外估計。

將獨立量得的殘磁上限乘小場斜率，檢查普通場響應可解釋多少半差。

## 核心理論推導

### 1. 設定橫向絕熱邊界

```text
j=−κ∇T，j_y=0
```

穩態橫向溫度梯度會自行建立，抵銷非對角熱流。 [1](<https://doi.org/10.1126/sciadv.adu2973>)

成立條件：樣品側面漏熱可忽略。

### 2. 解出熱霍爾角

```text
r=∂yT/∂xT=−κ_yx/κ_yy
```

用溫差除以各自溫度計間距，再取比可消去熱流振幅。 [1](<https://doi.org/10.1126/sciadv.adu2973>)

成立條件：溫度梯度在測點間近似均勻。

### 3. 消除接點錯位

```text
r_obs,±=r_±+ε，r_odd=(r_obs,+−r_obs,−)/2
```

固定錯位 ε 同時進入兩次量測，相減後抵消。 [1](<https://doi.org/10.1126/sciadv.adu2973>)

成立條件：接點和溫度校準在兩次循環間穩定。

### 4. 恢復非對角導熱率

```text
κ_xy,odd=κ_yy r_odd
```

若非對角奇分量反對稱，可用縱向尺度換回帶單位的橫向導熱率。 [1](<https://doi.org/10.1126/sciadv.adu2973>)

成立條件：κ_yy 對訓練方向為偶，正負號依上述座標。

### 5. 以殘磁量測限制替代解釋

```text
δκ_xy≈(∂κ_xy/∂B)₀ δB
```

將獨立量得的殘磁上限乘小場斜率，檢查普通場響應可解釋多少半差。 [1](<https://doi.org/10.1126/sciadv.adu2973>)

成立條件：線性近似只限制平滑背景，局部渦旋需另外估計。

## 證據與結果

CsV₃Sb₅ 在超導轉變以下出現零外場異常熱霍爾訊號，相同裝置上的 2H-NbS₂ 對照沒有相應訊號。 [1](<https://doi.org/10.1126/sciadv.adu2973>)

證據閱讀範圍：full-text
限制：單看場歷史的奇對稱部分，仍可能混入同樣隨場反轉的系統誤差。

作者用微霍爾陣列檢查困磁，並發現訊號的量級與溫變更符合雜質參與的手徵散射解釋。 [1](<https://doi.org/10.1126/sciadv.adu2973>)

證據閱讀範圍：full-text
限制：這些比較仍容許多種微觀配對模型。

## 方法

- 設定橫向絕熱邊界
- 消除接點錯位
- 以殘磁量測限制替代解釋

## 未解問題

- 固定超導轉變溫度附近的散射率，熱霍爾峰值是否隨缺陷類型改變？（編輯延伸提案）[1](<https://doi.org/10.1126/sciadv.adu2973>)
- 不同接點間距取得的奇分量能否辨認手徵疇壁通過？（編輯延伸提案）[1](<https://doi.org/10.1126/sciadv.adu2973>)

## 重現研究設計：從局部核算到原文檢驗 · 異常熱霍爾效應

輸入：圖 2–5 的兩種訓練方向、殘磁掃描、微霍爾剖面與對照樣品。

1. 先以 Python 3 執行隨附的 check.py，核對本頁算例。以下為延伸實作設計。
2. 核對兩方向的讀出溫度和場值，將溫差換成梯度。
3. 逐溫度求奇偶分量並保留共用溫度計造成的協方差。
4. 以圖 3 小場斜率及圖 5 局部場建立背景區間。
5. 按 T/T_c 對齊兩種材料，測試改變擬合場窗後結論是否穩定。

基線：圖 2–5。CsV₃Sb₅ 在超導轉變以下出現零外場異常熱霍爾訊號，相同裝置上的 2H-NbS₂ 對照沒有相應訊號。

診斷：
- 以圖 3 小場斜率及圖 5 局部場建立背景區間。
- 按 T/T_c 對齊兩種材料，測試改變擬合場窗後結論是否穩定。

交付：
- 異常熱霍爾效應的參數、單位與輸入版本表
- 圖 2–5的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：以自訂梯度比檢驗半差及固定接點偏移抵消。 其餘研究流程尚待執行。
預期用途：以自訂梯度比檢驗半差及固定接點偏移抵消。 程式輸出 odd ratio 0.003, conductivity 0.012 W/(m K)。

## 已執行的數值核對

以自訂梯度比檢驗半差及固定接點偏移抵消。 程式輸出 odd ratio 0.003, conductivity 0.012 W/(m K)。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-014/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-014/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1126/sciadv.adu2973>) 先看圖 2–5，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12494027/>) 對照署名、方法與圖說。核對兩方向的讀出溫度和場值，將溫差換成梯度。
- [3](<https://doi.org/10.1103/PhysRevLett.124.157002>) 追溯主文的背景文獻「Impurity-Induced Anomalous Thermal Hall Effect in Chiral Superconductors」。
- [4](<https://doi.org/10.1103/PhysRevLett.125.247002>) 追溯主文的背景文獻「Cs V 3 Sb 5 : A Z 2 Topological Kagome Metal with a Superconducting Ground State」。

## 參考文獻

[1] Hiroki Yoshida, Hikaru Takeda, Jian Yan, Yui Kanemori 等. Observation of anomalous thermal Hall effect in a Kagome superconductor. 2025. Science Advances 原始研究. https://doi.org/10.1126/sciadv.adu2973
DOI: 10.1126/sciadv.adu2973
查核範圍：查讀期刊全文的研究設計、圖 2–5與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。

[2] Hiroki Yoshida, Hikaru Takeda, Jian Yan, Yui Kanemori 等. 作者與機構署名 · Observation of anomalous thermal Hall effect in a Kagome superconductor. 2025. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC12494027/
DOI: 10.1126/sciadv.adu2973
查核範圍：依 XML 作者標記對照機構編號。Marcin Konczykowski 列 École polytechnique 所屬 Laboratoire des Solides Irradiés，並列 CEA、CNRS 與 IP Paris。

[3] Vudtiwat Ngampruetikorn, J. A. Sauls. Impurity-Induced Anomalous Thermal Hall Effect in Chiral Superconductors. 2020. Physical Review Letters · 延伸文獻. https://doi.org/10.1103/PhysRevLett.124.157002
DOI: 10.1103/PhysRevLett.124.157002
查核範圍：由主文參考資料第 14 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Brenden R. Ortiz, Samuel M. L. Teicher, Yong Hu, Julia L. Zuo 等. Cs V 3 Sb 5 : A Z 2 Topological Kagome Metal with a Superconducting Ground State. 2020. Physical Review Letters · 延伸文獻. https://doi.org/10.1103/PhysRevLett.125.247002
DOI: 10.1103/PhysRevLett.125.247002
查核範圍：由主文參考資料第 19 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。


---

# 相機只有一張散斑影像，怎麼分辨不同顏色的波前斜率？

Single-shot hyperspectral wavefront imaging

學門：P03, M02, X01
機構：巴黎理工學院聯盟（IP Paris）／École polytechnique
關係：Nathalie Lebas、Dimitrios Papadopoulos 署名 LULI，隸屬 École polytechnique、IP Paris、CNRS、CEA 與 Sorbonne Université 等合作單位。

狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-05

## 研究問題

相機只有一張散斑影像，怎麼分辨不同顏色的波前斜率？

研究以多芯光纖在 Apollon 單脈衝量測中恢復多波長波前，並用稜鏡的差分偏折檢驗。 多芯光纖在不同波長產生可校準的散斑。小角度傾斜會局部平移圖樣。只要這些圖樣及其空間導數足夠獨立，就能從同一個視窗估計各色亮度和兩個方向的位移。

## 前沿意義

增加光譜通道會消耗同一視窗的自由度。可恢復的色散細節由校準矩陣的最弱奇異方向限制。

## 先備理論

- 傅立葉光學
- 反問題
- 最小平方法

## 形式系統

```text
∇²φ=∇·g，OPD=λφ/(2π)
```

- R_j 是第 j 色參考強度，a_j 是局部非負亮度，u_j 是二維位移。
- k_j=2π/λ_j，d_eff 為換回物平面後的有效傳播距離。

假設：
- 視窗內各色亮度和斜率近似常數。
- 有效遮罩若不連通，各區要獨立設定基準。

最小化 ∫‖∇φ−g‖² 的變分給出卜瓦松方程，指定背景相位可固定常數。

## 核心理論推導

### 1. 寫下局部影像模型

```text
I(r)=Σ_j a_j R_j(r−u_j)+η(r)
```

不同顏色的電場交叉項經曝光平均後消失，保留各色強度和。 [1](<https://doi.org/10.1038/s41467-025-66847-w>)

成立條件：視窗內各色亮度和斜率近似常數。

### 2. 將平移線性化

```text
R(r−u)≈R−u_x R_x−u_y R_y
```

每個波段形成三張模板，待估係數是 a、a u_x、a u_y。 [1](<https://doi.org/10.1038/s41467-025-66847-w>)

成立條件：位移相對散斑尺度足夠小，大位移需迭代重定位。

### 3. 檢查局部可識別性

```text
A=[R_j,−R_j,x,−R_j,y]ⱼ，rank(A)=3K
```

K 個波段至少需要 3K 個獨立像素約束。相近波長若圖樣相似，最小奇異值會趨近零。 [1](<https://doi.org/10.1038/s41467-025-66847-w>)

成立條件：此為無先驗線性模型的必要秩條件。

### 4. 從係數恢復相位梯度

```text
∇φ_j≈k_j u_j/d_eff
```

將位移係數除以亮度，利用近軸偏折角換成局部相位梯度。 [1](<https://doi.org/10.1038/s41467-025-66847-w>)

成立條件：先校正放大率，微弱通道不可直接除以接近零的強度。

### 5. 以積分重建光程差

```text
∇²φ=∇·g，OPD=λφ/(2π)
```

最小化 ∫‖∇φ−g‖² 的變分給出卜瓦松方程，指定背景相位可固定常數。 [1](<https://doi.org/10.1038/s41467-025-66847-w>)

成立條件：有效遮罩若不連通，各區要獨立設定基準。

## 證據與結果

研究以多芯光纖在 Apollon 單脈衝量測中恢復多波長波前，並用稜鏡的差分偏折檢驗。 [1](<https://doi.org/10.1038/s41467-025-66847-w>)

證據閱讀範圍：full-text
限制：波前斜率僅約束相對空間相位，每個波段仍有未知常數。

作者在約 5.2 μm 聚甲基丙烯酸甲酯微球上同時重建三波段的光程差。 [1](<https://doi.org/10.1038/s41467-025-66847-w>)

證據閱讀範圍：full-text
限制：顯微資料與雷射單脈衝展示使用不同光學條件。

## 方法

- 寫下局部影像模型
- 檢查局部可識別性
- 以積分重建光程差

## 未解問題

- 能否用已知材料的色散光滑性，在低光量減少模板共線性的影響？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-025-66847-w>)
- 如何用相位梯度的旋度辨認光纖受熱造成的校準漂移？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-025-66847-w>)

## 重現研究設計：從局部核算到原文檢驗 · 高光譜波前

輸入：Zenodo 17523847 的顯微量測與演算法，核對圖 4 微球剖面。

1. 先以 Python 3 執行隨附的 check.py，核對本頁算例。以下為延伸實作設計。
2. 讀出三波段參考圖與倍率，重建校準矩陣。
3. 逐視窗保存奇異值譜，分別做無截斷和截斷反演。
4. 比較單次與逐色量測的微球中心光程差。
5. 改變視窗寬度，繪製偏差、噪聲和可辨細節的折衷曲線。

基線：圖 1–4。研究以多芯光纖在 Apollon 單脈衝量測中恢復多波長波前，並用稜鏡的差分偏折檢驗。

診斷：
- 比較單次與逐色量測的微球中心光程差。
- 改變視窗寬度，繪製偏差、噪聲和可辨細節的折衷曲線。

交付：
- 高光譜波前的參數、單位與輸入版本表
- 圖 1–4的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：以兩個自訂模板相關係數核對條件數對光譜重疊的敏感度。 其餘研究流程尚待執行。
預期用途：以兩個自訂模板相關係數核對條件數對光譜重疊的敏感度。 程式輸出 correlation 0.5, condition 1.7321  correlation 0.98, condition 9.9499。

## 已執行的數值核對

以兩個自訂模板相關係數核對條件數對光譜重疊的敏感度。 程式輸出 correlation 0.5, condition 1.7321  correlation 0.98, condition 9.9499。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-015/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-015/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-025-66847-w>) 先看圖 1–4，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12774951/>) 對照署名、方法與圖說。讀出三波段參考圖與倍率，重建校準矩陣。
- [3](<https://doi.org/10.1364/OE.21.006584>) 追溯主文的背景文獻「All-fiber spectrometer based on speckle pattern reconstruction」。
- [4](<https://doi.org/10.1364/OL.42.001820>) 追溯主文的背景文獻「Speckle-based hyperspectral imaging combining multiple scattering and compressive sensing in nanowire mats」。

## 參考文獻

[1] Baptiste Blochet, Nathalie Lebas, Pascal Berto, Dimitrios Papadopoulos 等. Single-shot hyperspectral wavefront imaging. 2025. Nature Communications 原始研究. https://doi.org/10.1038/s41467-025-66847-w
DOI: 10.1038/s41467-025-66847-w
查核範圍：查讀期刊全文的研究設計、圖 1–4與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。

[2] Baptiste Blochet, Nathalie Lebas, Pascal Berto, Dimitrios Papadopoulos 等. 作者與機構署名 · Single-shot hyperspectral wavefront imaging. 2025. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC12774951/
DOI: 10.1038/s41467-025-66847-w
查核範圍：依 XML 作者標記對照機構編號。Nathalie Lebas、Dimitrios Papadopoulos 署名 LULI，隸屬 École polytechnique、IP Paris、CNRS、CEA 與 Sorbonne Université 等合作單位。

[3] Brandon Redding, Sebastien M. Popoff, Hui Cao. All-fiber spectrometer based on speckle pattern reconstruction. 2013. Optics Express · 延伸文獻. https://doi.org/10.1364/OE.21.006584
DOI: 10.1364/OE.21.006584
查核範圍：由主文參考資料第 30 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Rebecca French, Sylvain Gigan, Otto L. Muskens. Speckle-based hyperspectral imaging combining multiple scattering and compressive sensing in nanowire mats. 2017. Optics Letters · 延伸文獻. https://doi.org/10.1364/OL.42.001820
DOI: 10.1364/OL.42.001820
查核範圍：由主文參考資料第 31 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[5] Baptiste Blochet, Nathalie Lebas, Pascal Berto, Dimitrios Papadopoulos 等. 顯微色散量測與後處理程式. 頁面未標年份. 論文所列公開入口. https://doi.org/10.5281/zenodo.17523847
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。


---

# 反鐵磁體的淨磁矩很小，為什麼微波驅動仍會產生直流共振峰？

Spin-torque–driven antiferromagnetic resonance

學門：P07, P02, X06
機構：巴黎理工學院聯盟（IP Paris）／École polytechnique
關係：Tingwen Guo 列巴黎理工的 LSI，與 CEA、CNRS 等共同署名。

狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-05

## 研究問題

反鐵磁體的淨磁矩很小，為什麼微波驅動仍會產生直流共振峰？

YIG／α-Fe₂O₃／Pt 三層在室溫出現自旋力矩驅動的共振證據。磁阻角度依賴與 YIG／Pt 雙層呈相反符號。 交變電流驅動兩個磁性子晶格的相對方向振盪。這會調變白金層讀到的電阻。電流和電阻含有同頻成分，乘積在一個週期後保留依賴相位的直流項。

## 前沿意義

整流、自旋泵浦與熱背景可產生相似峰形。角度、層厚和對照樣品共同決定哪些力矩能被識別。

## 先備理論

- 自旋霍爾效應
- 線性響應
- 相敏偵測

## 形式系統

```text
V_mix∝−ΔR sin(2φ)δφ cosψ
```

- m_A、m_B 是等長子晶格磁化，n 指交錯序，m 指淨分量。
- φ 為平衡方向，δφ 為小振幅，ψ 為電流與磁阻的相位差。

假設：
- 採半差正規化，與使用全差時差一常數。
- 不同樣品比較前要核對驅動振幅和相位。

若整流項單獨主導，改變磁阻符號會反轉混頻符號，且一階角靈敏度在主軸為零。

## 核心理論推導

### 1. 改用交錯磁序

```text
n=(m_A−m_B)/2，m=(m_A+m_B)/2，n·m=0
```

兩子晶格等長使內積消失，即使 m 很小，n 仍能顯著改變方向。 [1](<https://doi.org/10.1126/sciadv.adk7935>)

成立條件：採半差正規化，與使用全差時差一常數。

### 2. 把磁序映成電阻

```text
R(φ)=R₀+ΔR cos²φ，R′=−ΔR sin2φ
```

偶於磁序反轉的磁阻仍可對偏壓角附近的微小轉角有線性靈敏度。 [1](<https://doi.org/10.1126/sciadv.adk7935>)

成立條件：角度零點已指定，ΔR 容許帶符號。

### 3. 混頻並做時間平均

```text
V_dc=I₀ R′ δφ cosψ/2
```

cosωt 與 cos(ωt+ψ) 的乘積含一個常數和一個二倍頻項，後者在整週期平均消失。 [1](<https://doi.org/10.1126/sciadv.adk7935>)

成立條件：電流與電阻採峰值，保留線性小角項。

### 4. 把磁場線形投影成兩部分

```text
V(H)=S/(1+h²)+A h/(1+h²)+B，h=(H−H_r)/w
```

單極點響應的吸收與色散分量分別對共振場為偶與奇。 [1](<https://doi.org/10.1126/sciadv.adk7935>)

成立條件：假定單一孤立共振，w 為半高半寬。

### 5. 用角度零點限制機制

```text
V_mix∝−ΔR sin(2φ)δφ cosψ
```

若整流項單獨主導，改變磁阻符號會反轉混頻符號，且一階角靈敏度在主軸為零。 [1](<https://doi.org/10.1126/sciadv.adk7935>)

成立條件：不同樣品比較前要核對驅動振幅和相位。

## 證據與結果

YIG／α-Fe₂O₃／Pt 三層在室溫出現自旋力矩驅動的共振證據。磁阻角度依賴與 YIG／Pt 雙層呈相反符號。 [1](<https://doi.org/10.1126/sciadv.adk7935>)

證據閱讀範圍：full-text
限制：YIG 和赤鐵礦的磁序有耦合，單一峰無法獨立分離兩層。

作者比較 5 至 20 nm 的赤鐵礦厚度，微磁模擬顯示 Néel 向量和傾斜磁矩皆作橢圓運動。 [1](<https://doi.org/10.1126/sciadv.adk7935>)

證據閱讀範圍：full-text
限制：軌跡形狀來自模擬，電壓量到的是投影。

## 方法

- 改用交錯磁序
- 混頻並做時間平均
- 用角度零點限制機制

## 未解問題

- 若同時量得射頻相位，整流與泵浦的振幅退化會縮小多少？（編輯延伸提案）[1](<https://doi.org/10.1126/sciadv.adk7935>)
- 改變兩層界面交換耦合時，角度零點和共振線寬能否共同追蹤磁序鎖定？（編輯延伸提案）[1](<https://doi.org/10.1126/sciadv.adk7935>)

## 重現研究設計：從局部核算到原文檢驗 · 反鐵磁共振

輸入：圖 2 的 4 GHz 電壓掃描、圖 3 厚度序列及補充資料。

1. 先以 Python 3 執行隨附的 check.py，核對本頁算例。以下為延伸實作設計。
2. 固定角度慣例，分別擬合三層與雙層磁阻。
3. 共同估計共振場、線寬、奇偶線形與背景。
4. 在主軸檢查殘餘電壓，測試額外泵浦項。
5. 改變背景階數，追蹤 S/A 對層厚的信賴區間。

基線：圖 2–4。YIG／α-Fe₂O₃／Pt 三層在室溫出現自旋力矩驅動的共振證據。磁阻角度依賴與 YIG／Pt 雙層呈相反符號。

診斷：
- 在主軸檢查殘餘電壓，測試額外泵浦項。
- 改變背景階數，追蹤 S/A 對層厚的信賴區間。

交付：
- 反鐵磁共振的參數、單位與輸入版本表
- 圖 2–4的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：對自訂正弦訊號做一週期離散平均並與解析混頻式比對。 其餘研究流程尚待執行。
預期用途：對自訂正弦訊號做一週期離散平均並與解析混頻式比對。 程式輸出 50.00 microvolt。

## 已執行的數值核對

對自訂正弦訊號做一週期離散平均並與解析混頻式比對。 程式輸出 50.00 microvolt。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-016/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-016/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1126/sciadv.adk7935>) 先看圖 2–4，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10786412/>) 對照署名、方法與圖說。固定角度慣例，分別擬合三層與雙層磁阻。
- [3](<https://doi.org/10.1126/science.aaz4247>) 追溯主文的背景文獻「Subterahertz spin pumping from an insulating antiferromagnet」。
- [4](<https://doi.org/10.1103/PhysRevLett.127.117202>) 追溯主文的背景文獻「Spin Pumping of an Easy-Plane Antiferromagnet Enhanced by Dzyaloshinskii–Moriya Interaction」。

## 參考文獻

[1] Yongjian Zhou, Tingwen Guo, Lei Han, Liyang Liao 等. Spin-torque–driven antiferromagnetic resonance. 2024. Science Advances 原始研究. https://doi.org/10.1126/sciadv.adk7935
DOI: 10.1126/sciadv.adk7935
查核範圍：查讀期刊全文的研究設計、圖 2–4與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。

[2] Yongjian Zhou, Tingwen Guo, Lei Han, Liyang Liao 等. 作者與機構署名 · Spin-torque–driven antiferromagnetic resonance. 2024. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC10786412/
DOI: 10.1126/sciadv.adk7935
查核範圍：依 XML 作者標記對照機構編號。Tingwen Guo 列巴黎理工的 LSI，與 CEA、CNRS 等共同署名。

[3] Priyanka Vaidya, Sophie A. Morley, Johan van Tol, Yan Liu 等. Subterahertz spin pumping from an insulating antiferromagnet. 2020. Science · 延伸文獻. https://doi.org/10.1126/science.aaz4247
DOI: 10.1126/science.aaz4247
查核範圍：由主文參考資料第 4 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Hailong Wang, Yuxuan Xiao, Mingda Guo, Eric Lee-Wong 等. Spin Pumping of an Easy-Plane Antiferromagnet Enhanced by Dzyaloshinskii–Moriya Interaction. 2021. Physical Review Letters · 延伸文獻. https://doi.org/10.1103/PhysRevLett.127.117202
DOI: 10.1103/PhysRevLett.127.117202
查核範圍：由主文參考資料第 11 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。


---

# 兩片拍翼能鎖定間距，為什麼排成長隊反而會撞在一起？

Flow interactions lead to self-organized flight formations disrupted by self-amplifying waves

學門：M07, P01, X03
機構：巴黎理工學院聯盟（IP Paris）／École polytechnique
關係：Sophie Ramananarivo 署名 École polytechnique、IP Paris 的流體力學實驗室 LadHyX。

狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-05

## 研究問題

兩片拍翼能鎖定間距，為什麼排成長隊反而會撞在一起？

機械拍翼會形成偏好的跟隨距離。較長隊列中，位置擾動向後放大，可能造成碰撞。 單個跟隨者偏離平衡時受回復力，但它也把上游振動當成外力。若每一節都在相近頻率共振，小擾動沿隊列逐級放大。改變個體參數可讓共振頻帶錯開。

## 前沿意義

要連接短程有序和長程失穩，必須同時測量自由衰減及沿隊列傳遞的增益。

## 先備理論

- 受迫振盪
- 線性穩定性
- 延遲微分方程

## 形式系統

```text
ln(A_N/A₁)=Σ_{n=2}^N ln abs(H_n)
```

- x_n 是相對平衡位置的位移，m、γ、k 分別是質量、阻尼和局部回復剛度。
- τ 是尾流傳播時間，ω 是擾動角頻率。

假設：
- 線性化只涵蓋同一鎖定間距。
- 開放鏈且尚未碰撞，環形鏈還需閉合相位條件。

同頻增益逐段相乘，因此幾何平均增益決定長鏈的空間成長。

## 核心理論推導

### 1. 從受力曲線取切線

```text
k=−∂F/∂x>0
```

平衡點附近向前偏移若引起向後的力，局部相對位置具有回復性。 [1](<https://doi.org/10.1038/s41467-024-47525-9>)

成立條件：線性化只涵蓋同一鎖定間距。

### 2. 引入上游記憶

```text
m ẍ_n+γ ẋ_n+k x_n=k x_(n−1)(t−τ)
```

把上游的延遲位置視為移動平衡點。固定上游時，正阻尼令擾動衰減。 [1](<https://doi.org/10.1038/s41467-024-47525-9>)

成立條件：只留最近上游，忽略反向作用。

### 3. 求單節傳遞函數

```text
H(ω)=k exp(−iωτ)/(k−mω²+iγω)
```

代入複指數解，純延遲改變相位，振幅由慣性、阻尼和剛度決定。 [1](<https://doi.org/10.1038/s41467-024-47525-9>)

成立條件：穩態簡諧驅動，τ 固定。

### 4. 找出空間放大頻帶

```text
abs(H)>1 ⇔ 0<ω²<2k/m−(γ/m)²
```

展開分母平方與 k² 比較。阻尼太大時此區間為空。 [1](<https://doi.org/10.1038/s41467-024-47525-9>)

成立條件：m、γ、k 均為正。

### 5. 串接不同個體

```text
ln(A_N/A₁)=Σ_{n=2}^N ln abs(H_n)
```

同頻增益逐段相乘，因此幾何平均增益決定長鏈的空間成長。 [1](<https://doi.org/10.1038/s41467-024-47525-9>)

成立條件：開放鏈且尚未碰撞，環形鏈還需閉合相位條件。

## 證據與結果

機械拍翼會形成偏好的跟隨距離。較長隊列中，位置擾動向後放大，可能造成碰撞。 [1](<https://doi.org/10.1038/s41467-024-47525-9>)

證據閱讀範圍：full-text
限制：裝置限制運動方向，真實動物另有感知與回饋。

實驗約束的尾流模型以共振級聯解釋放大，並顯示個體差異可用位置無序換取穩定。 [1](<https://doi.org/10.1038/s41467-024-47525-9>)

證據閱讀範圍：full-text
限制：下列單向線性模型只描述小擾動，原文亦處理環形邊界和非線性尾流。

## 方法

- 從受力曲線取切線
- 求單節傳遞函數
- 串接不同個體

## 未解問題

- 尾流傳播時間若隨距離改變，閉合環的最低失穩模態如何移動？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-024-47525-9>)
- 固定平均推力，何種個體差異分布能降低最大放大率而維持平均間距？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-024-47525-9>)

## 重現研究設計：從局部核算到原文檢驗 · 編隊尾流

輸入：論文隨附 Source Data 的力距曲線和位置軌跡。作者完整程式須另索取。

1. 先以 Python 3 執行隨附的 check.py，核對本頁算例。以下為延伸實作設計。
2. 用各穩定間距附近斜率估 k，從自由衰減估 γ/m。
3. 將相鄰位移做交叉頻譜，保留相干性高的頻帶。
4. 比較實測與單向模型的逐節增益和相位差。
5. 加入環形閉合條件後，檢查首個碰撞位置對失諧量的敏感度。

基線：圖 2–5。機械拍翼會形成偏好的跟隨距離。較長隊列中，位置擾動向後放大，可能造成碰撞。

診斷：
- 比較實測與單向模型的逐節增益和相位差。
- 加入環形閉合條件後，檢查首個碰撞位置對失諧量的敏感度。

交付：
- 編隊尾流的參數、單位與輸入版本表
- 圖 2–5的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：比較自訂六片鏈的解析乘積與複數傳遞，驗證純延遲只改變單節相位。 其餘研究流程尚待執行。
預期用途：比較自訂六片鏈的解析乘積與複數傳遞，驗證純延遲只改變單節相位。 程式輸出 sixth / first = 2.48832。

## 已執行的數值核對

比較自訂六片鏈的解析乘積與複數傳遞，驗證純延遲只改變單節相位。 程式輸出 sixth / first = 2.48832。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-017/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-017/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-024-47525-9>) 先看圖 2–5，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11043384/>) 對照署名、方法與圖說。用各穩定間距附近斜率估 k，從自由衰減估 γ/m。
- [3](<https://doi.org/10.1073/pnas.1816098116>) 追溯主文的背景文獻「Flow interactions between uncoordinated flapping swimmers give rise to group cohesion」。
- [4](<https://doi.org/10.1017/jfm.2021.43>) 追溯主文的背景文獻「Collective locomotion of two-dimensional lattices of flapping plates. Part 2. Lattice flows and propulsive efficiency」。

## 參考文獻

[1] Joel W Newbolt, Nickolas Lewis, Mathilde Bleu, Jiajie Wu 等. Flow interactions lead to self-organized flight formations disrupted by self-amplifying waves. 2024. Nature Communications 原始研究. https://doi.org/10.1038/s41467-024-47525-9
DOI: 10.1038/s41467-024-47525-9
查核範圍：查讀期刊全文的研究設計、圖 2–5與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。

[2] Joel W Newbolt, Nickolas Lewis, Mathilde Bleu, Jiajie Wu 等. 作者與機構署名 · Flow interactions lead to self-organized flight formations disrupted by self-amplifying waves. 2024. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC11043384/
DOI: 10.1038/s41467-024-47525-9
查核範圍：依 XML 作者標記對照機構編號。Sophie Ramananarivo 署名 École polytechnique、IP Paris 的流體力學實驗室 LadHyX。

[3] Joel W. Newbolt, Jun Zhang, Leif Ristroph. Flow interactions between uncoordinated flapping swimmers give rise to group cohesion. 2019. Proceedings of the National Academy of Sciences · 延伸文獻. https://doi.org/10.1073/pnas.1816098116
DOI: 10.1073/pnas.1816098116
查核範圍：由主文參考資料第 33 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Silas Alben. Collective locomotion of two-dimensional lattices of flapping plates. Part 2. Lattice flows and propulsive efficiency. 2021. Journal of Fluid Mechanics · 延伸文獻. https://doi.org/10.1017/jfm.2021.43
DOI: 10.1017/jfm.2021.43
查核範圍：由主文參考資料第 36 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。


---

# 里德堡鏈裡少了一條譜線，怎麼區分能級缺失與奇偶選擇定則？

Observation of conformal field theory spectra in a quantum simulator

學門：P05, P04, X05
機構：慕尼黑工業大學（TUM）
關係：Michael Knap 列 TUM 自然科學學院物理系。這是與里德堡原子實驗團隊合作的研究。
機構 ni2026-083：Michael Knap 列 TUM 自然科學學院物理系。這是與里德堡原子實驗團隊合作的研究。 [1](<https://doi.org/10.1038/s41586-026-10904-x>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13538145/>)
狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-05

## 研究問題

里德堡鏈裡少了一條譜線，怎麼區分能級缺失與奇偶選擇定則？

臨界伊辛鏈的偶反射譜符合 2、4、6、8 的比例，局部反對稱驅動另揭示 3、5、7 的奇反射序列。 把調制圖樣從反射對稱換成反對稱。若原先看不見的峰只在後者出現，就能確認它屬於另一個對稱扇區。再看能隙比隨鏈長和邊界條件的變化，才能辨識臨界場論。

## 前沿意義

伊辛與三臨界伊辛的某些邊界條件都給出相同的第一個比值，辨識普適類需要多個峰及可控邊界。

## 先備理論

- 有限尺寸標度
- 反射對稱
- 時變微擾

## 形式系統

```text
ω_odd,1/ω_even,1→3/2，ω_even,2/ω_even,1→2
```

- R 為空間反射，O 為調制算符，p_n 和 p_O 是反射號。
- L 是有效鏈長，v 為臨界速度，x_n 為相應邊界譜的尺度維度。

假設：
- 初態接近基態，有限脈衝使峰展寬。
- 適用於文中相應伊辛開鏈邊界譜。

若兩組譜各以自己的首峰歸一，會丟掉奇偶扇區之間可檢驗的相對位置。

## 核心理論推導

### 1. 寫出調制光譜的權重

```text
I(ω)∝Σ_n abs(⟨n｜O｜0⟩)² δ(ℏω−E_n+E₀)
```

弱正弦驅動下，費米黃金律把可見峰和矩陣元相連。 [1](<https://doi.org/10.1038/s41586-026-10904-x>)

成立條件：初態接近基態，有限脈衝使峰展寬。

### 2. 把反射插入矩陣元

```text
M_n=p_n p_O p₀ M_n
```

利用 R²=1 與反射本徵態，若三個符號相乘為負，矩陣元只能為零。 [1](<https://doi.org/10.1038/s41586-026-10904-x>)

成立條件：哈密頓量與邊界保持反射對稱。

### 3. 對開鏈做尺度變換

```text
E_n−E₀≈πℏv(x_n−x₀)/L
```

臨界動力指數為一，長度決定低能間距。開邊界的算符內容決定允許的 x_n。 [1](<https://doi.org/10.1038/s41586-026-10904-x>)

成立條件：位於共形固定點附近，省略次領先尺寸修正。

### 4. 用比值消去速度與長度

```text
r_n=(E_n−E₀)/(E₁−E₀)≈(x_n−x₀)/(x₁−x₀)
```

以同一邊界和同一調制扇區的第一個可見能隙歸一化。 [1](<https://doi.org/10.1038/s41586-026-10904-x>)

成立條件：分母需為非零能隙，同一資料組共用速度。

### 5. 合併兩個扇區前先統一尺度

```text
ω_odd,1/ω_even,1→3/2，ω_even,2/ω_even,1→2
```

若兩組譜各以自己的首峰歸一，會丟掉奇偶扇區之間可檢驗的相對位置。 [1](<https://doi.org/10.1038/s41586-026-10904-x>)

成立條件：適用於文中相應伊辛開鏈邊界譜。

## 證據與結果

臨界伊辛鏈的偶反射譜符合 2、4、6、8 的比例，局部反對稱驅動另揭示 3、5、7 的奇反射序列。 [1](<https://doi.org/10.1038/s41586-026-10904-x>)

證據閱讀範圍：full-text
限制：這些整數描述可見低能躍遷，某些後裔的簡併仍可能無法分辨。

團隊改變鏈端條件，在三臨界伊辛附近觀察到不同低能比值。自由邊界預期第二與第一可見能隙比 4/3，固定邊界可為 2。 [1](<https://doi.org/10.1038/s41586-026-10904-x>)

證據閱讀範圍：full-text
限制：有限尺寸、失諧與次近鄰耦合會改變實測比值。

## 方法

- 寫出調制光譜的權重
- 對開鏈做尺度變換
- 合併兩個扇區前先統一尺度

## 未解問題

- 邊界失諧隨 L 縮放時，能否從跨界譜擬合邊界算符的標度指數？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-026-10904-x>)
- 若施加已知微弱反射破缺，原禁戒峰的積分強度何時偏離擾動振幅的平方律？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-026-10904-x>)

## 重現研究設計：從局部核算到原文檢驗 · 共形場論

輸入：圖 1–5 的峰位、鏈長、調制圖樣及邊界失諧。原始數據與程式須向作者索取。

1. 先以 Python 3 執行隨附的 check.py，核對本頁算例。以下為延伸實作設計。
2. 將同一鏈長的奇偶峰分開擬合，保存峰位共變異。
3. 按相同偶首峰歸一，以共同分母的自助抽樣估誤差。
4. 繪製 Lω 對 1/L，檢查長鏈外推是否穩定。
5. 對自由與固定邊界各比較前三條可見峰及選擇定則。

基線：圖 1–5 與表 1。臨界伊辛鏈的偶反射譜符合 2、4、6、8 的比例，局部反對稱驅動另揭示 3、5、7 的奇反射序列。

診斷：
- 繪製 Lω 對 1/L，檢查長鏈外推是否穩定。
- 對自由與固定邊界各比較前三條可見峰及選擇定則。

交付：
- 共形場論的參數、單位與輸入版本表
- 圖 1–5 與表 1的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：從原文兩組伊辛理論譜計算共同尺度下的比值，並比較自由三臨界邊界。 其餘研究流程尚待執行。
預期用途：從原文兩組伊辛理論譜計算共同尺度下的比值，並比較自由三臨界邊界。 程式輸出 even [1.0, 2.0, 3.0, 4.0] odd [1.5, 2.5, 3.5] free TCI 4/3。

## 已執行的數值核對

從原文兩組伊辛理論譜計算共同尺度下的比值，並比較自由三臨界邊界。 程式輸出 even [1.0, 2.0, 3.0, 4.0] odd [1.5, 2.5, 3.5] free TCI 4/3。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-018/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-018/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41586-026-10904-x>) 先看圖 1–5 與表 1，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13538145/>) 對照署名、方法與圖說。將同一鏈長的奇偶峰分開擬合，保存峰位共變異。
- [3](<https://doi.org/10.1038/s41586-019-1070-1>) 追溯主文的背景文獻「Quantum Kibble–Zurek mechanism and critical dynamics on a programmable Rydberg simulator」。
- [4](<https://doi.org/10.1103/PhysRevLett.133.223401>) 追溯主文的背景文獻「Uncovering Emergent Spacetime Supersymmetry with Rydberg Atom Arrays」。

## 參考文獻

[1] Xiangkai Sun, Yuan Le, Stephen Naus, Richard Bing-Shiun Tsai 等. Observation of conformal field theory spectra in a quantum simulator. 2026. Nature 原始研究. https://doi.org/10.1038/s41586-026-10904-x
DOI: 10.1038/s41586-026-10904-x
查核範圍：查讀期刊全文的研究設計、圖 1–5 與表 1與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。

[2] Xiangkai Sun, Yuan Le, Stephen Naus, Richard Bing-Shiun Tsai 等. 作者與機構署名 · Observation of conformal field theory spectra in a quantum simulator. 2026. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC13538145/
DOI: 10.1038/s41586-026-10904-x
查核範圍：依 XML 作者標記對照機構編號。Michael Knap 列 TUM 自然科學學院物理系。這是與里德堡原子實驗團隊合作的研究。

[3] Alexander Keesling, Ahmed Omran, Harry Levine, Hannes Bernien 等. Quantum Kibble–Zurek mechanism and critical dynamics on a programmable Rydberg simulator. 2019. Nature · 延伸文獻. https://doi.org/10.1038/s41586-019-1070-1
DOI: 10.1038/s41586-019-1070-1
查核範圍：由主文參考資料第 31 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Chengshu Li, Shang Liu, Hanteng Wang, Wenjun Zhang 等. Uncovering Emergent Spacetime Supersymmetry with Rydberg Atom Arrays. 2024. Physical Review Letters · 延伸文獻. https://doi.org/10.1103/PhysRevLett.133.223401
DOI: 10.1103/PhysRevLett.133.223401
查核範圍：由主文參考資料第 66 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。


---

# 量子錯誤更正何時能把一個大矩陣拆成許多小問題，同時保住邏輯資訊？

Localized statistics decoding for quantum low-density parity-check codes

學門：X05, M02, M08
機構：慕尼黑工業大學（TUM）
關係：Lucas Berent 與 Robert Wille 的署名包含 TUM。論文由多機構量子錯誤更正研究者共同完成。
機構 ni2026-083：Lucas Berent 與 Robert Wille 的署名包含 TUM。論文由多機構量子錯誤更正研究者共同完成。 [1](<https://doi.org/10.1038/s41467-025-63214-7>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12405505/>)
狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-05

## 研究問題

量子錯誤更正何時能把一個大矩陣拆成許多小問題，同時保住邏輯資訊？

局部統計解碼依可靠度擴張群集，在新增欄位時更新消去分解。作者對多種量子低密度同位檢查碼做數值比較。 若候選錯誤只碰到互不重疊的檢查集合，就能分區求解。局部方程有解只保證重建了量測症候。還要檢查修正後的殘餘算符是否等價於穩定子，才能判定邏輯資訊保留。

## 前沿意義

低錯誤率時，多數群集很小。平行系統的尾端延遲卻可能由少數必須合併的大群集決定。

## 先備理論

- 二元線性代數
- 穩定子碼
- 信念傳播

## 形式系統

```text
H(e+ê)=0，成功 ⇔ e+ê∈S
```

- H 是二元檢查矩陣，e 為錯誤向量，s 為症候。
- C 為候選錯誤欄集合，S 為對應穩定子所張成的二元子空間。

假設：
- 以 CSS 碼的一個通道為例，H 與錯誤模型配對。
- 模擬內知道注入錯誤，且未把量測錯誤混入碼空間。

兩個同症候向量相差核空間元素。若差落在非平凡邏輯陪集，所有檢查通過仍會有邏輯錯誤。

## 核心理論推導

### 1. 把單一錯誤通道寫成線性系統

```text
He=s mod 2
```

每一列計數會翻轉該檢查的錯誤，兩次翻轉互相抵銷。 [1](<https://doi.org/10.1038/s41467-025-63214-7>)

成立條件：以 CSS 碼的一個通道為例，H 與錯誤模型配對。

### 2. 限制候選支撐

```text
H_C e_C=s_C
```

依訊息傳播給的排序加入欄位，連同這些欄所觸及的全部檢查列一起處理。 [1](<https://doi.org/10.1038/s41467-025-63214-7>)

成立條件：若兩群共享檢查列，需合併或處理邊界相依性。

### 3. 用增廣秩判定可解

```text
rank(H_C)=rank([H_C,s_C])
```

右端已在欄空間內時，即使未知數多於秩也至少有一個解。重用舊樞軸即可更新判定。 [1](<https://doi.org/10.1038/s41467-025-63214-7>)

成立條件：消去須在 GF(2) 進行，普通實數秩可能不同。

### 4. 估算局部化的計算收益

```text
W≈Σ_i k_i³，T_parallel≈max_i k_i³
```

以同量級方陣的密集消去作成本模型，平行延遲由最大塊控制。 [1](<https://doi.org/10.1038/s41467-025-63214-7>)

成立條件：教學上忽略成長、合併、通訊和稀疏性，並假設工作單元充足。

### 5. 檢查邏輯等價類

```text
H(e+ê)=0，成功 ⇔ e+ê∈S
```

兩個同症候向量相差核空間元素。若差落在非平凡邏輯陪集，所有檢查通過仍會有邏輯錯誤。 [1](<https://doi.org/10.1038/s41467-025-63214-7>)

成立條件：模擬內知道注入錯誤，且未把量測錯誤混入碼空間。

## 證據與結果

局部統計解碼依可靠度擴張群集，在新增欄位時更新消去分解。作者對多種量子低密度同位檢查碼做數值比較。 [1](<https://doi.org/10.1038/s41467-025-63214-7>)

證據閱讀範圍：full-text
限制：實際延遲還取決於記憶體、通訊和硬體排程。

圖 3 追蹤 [[144,12,12]] 雙變量自行車碼的群集大小，閾值以下的模擬支持以小區域平行求解。 [1](<https://doi.org/10.1038/s41467-025-63214-7>)

證據閱讀範圍：full-text
限制：接近閾值的合併事件會削弱平行化效益。

## 方法

- 把單一錯誤通道寫成線性系統
- 用增廣秩判定可解
- 檢查邏輯等價類

## 未解問題

- 若物理錯誤有空間相關，最大群集尾部分布是否先於平均邏輯錯誤率改變？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-025-63214-7>)
- 固定延遲預算時，何時值得把超大群集轉給全域解碼器？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-025-63214-7>)

## 重現研究設計：從局部核算到原文檢驗 · 局部統計解碼

輸入：文中 LDPC 程式庫、雙變量自行車碼矩陣、圖 3 與圖 6 的電路噪聲設定。

1. 先以 Python 3 執行隨附的 check.py，核對本頁算例。以下為延伸實作設計。
2. 固定碼、噪聲種子與症候輪數，建立共同測試集。
3. 比較信念傳播搭配局部消去及全域排序解碼。
4. 分開記錄方程失敗率、邏輯失敗率及其二項區間。
5. 畫出最大群集和執行時間的第 99 百分位，另報通訊成本。

基線：圖 1–6。局部統計解碼依可靠度擴張群集，在新增欄位時更新消去分解。作者對多種量子低密度同位檢查碼做數值比較。

診斷：
- 分開記錄方程失敗率、邏輯失敗率及其二項區間。
- 畫出最大群集和執行時間的第 99 百分位，另報通訊成本。

交付：
- 局部統計解碼的參數、單位與輸入版本表
- 圖 1–6的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：枚舉三位重複碼全部錯誤，檢驗同症候的兩個邏輯解。這是二元通道教學例。 其餘研究流程尚待執行。
預期用途：枚舉三位重複碼全部錯誤，檢驗同症候的兩個邏輯解。這是二元通道教學例。 程式輸出 syndrome 10 [(0, 1, 1), (1, 0, 0)]。

## 已執行的數值核對

枚舉三位重複碼全部錯誤，檢驗同症候的兩個邏輯解。這是二元通道教學例。 程式輸出 syndrome 10 [(0, 1, 1), (1, 0, 0)]。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-019/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-019/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-025-63214-7>) 先看圖 1–6，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12405505/>) 對照署名、方法與圖說。固定碼、噪聲種子與症候輪數，建立共同測試集。
- [3](<https://doi.org/10.1038/s41586-024-07107-7>) 追溯主文的背景文獻「High-threshold and low-overhead fault-tolerant quantum memory」。
- [4](<https://doi.org/10.1038/s41467-023-42482-1>) 追溯主文的背景文獻「Parallel window decoding enables scalable fault tolerant quantum computation」。

## 參考文獻

[1] Timo Hillmann, Lucas Berent, Armanda O. Quintavalle, Jens Eisert 等. Localized statistics decoding for quantum low-density parity-check codes. 2025. Nature Communications 原始研究. https://doi.org/10.1038/s41467-025-63214-7
DOI: 10.1038/s41467-025-63214-7
查核範圍：查讀期刊全文的研究設計、圖 1–6與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。

[2] Timo Hillmann, Lucas Berent, Armanda O. Quintavalle, Jens Eisert 等. 作者與機構署名 · Localized statistics decoding for quantum low-density parity-check codes. 2025. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC12405505/
DOI: 10.1038/s41467-025-63214-7
查核範圍：依 XML 作者標記對照機構編號。Lucas Berent 與 Robert Wille 的署名包含 TUM。論文由多機構量子錯誤更正研究者共同完成。

[3] Sergey Bravyi, Andrew W. Cross, Jay M. Gambetta, Dmitri Maslov 等. High-threshold and low-overhead fault-tolerant quantum memory. 2024. Nature · 延伸文獻. https://doi.org/10.1038/s41586-024-07107-7
DOI: 10.1038/s41586-024-07107-7
查核範圍：由主文參考資料第 12 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Luka Skoric, Dan E. Browne, Kenton M. Barnes, Neil I. Gillespie 等. Parallel window decoding enables scalable fault tolerant quantum computation. 2023. Nature Communications · 延伸文獻. https://doi.org/10.1038/s41467-023-42482-1
DOI: 10.1038/s41467-023-42482-1
查核範圍：由主文參考資料第 20 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[5] . LDPC 解碼程式庫. 頁面未標年份. 論文所列公開入口. https://github.com/quantumgizmos/ldpc
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。


---

# 超導奈米弦的共振頻率突然跳動，能讀出單一渦旋的釘扎能嗎？

Resolving Abrikosov vortex entry in superconducting nanostring resonators via displacement-noise spectroscopy in cavity optomechanics

學門：P07, P01, X06
機構：慕尼黑工業大學（TUM）
關係：Thomas Luschmann、Lukas Niekamp、Rudolf Gross 和 Hans Huebl 等列 TUM 物理系。
機構 ni2026-083：Thomas Luschmann、Lukas Niekamp、Rudolf Gross 和 Hans Huebl 等列 TUM 物理系。 [1](<https://doi.org/10.1038/s41467-026-75676-4>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13380624/>)
狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-05

## 研究問題

超導奈米弦的共振頻率突然跳動，能讀出單一渦旋的釘扎能嗎？

團隊在約 85 mK、面內磁場間隔 0.25 mT 下量到離散頻移。不同熱循環的事件場值會變化。 頻率平方先告訴我們有效剛度變了多少。要把剛度換成勢阱深度，還需要釘扎作用長度、模態幾何和參與渦旋數。這些假設決定了能量估計的含義。

## 前沿意義

同一頻譜同時包含集體彈性背景和離散進入事件。若背景曲率估錯，弱跳變可能被漏掉或高估。

## 先備理論

- 諧振子
- 雜訊頻譜
- 第二類超導

## 形式系統

```text
U_p/(k_BT)≈1.23×10⁴ 至 6.01×10⁴
```

- m_eff 為模態有效質量，f 為機械共振頻率，K 為等效剛度。
- κ_p 為單個有效勢阱的曲率，ℓ 為離開局部諧振區的位移尺度。

假設：
- 峰附近力雜訊近似白色，背景另估。
- 假設熱浴溫度等於樣品溫度，場依賴能障可顯著降低。

把原文模型範圍換成 85 mK 的熱能單位。高比值說明零偏壓井深與實際掃場進入能障需要分別建模。

## 核心理論推導

### 1. 從位移譜找出模態

```text
abs(χ)²=1/[m_eff²((ω₀²−ω²)²+Γ²ω²)]
```

以受阻尼機械響應乘驅動力譜，擬合峰位和線寬，可避免把單一最高頻格當成固有頻率。 [1](<https://doi.org/10.1038/s41467-026-75676-4>)

成立條件：峰附近力雜訊近似白色，背景另估。

### 2. 轉成剛度變化

```text
ΔK=4π²m_eff Δ(f²)
```

因角頻率平方與剛度成正比，先平方再差分能處理較大頻移。 [1](<https://doi.org/10.1038/s41467-026-75676-4>)

成立條件：前後有效質量與模態形狀近似固定。

### 3. 將平滑背景與跳變分離

```text
f²(B)=b(B)+Σ_j a_j Θ(B−B_j)
```

b 捕捉集體硬化，a_j 描述局部階躍。用不同平滑尺度重擬可檢查假事件。 [1](<https://doi.org/10.1038/s41467-026-75676-4>)

成立條件：這是掃場資料的分段近似，場格內的近鄰事件可能合併。

### 4. 從局部曲率估能量

```text
U_p≈κ_p ℓ²/2
```

將恢復力 κ_p x 從零積到 ℓ。若 ℓ 估錯兩倍，能量會偏四倍。 [1](<https://doi.org/10.1038/s41467-026-75676-4>)

成立條件：教學諧振勢阱，需先把模態剛度投影回局部位移。

### 5. 比較熱尺度

```text
U_p/(k_BT)≈1.23×10⁴ 至 6.01×10⁴
```

把原文模型範圍換成 85 mK 的熱能單位。高比值說明零偏壓井深與實際掃場進入能障需要分別建模。 [1](<https://doi.org/10.1038/s41467-026-75676-4>)

成立條件：假設熱浴溫度等於樣品溫度，場依賴能障可顯著降低。

## 證據與結果

團隊在約 85 mK、面內磁場間隔 0.25 mT 下量到離散頻移。不同熱循環的事件場值會變化。 [1](<https://doi.org/10.1038/s41467-026-75676-4>)

證據閱讀範圍：full-text
限制：每次跳變可能涉及一個或少數渦旋。

以單事件模型估計的典型釘扎能為 0.09 至 0.44 eV，平滑背景則用集體 Campbell–Labusch 彈性解釋。 [1](<https://doi.org/10.1038/s41467-026-75676-4>)

證據閱讀範圍：full-text
限制：用同一勢阱長度外推不同事件會引入共同尺度誤差。

## 方法

- 從位移譜找出模態
- 將平滑背景與跳變分離
- 比較熱尺度

## 未解問題

- 提高掃場解析度後，原本的大階躍有多少會分裂成數個小事件？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-026-75676-4>)
- 若同時觀察兩個機械模態，能否由剛度投影反推出釘扎位置？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-026-75676-4>)

## 重現研究設計：從局部核算到原文檢驗 · 磁通渦旋釘扎

輸入：Zenodo 17629487 中的位移譜與磁場序列，另需模態質量及作者幾何參數。

1. 先以 Python 3 執行隨附的 check.py，核對本頁算例。以下為延伸實作設計。
2. 逐場擬合機械峰，按熱循環分組保存 f² 與誤差。
3. 比較平滑冪律背景和帶階躍背景。
4. 注入不同振幅與間距的模擬階躍，估計漏檢率。
5. 將單渦旋和雙渦旋分配下的釘扎能區間並列。

基線：圖 2–4。團隊在約 85 mK、面內磁場間隔 0.25 mT 下量到離散頻移。不同熱循環的事件場值會變化。

診斷：
- 注入不同振幅與間距的模擬階躍，估計漏檢率。
- 將單渦旋和雙渦旋分配下的釘扎能區間並列。

交付：
- 磁通渦旋釘扎的參數、單位與輸入版本表
- 圖 2–4的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：把論文的模型井深區間除以 85 mK 的熱能。 其餘研究流程尚待執行。
預期用途：把論文的模型井深區間除以 85 mK 的熱能。 程式輸出 0.09 eV = 12287.14 kBT  0.44 eV = 60070.45 kBT。

## 已執行的數值核對

把論文的模型井深區間除以 85 mK 的熱能。 程式輸出 0.09 eV = 12287.14 kBT  0.44 eV = 60070.45 kBT。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-020/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-020/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-026-75676-4>) 先看圖 2–4，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13380624/>) 對照署名、方法與圖說。逐場擬合機械峰，按熱循環分組保存 f² 與誤差。
- [3](<https://doi.org/10.1038/srep07598>) 追溯主文的背景文獻「Probing dynamics and pinning of single vortices in superconductors at nanometer scales」。
- [4](<https://doi.org/10.1038/19924>) 追溯主文的背景文獻「Observation of mesoscopic vortex physics using micromechanical oscillators」。

## 參考文獻

[1] Thomas Luschmann, Tahereh Sadat Parvini, Lukas Niekamp, Achim Marx 等. Resolving Abrikosov vortex entry in superconducting nanostring resonators via displacement-noise spectroscopy in cavity optomechanics. 2026. Nature Communications 原始研究. https://doi.org/10.1038/s41467-026-75676-4
DOI: 10.1038/s41467-026-75676-4
查核範圍：查讀期刊全文的研究設計、圖 2–4與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。

[2] Thomas Luschmann, Tahereh Sadat Parvini, Lukas Niekamp, Achim Marx 等. 作者與機構署名 · Resolving Abrikosov vortex entry in superconducting nanostring resonators via displacement-noise spectroscopy in cavity optomechanics. 2026. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC13380624/
DOI: 10.1038/s41467-026-75676-4
查核範圍：依 XML 作者標記對照機構編號。Thomas Luschmann、Lukas Niekamp、Rudolf Gross 和 Hans Huebl 等列 TUM 物理系。

[3] L. Embon, Y. Anahory, A. Suhov, D. Halbertal 等. Probing dynamics and pinning of single vortices in superconductors at nanometer scales. 2015. Scientific Reports · 延伸文獻. https://doi.org/10.1038/srep07598
DOI: 10.1038/srep07598
查核範圍：由主文參考資料第 37 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] C. A. Bolle, V. Aksyuk, F. Pardo, P. L. Gammel 等. Observation of mesoscopic vortex physics using micromechanical oscillators. 1999. Nature · 延伸文獻. https://doi.org/10.1038/19924
DOI: 10.1038/19924
查核範圍：由主文參考資料第 45 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[5] Thomas Luschmann, Tahereh Sadat Parvini, Lukas Niekamp, Achim Marx 等. 奈米弦量測資料. 頁面未標年份. 論文所列公開入口. https://doi.org/10.5281/zenodo.17629487
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。


---

# 歷史氣溫缺測大片海域，怎麼檢驗深度學習補出的聖嬰事件？

Reconstructing historical climate fields with deep learning

學門：E03, X02, M06
機構：慕尼黑工業大學（TUM）
關係：Niklas Boers 列 TUM 工程與設計學院 Earth System Modelling。研究由跨校團隊完成。
機構 ni2026-083：Niklas Boers 列 TUM 工程與設計學院 Earth System Modelling。研究由跨校團隊完成。 [1](<https://doi.org/10.1126/sciadv.adp0558>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11963980/>)
狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-05

## 研究問題

歷史氣溫缺測大片海域，怎麼檢驗深度學習補出的聖嬰事件？

依表 1，LaMa 的逐格時間 RMSE 再做空間平均為 0.64 °C，克利金法為 0.81 °C，相對降低約 21%。 把完整氣候模擬留在測試集，套用歷史測站實際缺測圖樣，才有可比較的隱藏真值。再以近代觀測做遮蔽試驗，檢查模型能否保留區域振幅和極端事件。

## 前沿意義

歷史上最稀疏的年月恰好最難驗證。整體均方根誤差容易掩蓋關鍵海域的偏差及模式依賴。

## 先備理論

- 空間統計
- 傅立葉卷積
- 交叉驗證

## 形式系統

```text
G=100×(1−R_LaMa/R_kriging)
```

- X_it 是格點 i 在月份 t 的真值，M_it=1 表示有觀測，H=1−M。
- e 是重建誤差，N_i 和 N_t 分別計算相關列及行中的留出點。

假設：
- 教學檢驗流程，若觀測含噪應另估測量模型。
- 需明列聚合次序，基準誤差須大於零。

由表 1 的四個四捨五入值可得到兩個不同的相對改善幅度。

## 核心理論推導

### 1. 把缺測資訊顯式傳給模型

```text
Y=M⊙X，X̂=M⊙X+H⊙f(Y,M)
```

用遮罩分辨缺值與零距平。合成輸出式讓已有觀測保持原值。 [1](<https://doi.org/10.1126/sciadv.adp0558>)

成立條件：教學檢驗流程，若觀測含噪應另估測量模型。

### 2. 理解全域感受野

```text
g(x)=ℱ⁻¹[W(k)ℱx(k)]
```

簡化的頻域乘法對應空間卷積，遠端格點有機會影響大片缺口中央。 [1](<https://doi.org/10.1126/sciadv.adp0558>)

成立條件：示意線性頻域層，完整 LaMa 有非線性與局部分支。

### 3. 先看每個位置的時間誤差

```text
R_i=√(Σ_t H_it e_it²/N_i)
```

缺測位置在不同月份數量不一，逐格歸一可避免長紀錄直接主導。 [1](<https://doi.org/10.1126/sciadv.adp0558>)

成立條件：只平均 N_i>0 的格點，面積權重另列。

### 4. 交換平均順序

```text
R_t=√(Σ_i H_it e_it²/N_t)
```

先算每月空間誤差會強調當月整張場的品質，通常 mean_i R_i 與 mean_t R_t 不同。 [1](<https://doi.org/10.1126/sciadv.adp0558>)

成立條件：同一遮罩、相同單位且 N_t>0。

### 5. 用相同基準比較改善

```text
G=100×(1−R_LaMa/R_kriging)
```

由表 1 的四個四捨五入值可得到兩個不同的相對改善幅度。 [1](<https://doi.org/10.1126/sciadv.adp0558>)

成立條件：需明列聚合次序，基準誤差須大於零。

## 證據與結果

依表 1，LaMa 的逐格時間 RMSE 再做空間平均為 0.64 °C，克利金法為 0.81 °C，相對降低約 21%。 [1](<https://doi.org/10.1126/sciadv.adp0558>)

證據閱讀範圍：full-text
限制：測試真值主要來自留出的氣候模擬，歷史缺測處仍無直接觀測可比。

換成先求每月空間 RMSE 再平均，兩值為 0.99 與 1.19 °C，改善約 16.8%。缺測極多時其他方法可能較佳。 [1](<https://doi.org/10.1126/sciadv.adp0558>)

證據閱讀範圍：full-text
限制：非線性開根號及遮罩權重使兩種平均次序各有意義。

## 方法

- 把缺測資訊顯式傳給模型
- 先看每個位置的時間誤差
- 用相同基準比較改善

## 未解問題

- 保留相同缺測比例但把缺口集中在熱帶太平洋時，聖嬰振幅偏差會如何改變？（編輯延伸提案）[1](<https://doi.org/10.1126/sciadv.adp0558>)
- 以整個氣候模式家族為留出單位後，早期全球均溫的不確定性是否增加？（編輯延伸提案）[1](<https://doi.org/10.1126/sciadv.adp0558>)

## 重現研究設計：從局部核算到原文檢驗 · 歷史氣候補值

輸入：作者 lama_reconstruction 程式、HadCRUT4 歷史遮罩與留出的 CMIP5 模式成員。

1. 先以 Python 3 執行隨附的 check.py，核對本頁算例。以下為延伸實作設計。
2. 先按成員切分，再套歷史遮罩，保存月份與格點對應。
3. 只在遮蔽點計分，分別跑克利金與 LaMa。
4. 依缺測比例分箱重算兩種 RMSE，另報面積加權版本。
5. 留出整次聖嬰事件，比較熱帶太平洋距平峰值、月份和符號。

基線：表 1 和圖 2–5。依表 1，LaMa 的逐格時間 RMSE 再做空間平均為 0.64 °C，克利金法為 0.81 °C，相對降低約 21%。

診斷：
- 依缺測比例分箱重算兩種 RMSE，另報面積加權版本。
- 留出整次聖嬰事件，比較熱帶太平洋距平峰值、月份和符號。

交付：
- 歷史氣候補值的參數、單位與輸入版本表
- 表 1 和圖 2–5的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：按表 1 已取整的兩組 RMSE 重算相對改善。 其餘研究流程尚待執行。
預期用途：按表 1 已取整的兩組 RMSE 重算相對改善。 程式輸出 20.988%  16.807%。

## 已執行的數值核對

按表 1 已取整的兩組 RMSE 重算相對改善。 程式輸出 20.988%  16.807%。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-021/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-021/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1126/sciadv.adp0558>) 先看表 1 和圖 2–5，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11963980/>) 對照署名、方法與圖說。先按成員切分，再套歷史遮罩，保存月份與格點對應。
- [3](<https://doi.org/10.1038/s41467-023-44046-9>) 追溯主文的背景文獻「Uncertainties in critical slowing down indicators of observation-based fingerprints of the Atlantic Overturning Circulation」。
- [4](<https://doi.org/10.1038/s41597-020-0453-3>) 追溯主文的背景文獻「Version 4 of the CRU TS monthly high-resolution gridded multivariate climate dataset」。

## 參考文獻

[1] Nils Bochow, Anna Poltronieri, Martin Rypdal, Niklas Boers. Reconstructing historical climate fields with deep learning. 2025. Science Advances 原始研究. https://doi.org/10.1126/sciadv.adp0558
DOI: 10.1126/sciadv.adp0558
查核範圍：查讀期刊全文的研究設計、表 1 和圖 2–5與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。

[2] Nils Bochow, Anna Poltronieri, Martin Rypdal, Niklas Boers. 作者與機構署名 · Reconstructing historical climate fields with deep learning. 2025. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC11963980/
DOI: 10.1126/sciadv.adp0558
查核範圍：依 XML 作者標記對照機構編號。Niklas Boers 列 TUM 工程與設計學院 Earth System Modelling。研究由跨校團隊完成。

[3] Maya Ben-Yami, Vanessa Skiba, Sebastian Bathiany, Niklas Boers. Uncertainties in critical slowing down indicators of observation-based fingerprints of the Atlantic Overturning Circulation. 2023. Nature Communications · 延伸文獻. https://doi.org/10.1038/s41467-023-44046-9
DOI: 10.1038/s41467-023-44046-9
查核範圍：由主文參考資料第 1 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Ian Harris, Timothy J. Osborn, Phil Jones, David Lister. Version 4 of the CRU TS monthly high-resolution gridded multivariate climate dataset. 2020. Scientific Data · 延伸文獻. https://doi.org/10.1038/s41597-020-0453-3
DOI: 10.1038/s41597-020-0453-3
查核範圍：由主文參考資料第 3 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[5] . 歷史氣候場重建程式. 頁面未標年份. 論文所列公開入口. https://github.com/NilsBochow/lama_reconstruction
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。


---

# 斯瓦爾巴冰川每年都可能先進後退，怎麼判斷數十年的退縮趨勢？

Pervasive glacier retreats across Svalbard from 1985 to 2023

學門：E04, X04, M06
機構：慕尼黑工業大學（TUM）
關係：Tian Li、Konrad Heidler、Xiao Xiang Zhu、Jonathan Bamber 等署名 TUM 地球觀測資料科學研究單位。
機構 ni2026-083：Tian Li、Konrad Heidler、Xiao Xiang Zhu、Jonathan Bamber 等署名 TUM 地球觀測資料科學研究單位。 [1](<https://doi.org/10.1038/s41467-025-55948-1>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11735618/>)
狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-05

## 研究問題

斯瓦爾巴冰川每年都可能先進後退，怎麼判斷數十年的退縮趨勢？

1985–2023 年共整理 149 條冰川的 124,919 筆前緣位置。138 條非躍動型中，86 條達到研究設定的季節週期門檻。 沿固定中心線把各期崩解前緣轉成距離，分開估計季節循環和跨年變化。觀測月份若隨衛星年代改變，固定季節振幅也可能製造表觀長期趨勢。

## 前沿意義

同一向海冰川的前緣位置同時受到輸冰、海洋融化及崩解影響。西東岸季節相位差提供檢驗海洋作用的機會。

## 先備理論

- 冰川動力學
- 衛星遙測
- 週期時間序列

## 形式系統

```text
f_season=86/138≈62.32%，峰谷差=2R
```

- x(t) 向海為正，b 表示長期斜率，ω=2π/年。
- A、B 是一年諧波係數，φ 為位置峰相位。

假設：
- 多交點和前緣分裂須另立選點規則。
- 振幅換算是教學近似，季節分類依原文自相關門檻。

比例以非躍動型群體計算。若用單諧波描述 102 公尺峰谷差，振幅是 51 公尺。

## 核心理論推導

### 1. 將前緣幾何化成位置

```text
x(t)=s(前緣與固定中心線交點)
```

以同一弧長座標追蹤不同日期，負變化即向陸退縮。 [1](<https://doi.org/10.1038/s41467-025-55948-1>)

成立條件：多交點和前緣分裂須另立選點規則。

### 2. 估計季節取樣偏差

```text
x=a+bt+s(t)+ε，b_naive≈b+Cov(t,s)/Var(t)
```

將遺漏週期項代回最小平方法，得到觀測月份與年份相關所造成的斜率偏差。 [1](<https://doi.org/10.1038/s41467-025-55948-1>)

成立條件：殘差與時間不相關，該式條件於觀測時點。

### 3. 建立可檢查的諧波對照

```text
s=A cosωt+B sinωt=R cos(ωt−φ)
```

R=√(A²+B²)，φ=atan2(B,A)。這個替代模型可與原文濾波和自相關分類比較。 [1](<https://doi.org/10.1038/s41467-025-55948-1>)

成立條件：季節形狀近似單一諧波且相位穩定。

### 4. 區分位置與速度峰值

```text
−ds/dt=ωR sin(ωt−φ)
```

最大退縮速度出現在位置最向海之後約四分之一週期，直接比較不同物理量的峰月會錯位。 [1](<https://doi.org/10.1038/s41467-025-55948-1>)

成立條件：只在正弦近似下有固定四分之一週期差。

### 5. 正確選擇統計分母

```text
f_season=86/138≈62.32%，峰谷差=2R
```

比例以非躍動型群體計算。若用單諧波描述 102 公尺峰谷差，振幅是 51 公尺。 [1](<https://doi.org/10.1038/s41467-025-55948-1>)

成立條件：振幅換算是教學近似，季節分類依原文自相關門檻。

## 證據與結果

1985–2023 年共整理 149 條冰川的 124,919 筆前緣位置。138 條非躍動型中，86 條達到研究設定的季節週期門檻。 [1](<https://doi.org/10.1038/s41467-025-55948-1>)

證據閱讀範圍：full-text
限制：早期影像較稀疏，季節分解主要依賴後期高頻資料。

這 86 條沿中心線的平均季節範圍為 102 ± 6 公尺。西岸退縮速率高峰較東岸早，與海溫變化時間相符。 [1](<https://doi.org/10.1038/s41467-025-55948-1>)

證據閱讀範圍：full-text
限制：前緣位移要換成冰量，還需厚度、寬度及流速等資訊。

## 方法

- 將前緣幾何化成位置
- 建立可檢查的諧波對照
- 正確選擇統計分母

## 未解問題

- 若把後期影像降到早年的觀測頻率，仍能辨認多少條有週期的冰川？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-025-55948-1>)
- 納入冰舌前方海深後，東西岸的海溫相位差還能解釋多少退縮時差？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-025-55948-1>)

## 重現研究設計：從局部核算到原文檢驗 · 斯瓦爾巴冰川前緣

輸入：Zenodo 10407266 的前緣與時間序列，另參照 COBRA v1.0.0 及原文季節分解補圖。

1. 先以 Python 3 執行隨附的 check.py，核對本頁算例。以下為延伸實作設計。
2. 確認中心線方向、躍動分類及每年有效月份。
3. 按原文年度自相關門檻 0.08 重算季節群，另擬合諧波。
4. 只保留相同月份或降採樣後期影像，比較趨勢改變。
5. 用整年區塊重抽樣，估計各區退縮速度峰月的圓形區間。

基線：圖 1–6 和季節分解方法。1985–2023 年共整理 149 條冰川的 124,919 筆前緣位置。138 條非躍動型中，86 條達到研究設定的季節週期門檻。

診斷：
- 只保留相同月份或降採樣後期影像，比較趨勢改變。
- 用整年區塊重抽樣，估計各區退縮速度峰月的圓形區間。

交付：
- 斯瓦爾巴冰川前緣的參數、單位與輸入版本表
- 圖 1–6 和季節分解方法的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：核對兩個分母下的季節比例，並把公開平均範圍換成單諧波示意振幅。 其餘研究流程尚待執行。
預期用途：核對兩個分母下的季節比例，並把公開平均範圍換成單諧波示意振幅。 程式輸出 group 62.32%, all 57.72%, harmonic amplitude 51 m。

## 已執行的數值核對

核對兩個分母下的季節比例，並把公開平均範圍換成單諧波示意振幅。 程式輸出 group 62.32%, all 57.72%, harmonic amplitude 51 m。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-022/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-022/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-025-55948-1>) 先看圖 1–6 和季節分解方法，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11735618/>) 對照署名、方法與圖說。確認中心線方向、躍動分類及每年有效月份。
- [3](<https://doi.org/10.5194/tc-7-1603-2013>) 追溯主文的背景文獻「Decadal changes from a multi-temporal glacier inventory of Svalbard」。
- [4](<https://doi.org/10.3389/feart.2020.00156>) 追溯主文的背景文獻「Reconciling Svalbard Glacier Mass Balance」。

## 參考文獻

[1] Tian Li, Stefan Hofer, Geir Moholdt, Adam Igneczi 等. Pervasive glacier retreats across Svalbard from 1985 to 2023. 2025. Nature Communications 原始研究. https://doi.org/10.1038/s41467-025-55948-1
DOI: 10.1038/s41467-025-55948-1
查核範圍：查讀期刊全文的研究設計、圖 1–6 和季節分解方法與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。

[2] Tian Li, Stefan Hofer, Geir Moholdt, Adam Igneczi 等. 作者與機構署名 · Pervasive glacier retreats across Svalbard from 1985 to 2023. 2025. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC11735618/
DOI: 10.1038/s41467-025-55948-1
查核範圍：依 XML 作者標記對照機構編號。Tian Li、Konrad Heidler、Xiao Xiang Zhu、Jonathan Bamber 等署名 TUM 地球觀測資料科學研究單位。

[3] C. Nuth, J. Kohler, M. König, A. von Deschwanden 等. Decadal changes from a multi-temporal glacier inventory of Svalbard. 2013. The Cryosphere · 延伸文獻. https://doi.org/10.5194/tc-7-1603-2013
DOI: 10.5194/tc-7-1603-2013
查核範圍：由主文參考資料第 6 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Thomas V. Schuler, Jack Kohler, Nelly Elagina, Jon Ove M. Hagen 等. Reconciling Svalbard Glacier Mass Balance. 2020. Frontiers in Earth Science · 延伸文獻. https://doi.org/10.3389/feart.2020.00156
DOI: 10.3389/feart.2020.00156
查核範圍：由主文參考資料第 7 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[5] Tian Li, Stefan Hofer, Geir Moholdt, Adam Igneczi 等. 冰川前緣軌跡與時間序列. 頁面未標年份. 論文所列公開入口. https://zenodo.org/records/10407266
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。

[6] . COBRA v1.0.0 前緣辨識. 頁面未標年份. 論文所列公開入口. https://github.com/khdlr/COBRA/releases/tag/v1.0.0
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。


---

# 兩個費米原子各有一半機率交換位置，怎麼知道它們真的形成糾纏？

High-fidelity collisional quantum gates with fermionic atoms

學門：X05, P05, P07
機構：慕尼黑大學（LMU）
關係：Immanuel Bloch 同列 LMU 物理學院。研究結合馬克斯普朗克量子光學研究所等機構的冷原子工作。
機構 ni2026-105：Immanuel Bloch 同列 LMU 物理學院。研究結合馬克斯普朗克量子光學研究所等機構的冷原子工作。 [1](<https://doi.org/10.1038/s41586-026-10356-3>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13083236/>)
狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-05

## 研究問題

兩個費米原子各有一半機率交換位置，怎麼知道它們真的形成糾纏？

作者在光晶格雙井中實作費米原子碰撞閘。重複操作資料擬合得到最高平均糾纏閘保真度 99.75(6)%。 交換機率只描述兩個基底態的佔據。相干的半交換閘還會留下確定的相對相位。用後續旋轉或反向演化讓兩條振幅干涉，才能區分純糾纏態與各半的古典混合。

## 前沿意義

碰撞閘同時操控自旋和運動。雙佔據洩漏、空間不均勻與製備誤差都可能改變從重複操作推得的保真度。

## 先備理論

- 費米統計
- Hubbard模型
- 量子相干

## 形式系統

```text
U(π/2)²A=−iB
```

- t_h 為穿隧矩陣元，U 為同井作用能，J 為交換能。
- A=↑↓、B=↓↑ 表示左右井自旋，S 和 T 是反對稱與對稱組合。

假設：
- 強耦合極限 U≫t_h，等深雙井。快速實驗脈衝須保留雙佔據。
- 理想閘教學對照，實驗分析還需校正脈衝及洩漏。

第二個同相半交換把相干態完全轉到 B。若中途完全去相干且兩分支各半，第二次後仍各半。

## 核心理論推導

### 1. 在雙井投影到單佔據空間

```text
J≈4t_h²/U
```

二階虛穿隧可讓單重態透過雙佔據降低能量。三重態受費米對稱限制，因而產生能級差。 [1](<https://doi.org/10.1038/s41586-026-10356-3>)

成立條件：強耦合極限 U≫t_h，等深雙井。快速實驗脈衝須保留雙佔據。

### 2. 分解初態

```text
A=(T+S)/√2，B=(T−S)/√2
```

在交換本徵基底，初始反平行自旋含兩個等振幅分支。 [1](<https://doi.org/10.1038/s41586-026-10356-3>)

成立條件：自旋總投影守恆。

### 3. 積分交換相位

```text
θ=∫J(t)dt/ℏ，ψ=cos(θ/2)A−i sin(θ/2)B
```

令 S 相對 T 累積正相位，轉回左右井基底並移除整體相位即可得到交換振幅。 [1](<https://doi.org/10.1038/s41586-026-10356-3>)

成立條件：有效本徵基底固定，忽略環境退相干。

### 4. 檢查半交換條件

```text
θ=π/2 ⇒ P_A=P_B=1/2，abs(ρ_AB)=1/2
```

等機率混合也有相同對角元，卻有 ρ_AB=0。額外相位分析可區分兩者。 [1](<https://doi.org/10.1038/s41586-026-10356-3>)

成立條件：規一化於 A、B 二維子空間。

### 5. 讓干涉回到可觀測的佔據

```text
U(π/2)²A=−iB
```

第二個同相半交換把相干態完全轉到 B。若中途完全去相干且兩分支各半，第二次後仍各半。 [1](<https://doi.org/10.1038/s41586-026-10356-3>)

成立條件：理想閘教學對照，實驗分析還需校正脈衝及洩漏。

## 證據與結果

作者在光晶格雙井中實作費米原子碰撞閘。重複操作資料擬合得到最高平均糾纏閘保真度 99.75(6)%。 [1](<https://doi.org/10.1038/s41586-026-10356-3>)

證據閱讀範圍：full-text
限制：估計條件包含事後選取仍有兩粒子的雙井，需另報遺失機率。

團隊另測得超過 10 秒的 Bell 態壽命，且用逐格量測追蹤自旋交換與成對穿隧。 [1](<https://doi.org/10.1038/s41586-026-10356-3>)

證據閱讀範圍：full-text
限制：儲存壽命、重複閘衰減與單次糾纏見證各有不同的量測流程。

## 方法

- 在雙井投影到單佔據空間
- 積分交換相位
- 讓干涉回到可觀測的佔據

## 未解問題

- 把空間不均勻的相位漂移改為可逆回波後，重複閘衰減會改善多少？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-026-10356-3>)
- 若把遺失事件一併計入，哪種脈衝使每次初始化成功產生糾纏的機率最高？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-026-10356-3>)

## 重現研究設計：從局部核算到原文檢驗 · 雙井交換閘

輸入：圖 4 的重複閘與不同脈衝包絡資料，逐井分析另需原始佔據與遺失紀錄。

1. 先以 Python 3 執行隨附的 check.py，核對本頁算例。以下為延伸實作設計。
2. 用單重態與雙佔據的完整雙井哈密頓量建立時間演化。
3. 分別計算兩粒子條件機率和無條件保留率。
4. 重擬合最多 20 次操作的衰減，測試零次資料與製備偏移的影響。
5. 依雙井位置分層比較交換相位與雙佔據殘量。

基線：圖 2–5 和保真度擬合方法。作者在光晶格雙井中實作費米原子碰撞閘。重複操作資料擬合得到最高平均糾纏閘保真度 99.75(6)%。

診斷：
- 重擬合最多 20 次操作的衰減，測試零次資料與製備偏移的影響。
- 依雙井位置分層比較交換相位與雙佔據殘量。

交付：
- 雙井交換閘的參數、單位與輸入版本表
- 圖 2–5 和保真度擬合方法的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：以理想二維交換矩陣比較保相干與完全去相干的雙脈衝教學例。 其餘研究流程尚待執行。
預期用途：以理想二維交換矩陣比較保相干與完全去相干的雙脈衝教學例。 程式輸出 coherent 1.00, dephased 0.50。

## 已執行的數值核對

以理想二維交換矩陣比較保相干與完全去相干的雙脈衝教學例。 程式輸出 coherent 1.00, dephased 0.50。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-023/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-023/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41586-026-10356-3>) 先看圖 2–5 和保真度擬合方法，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13083236/>) 對照署名、方法與圖說。用單重態與雙佔據的完整雙井哈密頓量建立時間演化。
- [3](<https://doi.org/10.1073/pnas.2304294120>) 追溯主文的背景文獻「Fermionic quantum processing with programmable neutral atom arrays」。
- [4](<https://doi.org/10.1103/PRXQuantum.6.010318>) 追溯主文的背景文獻「Simulating Chemistry with Fermionic Optical Superlattices」。

## 參考文獻

[1] Petar Bojović, Timon Hilker, Si Wang, Johannes Obermeyer 等. High-fidelity collisional quantum gates with fermionic atoms. 2026. Nature 原始研究. https://doi.org/10.1038/s41586-026-10356-3
DOI: 10.1038/s41586-026-10356-3
查核範圍：查讀期刊全文的研究設計、圖 2–5 和保真度擬合方法與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。

[2] Petar Bojović, Timon Hilker, Si Wang, Johannes Obermeyer 等. 作者與機構署名 · High-fidelity collisional quantum gates with fermionic atoms. 2026. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC13083236/
DOI: 10.1038/s41586-026-10356-3
查核範圍：依 XML 作者標記對照機構編號。Immanuel Bloch 同列 LMU 物理學院。研究結合馬克斯普朗克量子光學研究所等機構的冷原子工作。

[3] D. González-Cuadra, D. Bluvstein, M. Kalinowski, R. Kaubruegger 等. Fermionic quantum processing with programmable neutral atom arrays. 2023. Proceedings of the National Academy of Sciences · 延伸文獻. https://doi.org/10.1073/pnas.2304294120
DOI: 10.1073/pnas.2304294120
查核範圍：由主文參考資料第 2 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Fotios Gkritsis, Daniel Dux, Jin Zhang, Naman Jain 等. Simulating Chemistry with Fermionic Optical Superlattices. 2025. PRX Quantum · 延伸文獻. https://doi.org/10.1103/PRXQuantum.6.010318
DOI: 10.1103/PRXQuantum.6.010318
查核範圍：由主文參考資料第 3 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。


---

# 同一段斷層在一次大地震中為何能停下又重新滑動？

Dynamic restrengthening and fault heterogeneity explain megathrust earthquake complexity

學門：E02, M07, X01
機構：慕尼黑大學（LMU）
關係：Alice-Agnes Gabriel 的作者隸屬包含 LMU 地球與環境科學系。論文以日本東北外海地震為研究對象。
機構 ni2026-105：Alice-Agnes Gabriel 的作者隸屬包含 LMU 地球與環境科學系。論文以日本東北外海地震為研究對象。 [1](<https://doi.org/10.1038/s41467-026-71722-3>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13323747/>)
狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-05

## 研究問題

同一段斷層在一次大地震中為何能停下又重新滑動？

2011 年東北外海地震的優選三維模擬在下傾方向形成可重啟的短脈衝，上傾方向則出現較持續的滑動。 滑速降低後，摩擦強度可快速恢復，讓局部先停止滑動。鄰區繼續破裂產生的動態應力再度超過恢復後的強度時，原區段便可能重啟。最後的滑移量會把這兩次脈衝加在一起。

## 前沿意義

靜態位移和破裂時序能約束不同機制。把兩者一起比較，才有機會區分初始應力不均和動態再強化。

## 先備理論

- 彈性波
- 斷層摩擦
- 數值偏微分方程

## 形式系統

```text
M₀≈Σ_i μ_i A_i D_i，Ṁ₀(t)≈Σ_i μ_i A_i V_i(t)
```

- τ 為沿預定滑向的剪應力，σ′ 為有效正向壓應力，f 為摩擦係數。
- V 為滑速，D 為累積滑移，μ 為剪切模數。

假設：
- 體內採小應變表示，非彈性區需另給本構律。
- 各面片滑向近似一致，幾何複雜時應合成矩張量。

即使總震矩相同，震矩率與波形仍可區分多次重啟。

## 核心理論推導

### 1. 把區域波動與斷層邊界相接

```text
ρ ∂²u/∂t²=∇·σ，τ=τ₀+Δτ_wave
```

鄰區滑動發射的波改變局部牽引力，因此一個斷層點即使已停滑也可能再次受載。 [1](<https://doi.org/10.1038/s41467-026-71722-3>)

成立條件：體內採小應變表示，非彈性區需另給本構律。

### 2. 定義局部強度餘裕

```text
M=f(V,θ)σ′−τ
```

狀態變數 θ 記錄歷史。若摩擦恢復快於載入，正餘裕會增加，滑動受到抑制。 [1](<https://doi.org/10.1038/s41467-026-71722-3>)

成立條件：標量同向滑動近似，實際求解考慮向量牽引與速率效應。

### 3. 估算再次啟動條件

```text
Δτ_wave>M_stop+Δ(fσ′)
```

把停滑時的餘裕與後續強度改變相加，就得到外來應力脈衝需跨越的簡化門檻。 [1](<https://doi.org/10.1038/s41467-026-71722-3>)

成立條件：局部準靜態判準只描述啟動傾向，能否持續傳播還取決於慣性和空間尺度。

### 4. 從速率恢復最終滑移

```text
D=∫V(t)dt=Σ_j D_j
```

對不重疊脈衝逐段積分，單個寬脈衝和多個窄脈衝可給相同總面積。 [1](<https://doi.org/10.1038/s41467-026-71722-3>)

成立條件：假設固定滑向，反向滑移須保留符號。

### 5. 指出靜態反演失去的資訊

```text
M₀≈Σ_i μ_i A_i D_i，Ṁ₀(t)≈Σ_i μ_i A_i V_i(t)
```

即使總震矩相同，震矩率與波形仍可區分多次重啟。 [1](<https://doi.org/10.1038/s41467-026-71722-3>)

成立條件：各面片滑向近似一致，幾何複雜時應合成矩張量。

## 證據與結果

2011 年東北外海地震的優選三維模擬在下傾方向形成可重啟的短脈衝，上傾方向則出現較持續的滑動。 [1](<https://doi.org/10.1038/s41467-026-71722-3>)

證據閱讀範圍：full-text
限制：這是可產生觀測特徵的一組物理情境，應力初值與摩擦演化仍有多組可能。

模型近海溝滑移可達約 50 公尺，平均應力降約 2.4 MPa。作者也指出淺部高頻輻射與反投影觀測的差異。 [1](<https://doi.org/10.1038/s41467-026-71722-3>)

證據閱讀範圍：full-text
限制：局部滑移峰值與空間平均應力降不能直接相乘估總能量。

## 方法

- 把區域波動與斷層邊界相接
- 估算再次啟動條件
- 指出靜態反演失去的資訊

## 未解問題

- 保留相同最終滑移時，哪段頻帶最能區分再強化時間與初始應力差異？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-026-71722-3>)
- 把淺部非彈性耗散加入模型，能否同時降低高頻輻射並保有大滑移？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-026-71722-3>)

## 重現研究設計：從局部核算到原文檢驗 · 東北外海地震

輸入：Zenodo 17382787 的情境輸入、SeisSol 1.2.0 修訂 8cddb43c、日本 GSI 與 K-NET 觀測。完整三維模擬需要平行運算資源。

1. 先以 Python 3 執行隨附的 check.py，核對本頁算例。以下為延伸實作設計。
2. 固定網格與材料，讀取優選模型沿傾向的牽引力和滑速。
3. 比較保留及延緩強度恢復的情境，記錄每次停滑與再啟動。
4. 在不同滑速閾值和網格下計數脈衝，檢查結果收斂。
5. 分別計算最終位移殘差、震矩率和淺部高頻輻射，避免只依滑移峰值選模。

基線：圖 2–7 與模擬參數。2011 年東北外海地震的優選三維模擬在下傾方向形成可重啟的短脈衝，上傾方向則出現較持續的滑動。

診斷：
- 在不同滑速閾值和網格下計數脈衝，檢查結果收斂。
- 分別計算最終位移殘差、震矩率和淺部高頻輻射，避免只依滑移峰值選模。

交付：
- 東北外海地震的參數、單位與輸入版本表
- 圖 2–7 與模擬參數的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：對兩組自訂滑速時間序列做梯形積分，檢驗相同總滑移對應不同時序。 其餘研究流程尚待執行。
預期用途：對兩組自訂滑速時間序列做梯形積分，檢驗相同總滑移對應不同時序。 程式輸出 one pulse 4.0 m, two pulses 4.0 m。

## 已執行的數值核對

對兩組自訂滑速時間序列做梯形積分，檢驗相同總滑移對應不同時序。 程式輸出 one pulse 4.0 m, two pulses 4.0 m。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-024/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-024/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-026-71722-3>) 先看圖 2–7 與模擬參數，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13323747/>) 對照署名、方法與圖說。固定網格與材料，讀取優選模型沿傾向的牽引力和滑速。
- [3](<https://doi.org/10.1126/science.1207020>) 追溯主文的背景文獻「Shallow Dynamic Overshoot and Energetic Deep Rupture in the 2011 M w 9.0 Tohoku-Oki Earthquake」。
- [4](<https://doi.org/10.1126/science.1243485>) 追溯主文的背景文獻「Low Coseismic Shear Stress on the Tohoku-Oki Megathrust Determined from Laboratory Experiments」。

## 參考文獻

[1] Jeremy Wing Ching Wong, Alice-Agnes Gabriel, Wenyuan Fan. Dynamic restrengthening and fault heterogeneity explain megathrust earthquake complexity. 2026. Nature Communications 原始研究. https://doi.org/10.1038/s41467-026-71722-3
DOI: 10.1038/s41467-026-71722-3
查核範圍：查讀期刊全文的研究設計、圖 2–7 與模擬參數與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。

[2] Jeremy Wing Ching Wong, Alice-Agnes Gabriel, Wenyuan Fan. 作者與機構署名 · Dynamic restrengthening and fault heterogeneity explain megathrust earthquake complexity. 2026. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC13323747/
DOI: 10.1038/s41467-026-71722-3
查核範圍：依 XML 作者標記對照機構編號。Alice-Agnes Gabriel 的作者隸屬包含 LMU 地球與環境科學系。論文以日本東北外海地震為研究對象。

[3] Satoshi Ide, Annemarie Baltay, Gregory C. Beroza. Shallow Dynamic Overshoot and Energetic Deep Rupture in the 2011 M w 9.0 Tohoku-Oki Earthquake. 2011. Science · 延伸文獻. https://doi.org/10.1126/science.1207020
DOI: 10.1126/science.1207020
查核範圍：由主文參考資料第 3 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Kohtaro Ujiie, Hanae Tanaka, Tsubasa Saito, Akito Tsutsumi 等. Low Coseismic Shear Stress on the Tohoku-Oki Megathrust Determined from Laboratory Experiments. 2013. Science · 延伸文獻. https://doi.org/10.1126/science.1243485
DOI: 10.1126/science.1243485
查核範圍：由主文參考資料第 26 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[5] Jeremy Wing Ching Wong, Alice-Agnes Gabriel, Wenyuan Fan. 東北外海動力破裂情境參數. 頁面未標年份. 論文所列公開入口. https://zenodo.org/records/17382787
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。

[6] . SeisSol 動力破裂求解器. 頁面未標年份. 論文所列公開入口. https://github.com/SeisSol/SeisSol
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。


---

# 為何週期 8.7 年的恆星 S301 能幫助測量銀河中心黑洞的自旋？

Discovery of a star sensitive to the spin of Sagittarius A*

學門：P06, E05, X06
機構：慕尼黑大學（LMU）
關係：GRAVITY 合作團隊作者 A. Burkert 與 J. Stadler 等列 LMU 物理學院大學天文臺。研究結合歐洲南方天文臺的干涉觀測。
機構 ni2026-105：GRAVITY 合作團隊作者 A. Burkert 與 J. Stadler 等列 LMU 物理學院大學天文臺。研究結合歐洲南方天文臺的干涉觀測。 [1](<https://doi.org/10.1038/s41586-026-10894-w>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13558046/>)
狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-05

## 研究問題

為何週期 8.7 年的恆星 S301 能幫助測量銀河中心黑洞的自旋？

團隊辨識出暗星 S301，週期約 8.7 年。兩個軌道朝向的擬合偏心率約為 0.9832 和 0.9821。 S301 軌道極扁長，近心點附近速度約為光速的 8%。黑洞自旋拖曳參考系，會改變軌道平面方向。多期天體位置配合徑向速度，可把這個小效應和較大的質量進動分開。

## 前沿意義

兩種軌道朝向都能描述部分投影資料，未來光譜和其他恆星給出的質量先驗會影響自旋可辨識性。

## 先備理論

- 克卜勒軌道
- 後牛頓展開
- 天體測量

## 形式系統

```text
ΔΩ_LT≈4πχ(r_g/p)^(3/2)
```

- a 是物理半長軸，e 是偏心率，p=a(1−e²)，r_g=GM/c²，R_S=2r_g。
- χ=cJ/(GM²) 為無因次自旋，Ω 是以自旋軸為基準的升交點經度。

假設：
- 測試粒子近似，先忽略擴展質量。
- 弱場、線性自旋。實際天球位移另依自旋方向與視線投影。

把平均拖曳角速度 2GJ/[c²a³(1−e²)^(3/2)] 乘週期，得到對偏心率更敏感的尺度。

## 核心理論推導

### 1. 先用週期估長度

```text
a³≈GMT²/(4π²)
```

以 430 萬太陽質量和 8.7 年估得約 688 天文單位。這一步可與角尺度和距離做交叉檢驗。 [1](<https://doi.org/10.1038/s41586-026-10894-w>)

成立條件：測試粒子近似，先忽略擴展質量。

### 2. 把近心距換成重力尺度

```text
r_p=a(1−e)，p=r_p(1+e)
```

以 e=0.9832 估得 r_p 約 11.6 天文單位。高偏心率使微小的 e 誤差被放大。 [1](<https://doi.org/10.1038/s41586-026-10894-w>)

成立條件：用取整後的共同質量與週期，只示範其中一個分支。

### 3. 以能量守恆核對峰速

```text
v_p²=GM(2/r_p−1/a)=GM(1+e)/r_p
```

由 vis-viva 式得每秒約 2.5 萬公里，可量化高階相對論項的敏感度。 [1](<https://doi.org/10.1038/s41586-026-10894-w>)

成立條件：牛頓速度只作量級核對，觀測頻移另含重力與投影。

### 4. 估計非旋轉質量的進動

```text
Δω_S=6πr_g/p
```

球對稱時，主階修正轉動軌道面內的近心方向。 [1](<https://doi.org/10.1038/s41586-026-10894-w>)

成立條件：一階後牛頓近似，每軌道以弧度計。

### 5. 比較拖曳造成的節點進動

```text
ΔΩ_LT≈4πχ(r_g/p)^(3/2)
```

把平均拖曳角速度 2GJ/[c²a³(1−e²)^(3/2)] 乘週期，得到對偏心率更敏感的尺度。 [1](<https://doi.org/10.1038/s41586-026-10894-w>)

成立條件：弱場、線性自旋。實際天球位移另依自旋方向與視線投影。

## 證據與結果

團隊辨識出暗星 S301，週期約 8.7 年。兩個軌道朝向的擬合偏心率約為 0.9832 和 0.9821。 [1](<https://doi.org/10.1038/s41586-026-10894-w>)

證據閱讀範圍：full-text
限制：幾何分支及銀河中心參考系誤差需保留在聯合推斷中。

作者推估近心距約為 136 或 142 個史瓦西半徑，峰速約 25,000 km/s，因而對自旋敏感。 [1](<https://doi.org/10.1038/s41586-026-10894-w>)

證據閱讀範圍：full-text
限制：這些數字描述軌道與量測潛力，黑洞自旋值仍待多期觀測約束。

## 方法

- 先用週期估長度
- 以能量守恆核對峰速
- 比較拖曳造成的節點進動

## 未解問題

- 若允許分布式暗質量和鄰星擾動，哪幾個觀測時段最能縮小自旋方向的可信區間？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-026-10894-w>)
- 僅新增一次高精度徑向速度時，何時最有助於判別兩個朝向？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-026-10894-w>)

## 重現研究設計：從局部核算到原文檢驗 · 銀河中心黑洞自旋

輸入：圖 2 天球位置、延伸表 2 的兩組軌道解及論文列出的 ESO 觀測計畫。

1. 先以 Python 3 執行隨附的 check.py，核對本頁算例。以下為延伸實作設計。
2. 固定單位並各自保留兩個軌道分支，核對近心距和峰速。
3. 分別擬合史瓦西及加入線性自旋的軌道，傳播中心位置共變異。
4. 加入其他恆星的質量與距離先驗，檢查分支權重改變。
5. 依觀測年份比較兩模型在天球與視向速度上的預測差和儀器誤差。

基線：圖 1–3 與延伸資料表 2。團隊辨識出暗星 S301，週期約 8.7 年。兩個軌道朝向的擬合偏心率約為 0.9832 和 0.9821。

診斷：
- 加入其他恆星的質量與距離先驗，檢查分支權重改變。
- 依觀測年份比較兩模型在天球與視向速度上的預測差和儀器誤差。

交付：
- 銀河中心黑洞自旋的參數、單位與輸入版本表
- 圖 1–3 與延伸資料表 2的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：取原文其中一個分支的取整參數，用克卜勒近似重算近心距、峰速及單位自旋下的主階節點進動。 其餘研究流程尚待執行。
預期用途：取原文其中一個分支的取整參數，用克卜勒近似重算近心距、峰速及單位自旋下的主階節點進動。 程式輸出 rp 136.13 Rs, speed 25586 km/s, node 0.0574 deg/orbit for unit spin。

## 已執行的數值核對

取原文其中一個分支的取整參數，用克卜勒近似重算近心距、峰速及單位自旋下的主階節點進動。 程式輸出 rp 136.13 Rs, speed 25586 km/s, node 0.0574 deg/orbit for unit spin。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-025/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-025/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41586-026-10894-w>) 先看圖 1–3 與延伸資料表 2，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13558046/>) 對照署名、方法與圖說。固定單位並各自保留兩個軌道分支，核對近心距和峰速。
- [3](<https://doi.org/10.1051/0004-6361/201833718>) 追溯主文的背景文獻「Detection of the gravitational redshift in the orbit of the star S2 near the Galactic centre massive black hole」。
- [4](<https://doi.org/10.1051/0004-6361/202037813>) 追溯主文的背景文獻「Detection of the Schwarzschild precession in the orbit of the star S2 near the Galactic centre massive black hole」。

## 參考文獻

[1] GRAVITY Collaboration, K. Abd El Dayem, R. Abuter, N. Aimar, P. Amaro-Seoane 等. Discovery of a star sensitive to the spin of Sagittarius A*. 2026. Nature 原始研究. https://doi.org/10.1038/s41586-026-10894-w
DOI: 10.1038/s41586-026-10894-w
查核範圍：查讀期刊全文的研究設計、圖 1–3 與延伸資料表 2與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。

[2] GRAVITY Collaboration, K. Abd El Dayem, R. Abuter, N. Aimar, P. Amaro-Seoane 等. 作者與機構署名 · Discovery of a star sensitive to the spin of Sagittarius A*. 2026. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC13558046/
DOI: 10.1038/s41586-026-10894-w
查核範圍：依 XML 作者標記對照機構編號。GRAVITY 合作團隊作者 A. Burkert 與 J. Stadler 等列 LMU 物理學院大學天文臺。研究結合歐洲南方天文臺的干涉觀測。

[3] GRAVITY Collaboration, R. Abuter, A. Amorim, N. Anugu 等. Detection of the gravitational redshift in the orbit of the star S2 near the Galactic centre massive black hole. 2018. Astronomy & Astrophysics · 延伸文獻. https://doi.org/10.1051/0004-6361/201833718
DOI: 10.1051/0004-6361/201833718
查核範圍：由主文參考資料第 6 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] GRAVITY Collaboration, R. Abuter, A. Amorim, M. Bauböck 等. Detection of the Schwarzschild precession in the orbit of the star S2 near the Galactic centre massive black hole. 2020. Astronomy & Astrophysics · 延伸文獻. https://doi.org/10.1051/0004-6361/202037813
DOI: 10.1051/0004-6361/202037813
查核範圍：由主文參考資料第 8 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。


---

# 歐洲造林為何可能讓盛夏升溫，改變樹種後又可能降溫？

Conversion from coniferous to broadleaved trees can make European forests more climate-effective

學門：E03, X04, L04
機構：慕尼黑大學（LMU）
關係：Meri Räty、Julia Pongratz 列 LMU。研究以歐洲區域氣候情境評估森林組成的生物地球物理效應。
機構 ni2026-105：Meri Räty、Julia Pongratz 列 LMU。研究以歐洲區域氣候情境評估森林組成的生物地球物理效應。 [1](<https://doi.org/10.1038/s41467-025-64580-y>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12572288/>)
狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-05

## 研究問題

歐洲造林為何可能讓盛夏升溫，改變樹種後又可能降溫？

在作者區域模式中，僅把現有林地的針葉改為闊葉，歐洲大陸型區域七月日最高近地氣溫的月平均約降低 0.6 °C。 樹冠會改變反射率、蒸散及近地面湍流。在相同面積下換樹種，吸收的短波和分配到潛熱的比例都可能改變。估計降溫時要指定區域、季節與溫度量測高度。

## 前沿意義

地表溫度與人體所在的兩公尺氣溫甚至可能反向變動。將兩者混用，會改變對森林調節熱極端的判讀。

## 先備理論

- 地表能量平衡
- 區域氣候模式
- 情境差分

## 形式系統

```text
(T_B−T₀)−(T_A−T₀)=T_B−T_A≈−1.0 °C
```

- S↓ 是入射短波，α 是反射率，R_n 是淨輻射。
- H、LE、G 分別是感熱、潛熱和地表儲熱或向下導熱項。

假設：
- 使用同一時間窗與通量正方向。
- 相同地區、月份、變數與權重，數字來自已取整的模式摘要。

將摘要的 −0.7 與 +0.3 相減，可得兩情境之差。只轉換既有林地的 −0.6 對應另一組比較。

## 核心理論推導

### 1. 拆解短波吸收

```text
S_net=(1−α)S↓
```

相同日照下反射率升高會減少吸收，雲量改變也會改變 S↓。 [1](<https://doi.org/10.1038/s41467-025-64580-y>)

成立條件：使用同一時間窗與通量正方向。

### 2. 寫出情境間的一階差

```text
ΔS_net≈(1−α)ΔS↓−S↓Δα
```

把短波變化分成大氣入射和地表反射兩項，完整差另有乘積修正。 [1](<https://doi.org/10.1038/s41467-025-64580-y>)

成立條件：兩個擾動乘積夠小，或另行記帳。

### 3. 把輻射差分配到通量

```text
ΔH=ΔR_n−ΔLE−ΔG
```

即使吸收增加，只要更多能量轉入蒸散，感熱也可能下降。 [1](<https://doi.org/10.1038/s41467-025-64580-y>)

成立條件：時間平均後能量近似閉合，儲熱併入 G。

### 4. 辨認地表與空氣溫差

```text
H≈ρ c_p (T_s−T_a)/r_a
```

樹冠粗糙度會改變空氣動力阻力 r_a，因此同一感熱變化可對應不同垂直溫差。 [1](<https://doi.org/10.1038/s41467-025-64580-y>)

成立條件：簡化整體傳輸模型，輻射地表溫度和空氣動力溫度可能有差異。

### 5. 以共用基準消去參考場

```text
(T_B−T₀)−(T_A−T₀)=T_B−T_A≈−1.0 °C
```

將摘要的 −0.7 與 +0.3 相減，可得兩情境之差。只轉換既有林地的 −0.6 對應另一組比較。 [1](<https://doi.org/10.1038/s41467-025-64580-y>)

成立條件：相同地區、月份、變數與權重，數字來自已取整的模式摘要。

## 證據與結果

在作者區域模式中，僅把現有林地的針葉改為闊葉，歐洲大陸型區域七月日最高近地氣溫的月平均約降低 0.6 °C。 [1](<https://doi.org/10.1038/s41467-025-64580-y>)

證據閱讀範圍：full-text
限制：結果依賴模式邊界、土地覆蓋與水分供應情境。

摘要報告相同區域與月份的兩個造林相關情境，相對基準的溫差從約 +0.3 °C 變為 −0.7 °C。 [1](<https://doi.org/10.1038/s41467-025-64580-y>)

證據閱讀範圍：full-text
限制：此情境差涵蓋不同土地配置，不能直接當成每公頃效益，也未包含全部碳循環回饋。

## 方法

- 拆解短波吸收
- 把輻射差分配到通量
- 以共用基準消去參考場

## 未解問題

- 在土壤水分接近耗盡的年份，闊葉林的蒸散優勢是否消失？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-025-64580-y>)
- 若同時調整樹齡結構與林地分布，哪項通量主導地表和兩公尺氣溫的反向變化？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-025-64580-y>)

## 重現研究設計：從局部核算到原文檢驗 · 森林組成

輸入：Figshare 29995021 的彙整資料與作者分析腳本。完整原始輸出需洽作者，COSMO–CLM² 模式取得受限。

1. 先以 Python 3 執行隨附的 check.py，核對本頁算例。以下為延伸實作設計。
2. 固定歐洲大陸型區域遮罩及 2025–2059 年期間。
3. 先逐日取最高兩公尺氣溫，再算七月均值及同格情境差。
4. 對照地表、兩公尺和大氣溫度，並列短波與湍流收支殘差。
5. 以年份成組重抽樣，分乾濕年比較平均降溫及反號區域。

基線：圖 2–6 的情境差與能量通量。在作者區域模式中，僅把現有林地的針葉改為闊葉，歐洲大陸型區域七月日最高近地氣溫的月平均約降低 0.6 °C。

診斷：
- 對照地表、兩公尺和大氣溫度，並列短波與湍流收支殘差。
- 以年份成組重抽樣，分乾濕年比較平均降溫及反號區域。

交付：
- 森林組成的參數、單位與輸入版本表
- 圖 2–6 的情境差與能量通量的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：核對摘要中共同基準的溫差，另用自訂短波通量檢查一階近似漏掉的交叉項。 其餘研究流程尚待執行。
預期用途：核對摘要中共同基準的溫差，另用自訂短波通量檢查一階近似漏掉的交叉項。 程式輸出 published scenario contrast -1.0 C, illustrative correction 0.15 W/m2。

## 已執行的數值核對

核對摘要中共同基準的溫差，另用自訂短波通量檢查一階近似漏掉的交叉項。 程式輸出 published scenario contrast -1.0 C, illustrative correction 0.15 W/m2。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-026/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-026/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-025-64580-y>) 先看圖 2–6 的情境差與能量通量，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12572288/>) 對照署名、方法與圖說。固定歐洲大陸型區域遮罩及 2025–2059 年期間。
- [3](<https://doi.org/10.1126/science.aad7270>) 追溯主文的背景文獻「Europe’s forest management did not mitigate climate warming」。
- [4](<https://doi.org/10.1038/s41586-018-0577-1>) 追溯主文的背景文獻「Trade-offs in using European forests to meet climate objectives」。

## 參考文獻

[1] Yi Yao, Petra Sieber, Mathias Hauser, Jonas Schwaab 等. Conversion from coniferous to broadleaved trees can make European forests more climate-effective. 2025. Nature Communications 原始研究. https://doi.org/10.1038/s41467-025-64580-y
DOI: 10.1038/s41467-025-64580-y
查核範圍：查讀期刊全文的研究設計、圖 2–6 的情境差與能量通量與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。

[2] Yi Yao, Petra Sieber, Mathias Hauser, Jonas Schwaab 等. 作者與機構署名 · Conversion from coniferous to broadleaved trees can make European forests more climate-effective. 2025. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC12572288/
DOI: 10.1038/s41467-025-64580-y
查核範圍：依 XML 作者標記對照機構編號。Meri Räty、Julia Pongratz 列 LMU。研究以歐洲區域氣候情境評估森林組成的生物地球物理效應。

[3] Kim Naudts, Yiying Chen, Matthew J. McGrath, James Ryder 等. Europe’s forest management did not mitigate climate warming. 2016. Science · 延伸文獻. https://doi.org/10.1126/science.aad7270
DOI: 10.1126/science.aad7270
查核範圍：由主文參考資料第 22 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Sebastiaan Luyssaert, Guillaume Marie, Aude Valade, Yi-Ying Chen 等. Trade-offs in using European forests to meet climate objectives. 2018. Nature · 延伸文獻. https://doi.org/10.1038/s41586-018-0577-1
DOI: 10.1038/s41586-018-0577-1
查核範圍：由主文參考資料第 23 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[5] Yi Yao, Petra Sieber, Mathias Hauser, Jonas Schwaab 等. 森林組成情境的彙整輸出. 頁面未標年份. 論文所列公開入口. https://figshare.com/articles/dataset/Yao_et_al_2025_Conversion_from_coniferous_to_broadleaved_trees_can_make_European_forests_more_climate-effective/29995021
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。

[6] . Yao 等的森林情境比較程式. 頁面未標年份. 論文所列公開入口. https://github.com/YiYao1995/Yao-et-al-2025_Conversion_from_coniferous_to_broadleaved
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。


---

# 鈣鈦礦太陽能電池經過 16 次冷熱循環仍保有 84% 效能，怎麼判斷受損來自溫差還是時間？

Perovskite solar cells with enhanced thermal fatigue resistance under extreme temperature cycling

學門：C05, P01, C03
機構：慕尼黑大學（LMU）
關係：Cem Yilmaz、Ali Buyruk 等署名 LMU 化學系。研究將界面力學量測與元件熱循環測試相連。
機構 ni2026-105：Cem Yilmaz、Ali Buyruk 等署名 LMU 化學系。研究將界面力學量測與元件熱循環測試相連。 [1](<https://doi.org/10.1038/s41467-026-70293-7>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13100044/>)
狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-05

## 研究問題

鈣鈦礦太陽能電池經過 16 次冷熱循環仍保有 84% 效能，怎麼判斷受損來自溫差還是時間？

在 −80 至 +80 °C 的試驗下，封裝且加入 DMSLA 的電池經 16 次循環保有初始效能的 84%，對照組為 79%。 玻璃與吸收層的熱膨脹係數不同，溫度改變會在薄膜累積應變。若只增加循環次數，總暴露時間也會增加。要分辨循環疲勞與時間老化，必須在相同總時間下改變循環數，並量界面和晶界的損傷。

## 前沿意義

界面黏附與晶界內聚可能各自限制壽命。同片元件的多個像素共享製程，需要跨元件重複才能估計批次變異。

## 先備理論

- 薄膜彈性
- 疲勞力學
- 光電轉換

## 形式系統

```text
ΔR=0.84−0.79=0.05，損失減幅=(0.21−0.16)/0.21
```

- α_s 與 α_f 是基板及薄膜的線膨脹係數，T₀ 為無應力參考溫度。
- E、ν、h 分別為薄膜楊氏模數、蒲松比及厚度。η 表示轉換效率。

假設：
- 膨脹係數近似常數，初始完全黏合。
- 比較各自初始值正規化的同一循環終點。

保持率提高 5 個百分點，若以對照組損失為分母，損失相對減少約 23.8%。

## 核心理論推導

### 1. 求受拘束的熱應變

```text
ε_m≈(α_s−α_f)(T−T₀)
```

薄膜被厚玻璃約束時，實際伸縮與自由熱伸縮之差形成機械應變。 [1](<https://doi.org/10.1038/s41467-026-70293-7>)

成立條件：膨脹係數近似常數，初始完全黏合。

### 2. 轉換為等雙軸應力

```text
σ=E ε_m/(1−ν)
```

由平面應力胡克定律，兩個面內主應力相等，橫向耦合提高有效模數。 [1](<https://doi.org/10.1038/s41467-026-70293-7>)

成立條件：薄膜各向同性、線彈性且尚未顯著鬆弛。

### 3. 估算單位面積儲能

```text
U_A=hσε_m=hE ε_m²/(1−ν)
```

兩個面內方向各貢獻一半應力乘應變，總能量隨失配溫差平方增加。 [1](<https://doi.org/10.1038/s41467-026-70293-7>)

成立條件：裂縫只釋放部分儲能，實際能量釋放率另依幾何。

### 4. 設計時間與圈數的辨識試驗

```text
−ln(η/η₀)=a t+b N
```

若每圈時間固定，t 與 N 成比例，兩係數不可分辨。改變停留時間可打破共線性。 [1](<https://doi.org/10.1038/s41467-026-70293-7>)

成立條件：這是局部識別示意，早期快速衰退需另加非線性或分段項。

### 5. 用兩個分母表達改良

```text
ΔR=0.84−0.79=0.05，損失減幅=(0.21−0.16)/0.21
```

保持率提高 5 個百分點，若以對照組損失為分母，損失相對減少約 23.8%。 [1](<https://doi.org/10.1038/s41467-026-70293-7>)

成立條件：比較各自初始值正規化的同一循環終點。

## 證據與結果

在 −80 至 +80 °C 的試驗下，封裝且加入 DMSLA 的電池經 16 次循環保有初始效能的 84%，對照組為 79%。 [1](<https://doi.org/10.1038/s41467-026-70293-7>)

證據閱讀範圍：full-text
限制：該循環比較每條件一個元件、各六個像素。跨批次推論仍需更多獨立元件。

作者把改良與界面黏附及晶界內聚連結，並觀察到衰退集中在早期，暴露時間對結果很重要。 [1](<https://doi.org/10.1038/s41467-026-70293-7>)

證據閱讀範圍：full-text
限制：標準照明下的穩態效率與循環後的相對保持率是兩個指標，跨樣本相乘可能失真。

## 方法

- 求受拘束的熱應變
- 估算單位面積儲能
- 用兩個分母表達改良

## 未解問題

- 在相同累計熱暴露下，升降溫速率對晶界裂紋與界面剝離各有多少影響？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-026-70293-7>)
- 獨立改變界面黏附和晶界內聚後，哪一項最能預測首次循環的不可逆損失？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-026-70293-7>)

## 重現研究設計：從局部核算到原文檢驗 · 鈣鈦礦太陽能電池

輸入：圖 4、Source Data 與補充資訊中的溫程、像素效率和封裝條件。

1. 先以 Python 3 執行隨附的 check.py，核對本頁算例。以下為延伸實作設計。
2. 依元件分組，逐像素用本身初值正規化，再彙整各圈保持率。
3. 按實際溫程積分高低溫停留時間，檢查與圈數的共線性。
4. 比較早期與後期衰退斜率，另列元件內像素變異。
5. 設計總時間相同而圈數不同的跨批次對照，檢查模型外推誤差。

基線：圖 1–4 的力學與熱疲勞對照。在 −80 至 +80 °C 的試驗下，封裝且加入 DMSLA 的電池經 16 次循環保有初始效能的 84%，對照組為 79%。

診斷：
- 比較早期與後期衰退斜率，另列元件內像素變異。
- 設計總時間相同而圈數不同的跨批次對照，檢查模型外推誤差。

交付：
- 鈣鈦礦太陽能電池的參數、單位與輸入版本表
- 圖 1–4 的力學與熱疲勞對照的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：依圖 4 報告值換算總測試時間、保持率差及相對損失減幅。 其餘研究流程尚待執行。
預期用途：依圖 4 報告值換算總測試時間、保持率差及相對損失減幅。 程式輸出 about 24 h, 5.0 percentage points, relative loss reduction 23.81%。

## 已執行的數值核對

依圖 4 報告值換算總測試時間、保持率差及相對損失減幅。 程式輸出 about 24 h, 5.0 percentage points, relative loss reduction 23.81%。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-027/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-027/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-026-70293-7>) 先看圖 1–4 的力學與熱疲勞對照，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13100044/>) 對照署名、方法與圖說。依元件分組，逐像素用本身初值正規化，再彙整各圈保持率。
- [3](<https://doi.org/10.1126/sciadv.aao5616>) 追溯主文的背景文獻「Strained hybrid perovskite thin films and their impact on the intrinsic stability of perovskite solar cells」。
- [4](<https://doi.org/10.1002/adma.202300513>) 追溯主文的背景文獻「Perovskite Grain‐Boundary Manipulation Using Room‐Temperature Dynamic Self‐Healing “Ligaments” for Developing Highly Stable Flexible Perovskite Solar Cells with 23.8% Efficiency」。

## 參考文獻

[1] Cem Yilmaz, Ali Buyruk, Yating Shi, Sergej Levashov 等. Perovskite solar cells with enhanced thermal fatigue resistance under extreme temperature cycling. 2026. Nature Communications 原始研究. https://doi.org/10.1038/s41467-026-70293-7
DOI: 10.1038/s41467-026-70293-7
查核範圍：查讀期刊全文的研究設計、圖 1–4 的力學與熱疲勞對照與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。

[2] Cem Yilmaz, Ali Buyruk, Yating Shi, Sergej Levashov 等. 作者與機構署名 · Perovskite solar cells with enhanced thermal fatigue resistance under extreme temperature cycling. 2026. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC13100044/
DOI: 10.1038/s41467-026-70293-7
查核範圍：依 XML 作者標記對照機構編號。Cem Yilmaz、Ali Buyruk 等署名 LMU 化學系。研究將界面力學量測與元件熱循環測試相連。

[3] Jingjing Zhao, Yehao Deng, Haotong Wei, Xiaopeng Zheng 等. Strained hybrid perovskite thin films and their impact on the intrinsic stability of perovskite solar cells. 2017. Science Advances · 延伸文獻. https://doi.org/10.1126/sciadv.aao5616
DOI: 10.1126/sciadv.aao5616
查核範圍：由主文參考資料第 4 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Ziyuan Chen, Qinrong Cheng, Haiyang Chen, Yeyong Wu 等. Perovskite Grain‐Boundary Manipulation Using Room‐Temperature Dynamic Self‐Healing “Ligaments” for Developing Highly Stable Flexible Perovskite Solar Cells with 23.8% Efficiency. 2023. Advanced Materials · 延伸文獻. https://doi.org/10.1002/adma.202300513
DOI: 10.1002/adma.202300513
查核範圍：由主文參考資料第 20 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。


---

# 星系棒每年送進約六百個太陽質量，足夠補上新生恆星消耗的氣體嗎？

Large gas inflow driven by a matured galactic bar in the early Universe

學門：E05, P01, M07
機構：東京大學
關係：論文署名的Kotaro Kohno來自東京大學天文學教育研究中心及早期宇宙研究中心。第一作者 Huang 署名日本國立天文台與名古屋大學。
機構 ni2026-016：論文署名的Kotaro Kohno來自東京大學天文學教育研究中心及早期宇宙研究中心。第一作者 Huang 署名日本國立天文台與名古屋大學。 [1](<https://doi.org/10.1038/s41586-025-08914-2>) [2](<https://www.s.u-tokyo.ac.jp/en/press/10799/>)
狀態：已核算指定推論。核對棒區質量收支的中央值與上下端點
查核：2026-12-05

## 研究問題

J0107a 的氣體流入率與恆星形成率接近，為什麼仍難判定中心能長期維持星暴？

在紅移 2.467 的棒旋星系，氣體的位置決定了引力矩在方位平均後還剩多少。把論文的流入率誤差帶進氣體收支，連正負號都有可能改變。

## 前沿意義

速度場可以同時含閉合橢圓軌道與真正的徑向輸運。若只挑一條視線，往返運動很容易被誤認為持續流入。

## 先備理論

- 柱座標力矩
- 質量連續方程
- 譜線面亮度

## 形式系統

```text
Ṁin = −2πR Σ̄ ⟨vR⟩Σ
```

- R 為半徑
- Σ 為氣體面密度
- j 為單位質量角動量

假設：
- 薄盤且已去投影
- 時間平均後用準圓軌道近似徑向漂移

將圓周上每一段向內的質量通量相加，向中心輸送定義為正。

## 核心理論推導

### 1. 從勢求局部扭矩

```text
τz = R Fφ = −∂Φ/∂φ
```

棒造成非軸對稱勢，同一半徑可同時有正負力矩。 [1](<https://doi.org/10.1038/s41586-025-08914-2>) [3](<https://arxiv.org/abs/2511.16078>)

成立條件：Φ 是單位質量的盤面引力勢。

### 2. 以氣體加權

```text
⟨τ⟩Σ = ∫Στ dφ / ∫Σ dφ
```

若每個方位氣體一樣多，週期勢的導數積分為零。偏離棒軸的密度峰讓力矩留下淨值。 [1](<https://doi.org/10.1038/s41586-025-08914-2>) [3](<https://arxiv.org/abs/2511.16078>)

成立條件：環帶取樣完整，面亮度已轉為質量。

### 3. 將角動量損失換成漂移

```text
dj/dt ≈ (dj/dR)vR = ⟨τ⟩Σ
```

平坦旋轉曲線給 j=Rvc，所以負扭矩對應負的平均徑向速度。 [1](<https://doi.org/10.1038/s41586-025-08914-2>) [3](<https://arxiv.org/abs/2511.16078>)

成立條件：忽略勢的顯含時項及壓力輸運，dj/dR 為正。

### 4. 沿圓周積分

```text
Ṁin = −R∫ΣvR dφ
```

氣體面密度大時，相同的漂移速度也能產生很大的流率。 [1](<https://doi.org/10.1038/s41586-025-08914-2>) [3](<https://arxiv.org/abs/2511.16078>)

成立條件：取固定半徑，向外速度為正。

### 5. 建立氣體帳目

```text
dMg/dt = Ṁin − SFR − Ṁout + Ṁreturn
```

恆星形成會消耗氣體，恆星質量回饋又把一部分送回。 [1](<https://doi.org/10.1038/s41586-025-08914-2>) [3](<https://arxiv.org/abs/2511.16078>)

成立條件：只計所選區域，所有項的單位為質量除以時間。

### 6. 檢查符號穩定性

```text
579 − 500 = 79，405 − 500 = −95
```

固定恆星形成率且先令外流和回饋為零，僅流入率下端就讓餘額轉負。 [1](<https://doi.org/10.1038/s41586-025-08914-2>) [3](<https://arxiv.org/abs/2511.16078>)

成立條件：這是條件式端點，未傳播恆星形成率的不確定度。

## 證據與結果

團隊用近紅外與中性碳分布估計勢及氣體權重，棒區淨引力矩支持向內輸運。 [1](<https://doi.org/10.1038/s41586-025-08914-2>) [3](<https://arxiv.org/abs/2511.16078>)

證據閱讀範圍：full-text
限制：質光比、盤傾角和氣體示蹤轉換都進入力矩圖。

作者估計流入率為每年 579 個太陽質量，上下偏差 +188 和 −174，棒區恆星形成率約 500。 [1](<https://doi.org/10.1038/s41586-025-08914-2>) [3](<https://arxiv.org/abs/2511.16078>)

證據閱讀範圍：full-text
限制：這兩個估計的空間孔徑、時間尺度和系統誤差不同。

## 方法

- 把兩張質量示蹤圖旋至相同盤面與波束。
- 從恆星分布求平面勢梯度，逐像素計算扭矩。
- 以氣體質量作環帶加權，與旋轉曲線梯度合併。

## 未解問題

- 將棒長、盤傾角與氣體質量轉換係數一起抽樣後，有多少半徑仍保持淨負力矩？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-025-08914-2>) [3](<https://arxiv.org/abs/2511.16078>)
- 若中心外流與盤內恆星形成同時消耗氣體，哪些半徑還能穩定向核心供氣？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-025-08914-2>) [3](<https://arxiv.org/abs/2511.16078>) [4](<https://www.nao.ac.jp/en/news/science/2025/20250522-alma.html>)

## 重現研究設計：核對棒區質量收支的中央值與上下端點

輸入：作者稿圖 2 前後的 579、+188、−174 與約 500，單位均為太陽質量／年。延伸分析需校準後的影像及譜線立方體。

1. 把兩張質量示蹤圖旋至相同盤面與波束。
2. 從恆星分布求平面勢梯度，逐像素計算扭矩。
3. 以氣體質量作環帶加權，與旋轉曲線梯度合併。
4. 把推得的流量和相同孔徑下的恆星形成率比較。

基線：先固定形成率，略去回饋及外流。

診斷：
- 以軸對稱假圖驗證淨力矩趨近零。
- 改動棒位置角，檢查輸運符號。

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。Net supply (solar masses/year): [-95, 79, 267] ratios: [0.81, 1.158, 1.534]
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：中央值比率 1.158，固定分母時端點約 0.81、1.534。

## 已執行的數值核對

核對棒區質量收支的中央值與上下端點

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-028/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-028/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://www.s.u-tokyo.ac.jp/en/press/10799/>) 論文署名的Kotaro Kohno來自東京大學天文學教育研究中心及早期宇宙研究中心。第一作者 Huang 署名日本國立天文台與名古屋大學。
- [1](<https://doi.org/10.1038/s41586-025-08914-2>) 核對作者稿前兩節、圖 2 的力矩說明、含誤差的流入率與棒區恆星形成率。
- [3](<https://arxiv.org/abs/2511.16078>) 讀圖 2 前後的角動量、氣體面密度與質量流率，注意摘要將數值取整。
- [4](<https://www.nao.ac.jp/en/news/science/2025/20250522-alma.html>) 比對 ALMA 的氣體示蹤與 JWST 恆星棒形態，各自提供不同資訊。

## 參考文獻

[1] Shuo Huang, Ryohei Kawabe, Hideki Umehata, Kotaro Kohno, Yoichi Tamura, Toshiki Saito. Large gas inflow driven by a matured galactic bar in the early Universe. 2025. Nature 原始研究. https://doi.org/10.1038/s41586-025-08914-2
DOI: 10.1038/s41586-025-08914-2
查核範圍：核對作者稿前兩節、圖 2 的力矩說明、含誤差的流入率與棒區恆星形成率。

[2] 東京大學. A fierce storm in a giant barred spiral galaxy 11 billion years ago. 2025. 校方研究說明. https://www.s.u-tokyo.ac.jp/en/press/10799/
DOI: 未提供
查核範圍：論文署名的Kotaro Kohno來自東京大學天文學教育研究中心及早期宇宙研究中心。第一作者 Huang 署名日本國立天文台與名古屋大學。

[3] Shuo Huang, Ryohei Kawabe, Hideki Umehata, Kotaro Kohno, Yoichi Tamura, Toshiki Saito. Large gas inflow driven by a matured galactic bar in the early Universe. 2025. 同篇作者稿. https://arxiv.org/abs/2511.16078
DOI: 未提供
查核範圍：讀圖 2 前後的角動量、氣體面密度與質量流率，注意摘要將數值取整。

[4] 日本國立天文台. ALMA Measures Evolution of Monster Barred Spiral Galaxy. 2025. 機構說明. https://www.nao.ac.jp/en/news/science/2025/20250522-alma.html
DOI: 未提供
查核範圍：比對 ALMA 的氣體示蹤與 JWST 恆星棒形態，各自提供不同資訊。


---

# 宇宙葡萄星系的氣體平順旋轉，為什麼還能碎裂成至少十五個恆星形成團塊？

Primordial rotating disk composed of at least 15 dense star-forming clumps at cosmic dawn

學門：E05, M07, P01
機構：東京大學
關係：東京大學天文學教育研究中心的 Kotaro Kohno 與 Kazuhiro Shimasaku 參與跨國合作，運用引力透鏡、JWST 與 ALMA 研究同一星系。
機構 ni2026-016：東京大學天文學教育研究中心的 Kotaro Kohno 與 Kazuhiro Shimasaku 參與跨國合作，運用引力透鏡、JWST 與 ALMA 研究同一星系。 [1](<https://doi.org/10.1038/s41550-025-02592-w>) [2](<https://www.s.u-tokyo.ac.jp/en/press/10891/>)
狀態：已核算指定推論。從作者稿的 Q 範圍計算薄盤線性增長率
查核：2026-12-05

## 研究問題

一個規則旋轉的星系盤，如何同時容許局部自重使氣體碎裂？

把盤面擾動分成不同波長。長波受到旋轉穩定，短波受到壓力穩定。若兩者之間出現增長帶，整體速度梯度平滑也能伴隨細碎亮斑。

## 前沿意義

透鏡放大會同時改變有效解析度與團塊可見度。要把結構和盤失穩連起來，必須讓同一源的多幅像在共同的透鏡模型下吻合。

## 先備理論

- 流體擾動
- 傅立葉模態
- 本輪頻率

## 形式系統

```text
ω² = κ² − 2πGΣk + c²k²，k>0
```

- κ 是本輪頻率
- Σ 是面密度
- c 是有效速度彌散
- k 是徑向波數

假設：
- 軸對稱局部擾動
- 薄而單一的流體盤，使用常數有效壓力係數

三項各代表旋轉回復、自重吸引、壓力回復，負的平方頻率意味著指數成長解。

## 核心理論推導

### 1. 線性化守恆式

```text
ωδΣ = kΣδu
```

平面波 exp[i(kR−ωt)] 將連續方程轉為代數關係。 [1](<https://doi.org/10.1038/s41550-025-02592-w>) [4](<https://doi.org/10.1093/mnras/130.2.97>)

成立條件：背景量在一個波長內變化很慢。

### 2. 求盤面擾動勢

```text
δΦ(0) = −2πGδΣ/k
```

盤外解隨高度按 exp(−k abs(z)) 衰減，跨過薄盤的法向導數跳躍為 4πGδΣ。 [1](<https://doi.org/10.1038/s41550-025-02592-w>) [4](<https://doi.org/10.1093/mnras/130.2.97>)

成立條件：質量集中於 z=0。

### 3. 消去方位速度

```text
(ω²−κ²)δu = ωk(c²δΣ/Σ + δΦ)
```

徑向與方位的科氏耦合留下本輪項。代回前兩式即得色散關係。 [1](<https://doi.org/10.1038/s41550-025-02592-w>) [4](<https://doi.org/10.1093/mnras/130.2.97>)

成立條件：忽略黏滯與磁場，線性壓力擾動。

### 4. 找最易失穩的尺度

```text
k* = πGΣ/c²，ω²min = κ² − (πGΣ/c)²
```

對 k 微分，正的二階導數保證這是極小值。 [1](<https://doi.org/10.1038/s41550-025-02592-w>) [4](<https://doi.org/10.1093/mnras/130.2.97>)

成立條件：c>0，局部模型可解析該尺度。

### 5. 將增長率無因次化

```text
Q = κc/(πGΣ)，γ/κ = √(Q⁻²−1)
```

Q 小於一時令 ω=iγ。代入 0.2 和 0.3 得 4.90 和 3.18，可看出有效速度彌散如何限制增長。 [1](<https://doi.org/10.1038/s41550-025-02592-w>) [3](<https://arxiv.org/abs/2402.18543>) [4](<https://doi.org/10.1093/mnras/130.2.97>)

成立條件：只描述線性早期。厚盤會削弱短波自重。

## 證據與結果

紅移 6.072 的 Cosmic Grapes 經重建有至少 15 個緻密恆星形成區，冷氣體仍呈有序旋轉。 [1](<https://doi.org/10.1038/s41550-025-02592-w>) [2](<https://www.s.u-tokyo.ac.jp/en/press/10891/>) [3](<https://arxiv.org/abs/2402.18543>)

證據閱讀範圍：abstract
限制：團塊數是目前解析度下的下限，需辨識同一源的多重像。

作者稿報告 Q 約 0.2–0.3，並列出約 10–60 pc 的有效半徑。 [1](<https://doi.org/10.1038/s41550-025-02592-w>) [3](<https://arxiv.org/abs/2402.18543>)

證據閱讀範圍：abstract
限制：氣體質量轉換、厚度及波束展寬會改變 Q。有效半徑也可能隨重建版本調整。

## 方法

- 對每個透鏡像擬合共同的源平面亮度模型。
- 把旋轉場與彌散場先卷積波束再擬合。
- 從旋轉曲線求 κ，按環帶估計 Σ 及 Q。

## 未解問題

- 把模擬星系經同一透鏡、噪聲和點擴散函數前向成像，能解釋多少團塊數差距？（編輯延伸提案）[1](<https://doi.org/10.1038/s41550-025-02592-w>) [2](<https://www.s.u-tokyo.ac.jp/en/press/10891/>) [3](<https://arxiv.org/abs/2402.18543>)
- 納入盤厚與恆星引力後，增長最快模態和觀測團塊間距是否仍相容？（編輯延伸提案）[1](<https://doi.org/10.1038/s41550-025-02592-w>) [3](<https://arxiv.org/abs/2402.18543>) [4](<https://doi.org/10.1093/mnras/130.2.97>)

## 重現研究設計：從作者稿的 Q 範圍計算薄盤線性增長率

輸入：程式採 Q=0.2 與 0.3。影像重建另需各透鏡像、放大矩陣與氣體速度立方體。

1. 對每個透鏡像擬合共同的源平面亮度模型。
2. 把旋轉場與彌散場先卷積波束再擬合。
3. 從旋轉曲線求 κ，按環帶估計 Σ 及 Q。
4. 將最快模態波長和源平面團塊間距比較。

基線：比較無厚度的單組分氣體盤與具有有限尺度高的盤。

診斷：
- 保留一幅像做預測檢驗。
- 改用有限厚度自重因子，觀察短波端移動。

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。Q=0.2, growth/kappa=4.89898
Q=0.3, growth/kappa=3.17980
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：理想薄盤模型給 γ/κ 約 3.18–4.90。

## 已執行的數值核對

從作者稿的 Q 範圍計算薄盤線性增長率

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-029/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-029/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://www.s.u-tokyo.ac.jp/en/press/10891/>) 東京大學天文學教育研究中心的 Kotaro Kohno 與 Kazuhiro Shimasaku 參與跨國合作，運用引力透鏡、JWST 與 ALMA 研究同一星系。
- [1](<https://doi.org/10.1038/s41550-025-02592-w>) 核對期刊摘要、作者稿摘要與校方說明。以下 Q 範圍採作者稿的薄盤估計。
- [3](<https://arxiv.org/abs/2402.18543>) 核對源平面的團塊數量、半光半徑與 Toomre 參數估計。
- [4](<https://doi.org/10.1093/mnras/130.2.97>) 對照旋轉自重盤穩定性。下列為忽略垂向厚度的局部流體極限。

## 參考文獻

[1] Seiji Fujimoto 等. Primordial rotating disk composed of at least 15 dense star-forming clumps at cosmic dawn. 2025. Nature Astronomy 原始研究. https://doi.org/10.1038/s41550-025-02592-w
DOI: 10.1038/s41550-025-02592-w
查核範圍：核對期刊摘要、作者稿摘要與校方說明。以下 Q 範圍採作者稿的薄盤估計。

[2] 東京大學. The galaxy was grainier than expected just after birth.. 2025. 校方研究說明. https://www.s.u-tokyo.ac.jp/en/press/10891/
DOI: 未提供
查核範圍：東京大學天文學教育研究中心的 Kotaro Kohno 與 Kazuhiro Shimasaku 參與跨國合作，運用引力透鏡、JWST 與 ALMA 研究同一星系。

[3] Seiji Fujimoto 等. Primordial Rotating Disk Composed of ≥15 Dense Star-Forming Clumps at Cosmic Dawn. 2024. 同篇作者稿. https://arxiv.org/abs/2402.18543
DOI: 未提供
查核範圍：核對源平面的團塊數量、半光半徑與 Toomre 參數估計。

[4] P. Goldreich, D. Lynden-Bell. I. Gravitational Stability of Uniformly Rotating Disks. 1965. 延伸論文. https://doi.org/10.1093/mnras/130.2.97
DOI: 10.1093/mnras/130.2.97
查核範圍：對照旋轉自重盤穩定性。下列為忽略垂向厚度的局部流體極限。


---

# 看不清一條吸收線，如何限制早期宇宙的氟富集？

Upper Limit on HF(1–0) Absorption in a Dusty Star-forming Galaxy at z = 6: Constraints on Early Fluorine Enrichment

學門：E05, C04, M06
機構：東京大學
關係：東京大學理學系研究科 Akiyoshi Tsujita 與赫特福德大學 Chiaki Kobayashi 等人合作，把 ALMA 吸收線限制與化學演化模型比對。
機構 ni2026-016：東京大學理學系研究科 Akiyoshi Tsujita 與赫特福德大學 Chiaki Kobayashi 等人合作，把 ALMA 吸收線限制與化學演化模型比對。 [1](<https://doi.org/10.3847/2041-8213/ae36a2>) [2](<https://www.s.u-tokyo.ac.jp/en/press/11077/>)
狀態：已核算指定推論。核對觀測頻率、兩種速度窗的訊噪比與柱密度比
查核：2026-12-05

## 研究問題

同一星系的氟化氫譜線，為何可以讀出 2.2σ 與 5.7σ，作者最後仍報上限？

預先決定的氣體速度窗與依吸收訊號選出的窄窗，對隨機起伏的敏感度不同。先追溯選窗規則，再把保守上限換成氟化氫與分子氫的柱密度比。

## 前沿意義

這個年輕星系有助區分大質量恆星和晚期恆星的富集貢獻。從視線吸收到整體元素產額，還要處理前景覆蓋與氣體幾何。

## 先備理論

- 輻射轉移
- 光學深度
- 雜訊共變異

## 形式系統

```text
R = N(HF)/N(H₂)
```

- N 是柱密度
- fc 是覆蓋因子
- τ 是光學深度

假設：
- 吸收前景的發射可略
- 將 HF 視為大多佔據基態

以單位面積積分的分子數比較兩種分子，分子與分母都仰賴不同的示蹤。

## 核心理論推導

### 1. 定位頻率

```text
νobs=1232.48/(1+6.024) GHz
```

用先驗紅移定位到約 175.47 GHz，再以相對速度積分。 [1](<https://doi.org/10.3847/2041-8213/ae36a2>)

成立條件：忽略紅移估計誤差。

### 2. 積分通量並傳播方差

```text
F = Σ wi Si，Var(F)=wᵀCw
```

權重包含通道寬度，重採樣後相鄰通道可相關。 [1](<https://doi.org/10.3847/2041-8213/ae36a2>)

成立條件：窗函數在檢驗前固定。

### 3. 比較選窗

```text
43/20=2.15，97/17≈5.71
```

若搜尋許多窄窗再挑吸收最深者，虛警率要依整個搜尋流程校準。 [1](<https://doi.org/10.3847/2041-8213/ae36a2>)

成立條件：比值用已四捨五入的積分值。

### 4. 從殘餘強度換算

```text
I/Ic=1−fc(1−exp(−τ))
```

弱吸收時深度約為 fcτ。相同深度若覆蓋減半，就需要約兩倍光學深度。 [1](<https://doi.org/10.3847/2041-8213/ae36a2>)

成立條件：均勻薄前景，連續譜 Ic 已知。

### 5. 把光學深度積分轉成分子數

```text
∫τ dv ≈ 4.16×10⁻¹³ N(HF)
```

以 km/s 與 cm⁻² 計。作者柱密度上端對應約 25 km/s 的光深積分。 [1](<https://doi.org/10.3847/2041-8213/ae36a2>)

成立條件：採文中基態佔據與譜線係數。

### 6. 用同一孔徑正規化

```text
6.0×10¹⁴ / (2.7×10²³) ≈ 2.22×10⁻⁹
```

固定氫柱密度後得到上限。與另一星系比較前必須對齊示蹤假設。 [1](<https://doi.org/10.3847/2041-8213/ae36a2>) [4](<https://doi.org/10.1038/s41550-021-01515-9>)

成立條件：兩種分子取樣的區域足夠重疊。

## 證據與結果

主速度窗給積分通量 −43 ± 20 mJy km/s，依吸收較明顯處縮窗後為 −97 ± 17。 [1](<https://doi.org/10.3847/2041-8213/ae36a2>)

證據閱讀範圍：full-text
限制：後一速度窗使用了待檢驗訊號的資訊。

作者給五倍標準差 N(HF)<6.0×10¹⁴ cm⁻²，對應 R<2.2×10⁻⁹。 [1](<https://doi.org/10.3847/2041-8213/ae36a2>) [3](<https://arxiv.org/abs/2602.12885>)

證據閱讀範圍：full-text
限制：覆蓋不足會讓同量 HF 顯得更弱。分母也取決於 CO 換算。

## 方法

- 依獨立氣體示蹤設定主窗。
- 在離線通道估計相關噪聲。
- 對每條空白模擬譜重跑相同縮窗程序。

## 未解問題

- 若用獨立分子線預先鎖定速度模板，跨次觀測是否出現一致的負通量？（編輯延伸提案）[1](<https://doi.org/10.3847/2041-8213/ae36a2>) [3](<https://arxiv.org/abs/2602.12885>)
- 在相同透鏡模型與氣體幾何下，紅移 6 與 4.4 兩個星系的結果能約束多少產額演變？（編輯延伸提案）[1](<https://doi.org/10.3847/2041-8213/ae36a2>) [4](<https://doi.org/10.1038/s41550-021-01515-9>)

## 重現研究設計：核對觀測頻率、兩種速度窗的訊噪比與柱密度比

輸入：原文第 3 頁的積分值、誤差與柱密度。完整重讀需要連續譜圖、原始通道與噪聲共變異。

1. 依獨立氣體示蹤設定主窗。
2. 在離線通道估計相關噪聲。
3. 對每條空白模擬譜重跑相同縮窗程序。
4. 依最大吸收的經驗分布校準虛警率，再掃描覆蓋因子。

基線：比較固定窗與逐個模擬譜重新選窗的統計量。

診斷：
- 保留無線區檢驗噪聲尾部。
- 將覆蓋與 CO 換算的偏差分開列示。

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。175.467 GHz, S/N 2.15 and 5.71, HF/H2 limit 2.222e-09
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：重得約 2.2×10⁻⁹ 的條件上限。校正後的搜尋顯著性須另估。

## 已執行的數值核對

核對觀測頻率、兩種速度窗的訊噪比與柱密度比

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-030/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-030/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://www.s.u-tokyo.ac.jp/en/press/11077/>) 東京大學理學系研究科 Akiyoshi Tsujita 與赫特福德大學 Chiaki Kobayashi 等人合作，把 ALMA 吸收線限制與化學演化模型比對。
- [1](<https://doi.org/10.3847/2041-8213/ae36a2>) 核對公開期刊稿第 3 頁兩種速度窗、連續譜、柱密度與圖 3 的比較。
- [3](<https://arxiv.org/abs/2602.12885>) 核對五倍標準差上限及作者對大質量恆星產額的解釋。
- [4](<https://doi.org/10.1038/s41550-021-01515-9>) 對照紅移 4.4 星系的 HF 吸收偵測，留意目標及氫柱密度不同。

## 參考文獻

[1] Akiyoshi Tsujita, Chiaki Kobayashi, Yuki Yoshimura, Kotaro Kohno, Ken-ichi Tadaki, Fumiya Maeda, Hideki Umehata, Shuo Huang, Bunyo Hatsukade, Fumi Egusa, Kana Morokuma-Matsui, Yoichi Tamura, Yuri Nishimura. Upper Limit on HF(1–0) Absorption in a Dusty Star-forming Galaxy at z = 6: Constraints on Early Fluorine Enrichment. 2026. The Astrophysical Journal Letters 原始研究. https://doi.org/10.3847/2041-8213/ae36a2
DOI: 10.3847/2041-8213/ae36a2
查核範圍：核對公開期刊稿第 3 頁兩種速度窗、連續譜、柱密度與圖 3 的比較。

[2] 東京大學. No Fluorine Detected in a Galaxy 12.9 Billion Years Ago. 2026. 校方研究說明. https://www.s.u-tokyo.ac.jp/en/press/11077/
DOI: 未提供
查核範圍：東京大學理學系研究科 Akiyoshi Tsujita 與赫特福德大學 Chiaki Kobayashi 等人合作，把 ALMA 吸收線限制與化學演化模型比對。

[3] Akiyoshi Tsujita, Chiaki Kobayashi, Yuki Yoshimura, Kotaro Kohno, Ken-ichi Tadaki, Fumiya Maeda, Hideki Umehata, Shuo Huang, Bunyo Hatsukade, Fumi Egusa, Kana Morokuma-Matsui, Yoichi Tamura, Yuri Nishimura. Upper limit on HF(1-0) absorption in a dusty star-forming galaxy at z = 6: Constraints on early fluorine enrichment. 2026. 同篇作者稿. https://arxiv.org/abs/2602.12885
DOI: 未提供
查核範圍：核對五倍標準差上限及作者對大質量恆星產額的解釋。

[4] M. Franco 等. The ramp-up of interstellar medium enrichment at z > 4. 2021. 延伸論文. https://doi.org/10.1038/s41550-021-01515-9
DOI: 10.1038/s41550-021-01515-9
查核範圍：對照紅移 4.4 星系的 HF 吸收偵測，留意目標及氫柱密度不同。


---

# 相隔百公里的海底溫度同步起伏，水深差為什麼比水平距離更有解釋力？

In-phase variation along the Nankai trough in the ocean bottom temperature records of DONET

學門：E04, M06, E02
機構：東京大學
關係：東京大學生產技術研究所 Yusuke Yokota 與日本防災科學技術研究所 Tomohiro Inoue、Tatsuya Kubota 共同分析海底溫度。
機構 ni2026-016：東京大學生產技術研究所 Yusuke Yokota 與日本防災科學技術研究所 Tomohiro Inoue、Tatsuya Kubota 共同分析海底溫度。 [1](<https://doi.org/10.1007/s10872-025-00770-y>) [2](<https://www.iis.u-tokyo.ac.jp/en/news/4844/>)
狀態：已核算指定推論。核對測站組合數、頻率範圍與名義格距
查核：2026-12-05

## 研究問題

41 座海底站組成 820 對，如何檢驗同水深站的長週期溫度是否同步？

海底地震儀旁的溫度計留下另一種觀測。研究以 25 至 120 日頻帶比較測站，再問相關性沿等深線能維持多遠。

## 前沿意義

沿坡共同起伏、廣域海流及儀器漂移都能產生慢變訊號。相關係數、相位和波速分別需要不同證據。

## 先備理論

- 傅立葉分析
- 平穩隨機過程
- 海洋分層

## 形式系統

```text
γ²(f)=abs(Sxy)²/(Sxx Syy)
```

- Sxy 是平均交叉譜
- f 是每日週期數
- γ² 是平方相干

假設：
- 區段內近似平穩
- 相同時間基準及頻帶

延伸檢驗以交叉譜衡量頻率相干，另以相角辨認同步或延遲。

## 核心理論推導

### 1. 先計算配對數

```text
N=41×40/2=820
```

去除自身比較及重複順序。每一站仍參與 40 對，誤差有共同來源。 [1](<https://doi.org/10.1007/s10872-025-00770-y>)

成立條件：採用相同的 41 站時間窗。

### 2. 將週期換成頻帶

```text
f∈[1/120,1/25] 日⁻¹
```

端點約 0.00833 與 0.0400。352 日窗的名義頻率格距約 0.00284 日⁻¹。 [1](<https://doi.org/10.1007/s10872-025-00770-y>) [4](<https://doi.org/10.1109/TAU.1967.1161901>)

成立條件：等間隔採樣且此處不補零。

### 3. 先平均各段譜

```text
Sxy ∝ Σ Xk* Yk / K
```

對每段同窗加權，再平均複數乘積。若只用一段，代入相干式會在非零頻點恆得一。 [1](<https://doi.org/10.1007/s10872-025-00770-y>) [4](<https://doi.org/10.1109/TAU.1967.1161901>)

成立條件：Xk、Yk 是各段變換，星號為共軛。

### 4. 區別同相與延遲

```text
τ = −arg(Sxy)/(2πf) mod 1/f
```

若 y 落後 x，採負指數傅立葉慣例時交叉譜呈負相位。 [1](<https://doi.org/10.1007/s10872-025-00770-y>) [4](<https://doi.org/10.1109/TAU.1967.1161901>)

成立條件：延伸分析只在高相干且相位可解纏處判讀。

### 5. 比較兩種空間距離

```text
atanh(rij) = a + b Δzij + c dij + εij
```

用絕對深度差和水平距離共同預測帶通相關。逐站留出可減輕共享站造成的樂觀偏差。 [1](<https://doi.org/10.1007/s10872-025-00770-y>) [3](<https://doi.org/10.17598/NIED.0008>)

成立條件：這是延伸回歸設計，需檢查非線性與殘差空間相關。

## 證據與結果

研究選用 2017 年 9 月至 2019 年 8 月間 41 站資料，分析 25–120 日變動。 [1](<https://doi.org/10.1007/s10872-025-00770-y>) [3](<https://doi.org/10.17598/NIED.0008>)

證據閱讀範圍：full-text
限制：缺測排除與黑潮路徑背景限制可比較的期間。

在這段頻帶，溫度相關和測站深度差關聯更強。相距超過百公里也有同步起伏。 [1](<https://doi.org/10.1007/s10872-025-00770-y>) [2](<https://www.iis.u-tokyo.ac.jp/en/news/4844/>)

證據閱讀範圍：full-text
限制：沿岸捕捉波是候選解釋，同相本身無法唯一決定波種。

## 方法

- 沿用文中共通時段並標記缺值。
- 按約 352 日窗、95% 重疊估譜。
- 同頻帶濾波後對所有站對算相關，再估交叉譜相位。

## 未解問題

- 固定深度差後，交叉譜相角是否隨沿等深線距離單調增加？（編輯延伸提案）[1](<https://doi.org/10.1007/s10872-025-00770-y>) [3](<https://doi.org/10.17598/NIED.0008>) [4](<https://doi.org/10.1109/TAU.1967.1161901>)
- 排除共同黑潮指標後，深度差的預測力能否跨年維持？（編輯延伸提案）[1](<https://doi.org/10.1007/s10872-025-00770-y>) [3](<https://doi.org/10.17598/NIED.0008>)

## 重現研究設計：核對測站組合數、頻率範圍與名義格距

輸入：原文 41 站、約 352 日窗與分析頻帶。進一步估計需向 NIED 確認各站溫度序列、深度及缺測旗標。

1. 沿用文中共通時段並標記缺值。
2. 按約 352 日窗、95% 重疊估譜。
3. 同頻帶濾波後對所有站對算相關，再估交叉譜相位。
4. 逐站留出並按長時間區塊重抽樣。

基線：比較只含水平距離的模型與加入水深差的模型。

診斷：
- 高重疊窗會降低有效獨立段數。
- 改變窗長與帶通端點，檢查深度排序。

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。820 pairs; 780 retained. Band 0.008333–0.040000 cycles/day, spacing 0.002841.
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：820 對，留一站後 780 對。相干和群速另需原始時序。

## 已執行的數值核對

核對測站組合數、頻率範圍與名義格距

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-031/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-031/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://www.iis.u-tokyo.ac.jp/en/news/4844/>) 東京大學生產技術研究所 Yusuke Yokota 與日本防災科學技術研究所 Tomohiro Inoue、Tatsuya Kubota 共同分析海底溫度。
- [1](<https://doi.org/10.1007/s10872-025-00770-y>) 核對期刊方法、圖 4 頻帶、第 3.2 節測站配對數及相關性的空間依賴。
- [3](<https://doi.org/10.17598/NIED.0008>) 測網資料識別碼。研究使用的特定溫度通道與申請方式仍須向提供者確認。
- [4](<https://doi.org/10.1109/TAU.1967.1161901>) 對照分段平均週期圖的估計原理。

## 參考文獻

[1] Tomohiro Inoue, Yusuke Yokota, Tatsuya Kubota. In-phase variation along the Nankai trough in the ocean bottom temperature records of DONET. 2025. Journal of Oceanography（2025 線上，2026 卷期） 原始研究. https://doi.org/10.1007/s10872-025-00770-y
DOI: 10.1007/s10872-025-00770-y
查核範圍：核對期刊方法、圖 4 頻帶、第 3.2 節測站配對數及相關性的空間依賴。

[2] 東京大學. Thermometers in the DONET seafloor cable seismic observation network detect synchronous ocean waves over more than 100 km. 2025. 校方研究說明. https://www.iis.u-tokyo.ac.jp/en/news/4844/
DOI: 未提供
查核範圍：東京大學生產技術研究所 Yusuke Yokota 與日本防災科學技術研究所 Tomohiro Inoue、Tatsuya Kubota 共同分析海底溫度。

[3] NIED. NIED DONET. 頁面未標年份. 資料入口. https://doi.org/10.17598/NIED.0008
DOI: 10.17598/NIED.0008
查核範圍：測網資料識別碼。研究使用的特定溫度通道與申請方式仍須向提供者確認。

[4] P. D. Welch. The use of fast Fourier transform for the estimation of power spectra: A method based on time averaging over short, modified periodograms. 1967. 延伸論文. https://doi.org/10.1109/TAU.1967.1161901
DOI: 10.1109/TAU.1967.1161901
查核範圍：對照分段平均週期圖的估計原理。


---

# 磁化在膜面內，為什麼轉過六十度就能翻轉霍爾電壓？

Spontaneous In‐Plane Anomalous Hall Response Observed in a Ferromagnetic Oxide

學門：P07, M03, P02
機構：東京大學
關係：東京大學 Ryotaro Arita 團隊與東京科學大學合作，研究 (111) 取向釕酸鍶薄膜的面內自旋與面外軌道磁化耦合。
機構 ni2026-016：東京大學 Ryotaro Arita 團隊與東京科學大學合作，研究 (111) 取向釕酸鍶薄膜的面內自旋與面外軌道磁化耦合。 [1](<https://doi.org/10.1002/adma.202502624>) [2](<https://www.s.u-tokyo.ac.jp/en/press/10912/>)
狀態：已核算指定推論。以合成角掃描驗證奇偶分解與一、三次係數
查核：2026-12-05

## 研究問題

如何辨認 SrRuO₃ 的三重面內霍爾訊號，並估計樣品輕微傾斜的影響？

先消去磁化反轉後仍同號的背景，再將剩餘角掃描分解為不同諧波。這能把晶體對稱允許的三次項與簡單傾斜帶來的一次項分開。

## 前沿意義

反常霍爾效應反映軌道與自旋的耦合。三重對稱允許由面內磁化構造出變號的面外響應，為識別磁化方向增加一個觀測量。

## 先備理論

- 電阻率張量
- 晶體對稱
- 傅立葉投影

## 形式系統

```text
H(φ)≈A cos(3φ)+B sin(3φ)
```

- φ 為面內方位角
- H 為反對稱橫向電阻率
- A 與 B 為振幅

假設：
- 磁化反轉使霍爾奇分量變號
- 樣品具有三重旋轉對稱

適當選擇晶軸原點後可把相位收入角度。在易軸鎖定的零場還可能有更高諧波。

## 核心理論推導

### 1. 反轉取奇部

```text
H(φ)=[ρ(φ)−ρ(φ+π)]/2
```

消去接點混入的偶分量。 [1](<https://doi.org/10.1002/adma.202502624>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12651109/>)

成立條件：兩次掃描對應互為反向的磁態。

### 2. 施加晶體限制

```text
H(φ+2π/3)=H(φ)
```

傅立葉模態 n 必須滿足 exp(2πin/3)=1，故 n 是三的倍數。 [1](<https://doi.org/10.1002/adma.202502624>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12651109/>)

成立條件：理想晶體的內禀面外霍爾分量。

### 3. 合併奇偶條件

```text
exp(inπ)=−1 ⇒ n=3,9,15,…
```

奇數與三的倍數取交集，最低允許諧波為三。 [1](<https://doi.org/10.1002/adma.202502624>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12651109/>)

成立條件：完整轉角且用弧度。

### 4. 預測變號

```text
cos[3(φ+π/3)]=−cos(3φ)
```

六十度變號，一百二十度復原。九次等高次項也服從相同變號。 [1](<https://doi.org/10.1002/adma.202502624>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12651109/>)

成立條件：固定磁化大小，依指定晶軸定義零角。

### 5. 用正交投影找傾斜

```text
An=(2/N)Σ Hj cos(nφj)
```

等角樣本使一次與三次正交。教學算例把 0.2 倍一次傾斜加到單位三次訊號，兩係數都能回收。 [1](<https://doi.org/10.1002/adma.202502624>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12651109/>)

成立條件：取樣足夠密，缺角時改用含正弦項的聯合最小平方。

## 證據與結果

作者對 4.1 nm 的樣品 A 量測，面內磁場掃描到零時仍保有橫向訊號。 [1](<https://doi.org/10.1002/adma.202502624>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12651109/>)

證據閱讀範圍：full-text
限制：需區分外加場方位與磁滯後真正的磁化方向。

超過面內矯頑場時角響應近三重正弦。移除極化場後則更像方波。 [1](<https://doi.org/10.1002/adma.202502624>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12651109/>) [4](<https://www.isct.ac.jp/en/news/z52u0seow4yj>)

證據閱讀範圍：full-text
限制：單一餘弦模型只近似主成分，不能反推出完整能帶。

## 方法

- 依磁場強度整理角度和掃描方向。
- 配對相差半圈的資料求奇部。
- 擬合正弦與餘弦的一、三、九次係數。

## 未解問題

- 同時擬合一、三、九次諧波後，零場九次分量是否跟隨磁區翻轉寬度？（編輯延伸提案）[1](<https://doi.org/10.1002/adma.202502624>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12651109/>)
- 改變晶面應變並獨立量測軌道磁矩時，三次振幅是否可預測？（編輯延伸提案）[1](<https://doi.org/10.1002/adma.202502624>) [4](<https://www.isct.ac.jp/en/news/z52u0seow4yj>)

## 重現研究設計：以合成角掃描驗證奇偶分解與一、三次係數

輸入：示例含單位三次、0.2 倍一次及 0.4 倍二次背景。實驗比較需圖 3 角掃描。

1. 依磁場強度整理角度和掃描方向。
2. 配對相差半圈的資料求奇部。
3. 擬合正弦與餘弦的一、三、九次係數。
4. 比較高場和零場殘差。

基線：一次傾斜項與三次晶體項共同擬合。

診斷：
- 移除部分角度檢查混疊。
- 獨立翻轉樣品傾角，檢查一次項符號。

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。Synthetic harmonic amplitudes: [0.2, 0.0, 1.0]
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：合成例回收 0.2、0、1，依序為前三階餘弦係數。

## 已執行的數值核對

以合成角掃描驗證奇偶分解與一、三次係數

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-032/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-032/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://www.s.u-tokyo.ac.jp/en/press/10912/>) 東京大學 Ryotaro Arita 團隊與東京科學大學合作，研究 (111) 取向釕酸鍶薄膜的面內自旋與面外軌道磁化耦合。
- [1](<https://doi.org/10.1002/adma.202502624>) 核對公開正文圖 2、圖 3、方位角反對稱化及零場剩磁訊號。
- [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12651109/>) 查看第 2.2 節的場角掃描、傾斜誤差與高場、零場曲線的差別。
- [4](<https://www.isct.ac.jp/en/news/z52u0seow4yj>) 比對兩校分工及自旋、軌道磁化方向的物理解釋。

## 參考文獻

[1] Shinichi Nishihaya, Yuta Matsuki, Haruto Kaminakamura, Hiroki Sugeno, Ming‐Chun Jiang, Yoshiya Murakami, Ryotaro Arita, Hiroaki Ishizuka, Masaki Uchida. Spontaneous In‐Plane Anomalous Hall Response Observed in a Ferromagnetic Oxide. 2025. Advanced Materials 原始研究. https://doi.org/10.1002/adma.202502624
DOI: 10.1002/adma.202502624
查核範圍：核對公開正文圖 2、圖 3、方位角反對稱化及零場剩磁訊號。

[2] 東京大學. Discovery of the In-Plane Anomalous Hall Effect in Ferromagnetic Materials. 2025. 校方研究說明. https://www.s.u-tokyo.ac.jp/en/press/10912/
DOI: 未提供
查核範圍：東京大學 Ryotaro Arita 團隊與東京科學大學合作，研究 (111) 取向釕酸鍶薄膜的面內自旋與面外軌道磁化耦合。

[3] Shinichi Nishihaya, Yuta Matsuki, Haruto Kaminakamura, Hiroki Sugeno, Ming‐Chun Jiang, Yoshiya Murakami, Ryotaro Arita, Hiroaki Ishizuka, Masaki Uchida. Spontaneous In-Plane Anomalous Hall Response Observed in a Ferromagnetic Oxide. 2025. 同篇公開版本. https://pmc.ncbi.nlm.nih.gov/articles/PMC12651109/
DOI: 未提供
查核範圍：查看第 2.2 節的場角掃描、傾斜誤差與高場、零場曲線的差別。

[4] 東京科學大學. Ultrathin films of ferromagnetic oxide reveal a hidden Hall effect mechanism. 2025. 機構說明. https://www.isct.ac.jp/en/news/z52u0seow4yj
DOI: 未提供
查核範圍：比對兩校分工及自旋、軌道磁化方向的物理解釋。


---

# 140 皮秒電流脈衝如何區分反鐵磁切換與加熱後重新排序？

Ultrafast time-resolved observation of non-thermal current-induced switching in an antiferromagnetic Weyl semimetal

學門：P07, P04, X06
機構：東京大學
關係：東京大學 Ryo Shimano 團隊以時間解析磁光影像觀察多晶 Mn₃Sn 中的磁八極序切換。
機構 ni2026-016：東京大學 Ryo Shimano 團隊以時間解析磁光影像觀察多晶 Mn₃Sn 中的磁八極序切換。 [1](<https://doi.org/10.1038/s41563-025-02402-8>) [2](<https://www.s.u-tokyo.ac.jp/en/press/10998/>)
狀態：已核算指定推論。以兩個假設脈寬檢查等能量脈衝的峰溫差
查核：2026-12-05

## 研究問題

Mn₃Sn 的磁序在電流脈衝之後翻轉，怎麼判斷過程是否需要加熱到有序溫度以上？

比較等注入能量、不同峰值電流的切換歷程，可以拆解熱鬆弛和電流驅動。導讀用一個熱時間常數推算這項對照的盲點。

## 前沿意義

磁序消失再恢復和磁序持續存在的切換，可能留下相同終態。時間解析和獨立溫度校準讓兩條路徑可供檢驗。

## 先備理論

- 熱平衡
- 線性系統卷積
- 磁序參量

## 形式系統

```text
C dΔT/dt = I²R − GΔT
```

- C 是有效熱容
- G 是熱導
- R 是電阻
- ΔT 是相對基板的溫升

假設：
- 單一熱節點
- 脈衝期間材料參數固定

熱容吸收焦耳功率，同時透過基板散熱。這是一個用來設計對照的簡化熱模型。

## 核心理論推導

### 1. 計算注能

```text
E=I²Rtₚ
```

矩形脈衝電流加倍且寬度減為四分之一時，總能量相同。 [1](<https://doi.org/10.1038/s41563-025-02402-8>) [2](<https://www.s.u-tokyo.ac.jp/en/press/10998/>)

成立條件：電阻不隨時間變化。

### 2. 求熱鬆弛時間

```text
τ=C/G
```

令輸入為零，溫差按 exp(−t/τ) 衰減。 [1](<https://doi.org/10.1038/s41563-025-02402-8>) [2](<https://www.s.u-tokyo.ac.jp/en/press/10998/>)

成立條件：初始與環境平衡，脈衝間隔足夠長。

### 3. 積分加熱段

```text
ΔTpeak=(I²R/G)[1−exp(−tₚ/τ)]
```

用積分因子解一階方程，恆功率下在脈衝末達峰。 [1](<https://doi.org/10.1038/s41563-025-02402-8>) [2](<https://www.s.u-tokyo.ac.jp/en/press/10998/>)

成立條件：無延遲熱源或多層溫差。

### 4. 固定能量比較

```text
ΔTpeak/(E/C)=(1−e⁻ˣ)/x，x=tₚ/τ
```

x=0.1 得 0.952，x=1 得 0.632。長脈衝可在加熱中先散掉一部分能量。 [1](<https://doi.org/10.1038/s41563-025-02402-8>) [2](<https://www.s.u-tokyo.ac.jp/en/press/10998/>)

成立條件：兩個 x 僅作示範。

### 5. 接回磁光觀測

```text
Kobs(t)=∫g(t−s)K(s)ds
```

把候選切換曲線與量得的儀器響應 g 卷積，再和影像比。同時檢查峰溫是否足以跨越有序溫度。 [1](<https://doi.org/10.1038/s41563-025-02402-8>) [2](<https://www.s.u-tokyo.ac.jp/en/press/10998/>) [3](<https://www.jst.go.jp/pr/announce/20251204-2/index.html>)

成立條件：光學讀出在校準範圍內近似線性，溫度另需量測。

## 證據與結果

團隊用磁光克爾成像追蹤多晶薄膜，施加的最短電流脈衝為 140 ps。 [1](<https://doi.org/10.1038/s41563-025-02402-8>) [2](<https://www.s.u-tokyo.ac.jp/en/press/10998/>)

證據閱讀範圍：abstract
限制：激發寬度與材料內在最快切換時間需要分別估計。

研究辨認需暫時超過有序溫度的熱輔助過程，也看到磁序無須先熔解的切換。 [1](<https://doi.org/10.1038/s41563-025-02402-8>) [2](<https://www.s.u-tokyo.ac.jp/en/press/10998/>) [3](<https://www.jst.go.jp/pr/announce/20251204-2/index.html>)

證據閱讀範圍：abstract
限制：非熱切換仍可能伴隨焦耳升溫。

## 方法

- 由獨立冷卻曲線估熱時間常數。
- 逐時積分實測焦耳功率。
- 按峰溫與脈寬配對磁光軌跡。

## 未解問題

- 在獨立量過峰溫的等能量脈衝對中，切換比例較依賴電流峰值還是持續時間？（編輯延伸提案）[1](<https://doi.org/10.1038/s41563-025-02402-8>) [3](<https://www.jst.go.jp/pr/announce/20251204-2/index.html>)
- 若縮小觀察區到單一晶粒，瞬態對比下降中還有多少源自磁區平均？（編輯延伸提案）[1](<https://doi.org/10.1038/s41563-025-02402-8>) [4](<https://doi.org/10.1038/s41586-020-2211-2>)

## 重現研究設計：以兩個假設脈寬檢查等能量脈衝的峰溫差

輸入：使用無因次脈寬 0.1 和 1。延伸需輸入電流波形、溫度校準和磁光影像。

1. 由獨立冷卻曲線估熱時間常數。
2. 逐時積分實測焦耳功率。
3. 按峰溫與脈寬配對磁光軌跡。
4. 卷積儀器響應後比較短暫失序和直接切換模型。

基線：單熱節點模型與允許多層散熱的模型。

診斷：
- 核對正反電流的偶熱項。
- 改變影像平均面積檢查磁區抵消。

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。Illustrative normalized peaks 0.95163, 0.63212; ratio 1.5054
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：等能量示例的峰溫比約 1.51。薄膜實際溫升仍需校準。

## 已執行的數值核對

以兩個假設脈寬檢查等能量脈衝的峰溫差

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-033/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-033/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://www.s.u-tokyo.ac.jp/en/press/10998/>) 東京大學 Ryo Shimano 團隊以時間解析磁光影像觀察多晶 Mn₃Sn 中的磁八極序切換。
- [1](<https://doi.org/10.1038/s41563-025-02402-8>) 核對 Nature Materials 摘要、圖說、140 ps 驅動脈衝與兩種機制的判準。
- [3](<https://www.jst.go.jp/pr/announce/20251204-2/index.html>) 比對時間解析量測與研究團隊對非熱切換的說明。
- [4](<https://doi.org/10.1038/s41586-020-2211-2>) 對照先前電流操控 Mn₃Sn 磁序的研究，追問終態與時間歷程提供的不同資訊。

## 參考文獻

[1] Kazuma Ogawa, Hanshen Tsai, Naotaka Yoshikawa, Takumi Matsuo, Yutaro Tsushima, Mihiro Asakura, Hanyi Peng, Takuya Matsuda, Tomoya Higo, Satoru Nakatsuji, Ryo Shimano. Ultrafast time-resolved observation of non-thermal current-induced switching in an antiferromagnetic Weyl semimetal. 2025. Nature Materials（2025 線上，2026 卷期） 原始研究. https://doi.org/10.1038/s41563-025-02402-8
DOI: 10.1038/s41563-025-02402-8
查核範圍：核對 Nature Materials 摘要、圖說、140 ps 驅動脈衝與兩種機制的判準。

[2] 東京大學. Blink and you will miss it: magnetism switching in antiferromagnets. 2025. 校方研究說明. https://www.s.u-tokyo.ac.jp/en/press/10998/
DOI: 未提供
查核範圍：東京大學 Ryo Shimano 團隊以時間解析磁光影像觀察多晶 Mn₃Sn 中的磁八極序切換。

[3] 日本科學技術振興機構. 電流による反強磁性体の超高速磁化スイッチングを時間分解イメージング測定で可視化. 2025. 機構說明. https://www.jst.go.jp/pr/announce/20251204-2/index.html
DOI: 未提供
查核範圍：比對時間解析量測與研究團隊對非熱切換的說明。

[4] H. Tsai 等. Electrical manipulation of a topological antiferromagnetic state. 2020. 延伸論文. https://doi.org/10.1038/s41586-020-2211-2
DOI: 10.1038/s41586-020-2211-2
查核範圍：對照先前電流操控 Mn₃Sn 磁序的研究，追問終態與時間歷程提供的不同資訊。


---

# 磁通子偏移半個量子，電阻振盪的週期也會減半嗎？

Observation of the crossover from quantum fluxoid to half-quantum fluxoid in a chiral superconducting device

學門：P07, P05, M04
機構：大阪大學與東京大學等合作團隊
關係：大阪大學 Yasuhiro Niimi 團隊與校內理論組、京都大學、東邦大學、復旦大學及東京大學等合作研究 Bi/Ni 雙層超導環。
機構 ni2026-094：大阪大學 Yasuhiro Niimi 團隊與校內理論組、京都大學、東邦大學、復旦大學及東京大學等合作研究 Bi/Ni 雙層超導環。 [1](<https://doi.org/10.1126/sciadv.adw6625>) [2](<https://resou.osaka-u.ac.jp/en/research/2025/20250904_2>)
機構 ni2026-016：東京大學物理系 Kensuke Kobayashi 參與超導環研究。 [1](<https://doi.org/10.1126/sciadv.adw6625>) [2](<https://resou.osaka-u.ac.jp/en/research/2025/20250904_2>) [5](<https://www.s.u-tokyo.ac.jp/en/press/10902/>)
狀態：已核算指定推論。由論文兩個場週期估有效環面積及半週期偏移
查核：2026-12-05

## 研究問題

Bi/Ni 超導環的電阻峰整列平移半個週期，如何和週期變成一半區分？

用鈮環作對照，先校正磁場零點，再分別估振盪間距與峰列截距。這兩個參數分別對應有效面積和相位偏移。

## 前沿意義

具有內部自由度的超導序參量能容許不同繞行分支。辨認分支要排除殘磁與磁場聚焦造成的相位表象。

## 先備理論

- 規範不變性
- 序參量相位
- 磁通量

## 形式系統

```text
Fn ∝ (n+δ−BAeff/Φ₀)²
```

- Φ₀=h/(2e)
- Aeff 是有效面積
- B 是垂直磁場

假設：
- 薄環近似
- 每個擬合區間面積和分支固定

n 為整數。當分支偏移 δ 從零變為二分之一，最低能量位置平移，間距可保持固定。

## 核心理論推導

### 1. 封閉路徑的相位

```text
∮∇θ·dl=2πn
```

單分量配對場繞一圈須回到原態。 [1](<https://doi.org/10.1126/sciadv.adw6625>) [4](<https://doi.org/10.1103/PhysRevLett.9.9>)

成立條件：環上幅度非零，先取傳統分支。

### 2. 扣除向量勢

```text
∮(∇θ−2eA/ℏ)·dl=2π(n−Φ/Φ₀)
```

用 Stokes 定理把線積分換穿環磁通。 [1](<https://doi.org/10.1126/sciadv.adw6625>) [4](<https://doi.org/10.1103/PhysRevLett.9.9>)

成立條件：採電荷量值並固定方向約定。

### 3. 容許內部變號

```text
θ(L)−θ(0)=2π(n+1/2)
```

若內部向量同步變號，總序參量仍可單值。這提供半整數分支的一種解釋。 [1](<https://doi.org/10.1126/sciadv.adw6625>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12407050/>)

成立條件：需有相應內部自由度，還須比較兩分支能量。

### 4. 列出極值直線

```text
Bn=Boff+(n+δ)Φ₀/Aeff
```

最小化超流動能。相同類型極值的序號斜率給週期，截距對零場極敏感。 [1](<https://doi.org/10.1126/sciadv.adw6625>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12407050/>)

成立條件：同區間取一致的峰或谷。

### 5. 核對半週期

```text
Aeff=Φ₀/ΔB，ΔBshift=ΔB/2
```

0.96 mT 換算約 2.15 μm²，偏移量 0.48 mT。若週期真的減半，同一掃場寬度內的峰數將近加倍。 [1](<https://doi.org/10.1126/sciadv.adw6625>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12407050/>)

成立條件：已扣固定背景，假定區間內週期穩定。

## 證據與結果

Bi/Ni 環與參考鈮環的場週期分別約 0.96、0.84 mT。 [1](<https://doi.org/10.1126/sciadv.adw6625>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12407050/>)

證據閱讀範圍：full-text
限制：面積差會改變週期，應先對各自週期歸一。

Bi/Ni 在約 ±8 mT 附近振幅變弱，恢復後呈半週期相移，鈮對照未呈現相同變化。 [1](<https://doi.org/10.1126/sciadv.adw6625>) [2](<https://resou.osaka-u.ac.jp/en/research/2025/20250904_2>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12407050/>)

證據閱讀範圍：full-text
限制：輸運相位單獨難以確定微觀配對態或零能準粒子。

## 方法

- 校正磁場零點及平滑磁阻背景。
- 排除振幅低至無法定位的區段。
- 分別擬合兩側峰列和谷列。

## 未解問題

- 改變環有效面積後，轉換較接近固定外場還是固定穿環磁通？（編輯延伸提案）[1](<https://doi.org/10.1126/sciadv.adw6625>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12407050/>)
- 掃場方向與冷卻歷史改變後，半週期偏移能否和困住的磁通區別？（編輯延伸提案）[1](<https://doi.org/10.1126/sciadv.adw6625>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12407050/>) [4](<https://doi.org/10.1103/PhysRevLett.9.9>)

## 重現研究設計：由論文兩個場週期估有效環面積及半週期偏移

輸入：圖 2 報告的 0.96 與 0.84 mT，搭配精確 SI 常數 h 和 e。

1. 校正磁場零點及平滑磁阻背景。
2. 排除振幅低至無法定位的區段。
3. 分別擬合兩側峰列和谷列。
4. 與鈮環及反向掃場比較。

基線：同週期異相位對照變週期同相位。

診斷：
- 檢查漏峰導致的序號跳躍。
- 擾動背景平滑尺度後重估相位。

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。Effective areas (um^2): [2.154, 2.4617] Bi/Ni half-period (mT): 0.48
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：Bi/Ni 約 2.15 μm²，鈮約 2.46 μm²。

## 已執行的數值核對

由論文兩個場週期估有效環面積及半週期偏移

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-034/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-034/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://resou.osaka-u.ac.jp/en/research/2025/20250904_2>) 大阪大學 Yasuhiro Niimi 團隊與校內理論組、京都大學、東邦大學、復旦大學及東京大學等合作研究 Bi/Ni 雙層超導環。
- [1](<https://doi.org/10.1126/sciadv.adw6625>) 核對圖 2、零場偏移、兩個環的振盪週期與相位改變的判讀。
- [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12407050/>) 查閱 Bi/Ni 與鈮環的原始比較、低場及高場振盪。
- [4](<https://doi.org/10.1103/PhysRevLett.9.9>) 對照傳統超導環的週期量子化。

## 參考文獻

[1] Masashi Tokuda, Fumiya Matsumoto, Noriaki Maeda, Tomo Higashihara, Mai Nakao, Mori Watanabe, Sanghyun Lee, Ryoya Nakamura, Masaki Maeda, Nan Jiang, Di Yue, Hideki Narita, Kazushi Aoyama, Takeshi Mizushima, Jun-ichiro Ohe, Teruo Ono, Xiaofeng Jin, Kensuke Kobayashi, Yasuhiro Niimi. Observation of the crossover from quantum fluxoid to half-quantum fluxoid in a chiral superconducting device. 2025. Science Advances 原始研究. https://doi.org/10.1126/sciadv.adw6625
DOI: 10.1126/sciadv.adw6625
查核範圍：核對圖 2、零場偏移、兩個環的振盪週期與相位改變的判讀。

[2] 大阪大學. Topological superconductors that switch the magnetic flux quantum to a half-integer. 2025. 校方研究說明. https://resou.osaka-u.ac.jp/en/research/2025/20250904_2
DOI: 未提供
查核範圍：大阪大學 Yasuhiro Niimi 團隊與校內理論組、京都大學、東邦大學、復旦大學及東京大學等合作研究 Bi/Ni 雙層超導環。

[3] Masashi Tokuda, Fumiya Matsumoto, Noriaki Maeda, Tomo Higashihara, Mai Nakao, Mori Watanabe, Sanghyun Lee, Ryoya Nakamura, Masaki Maeda, Nan Jiang, Di Yue, Hideki Narita, Kazushi Aoyama, Takeshi Mizushima, Jun-ichiro Ohe, Teruo Ono, Xiaofeng Jin, Kensuke Kobayashi, Yasuhiro Niimi. Observation of the crossover from quantum fluxoid to half-quantum fluxoid in a chiral superconducting device. 2025. 同篇公開版本. https://pmc.ncbi.nlm.nih.gov/articles/PMC12407050/
DOI: 未提供
查核範圍：查閱 Bi/Ni 與鈮環的原始比較、低場及高場振盪。

[4] W. A. Little, R. D. Parks. Observation of Quantum Periodicity in the Transition Temperature of a Superconducting Cylinder. 1962. 延伸論文. https://doi.org/10.1103/PhysRevLett.9.9
DOI: 10.1103/PhysRevLett.9.9
查核範圍：對照傳統超導環的週期量子化。

[5] 東京大學. Switching Flux Quanta to Half-Integer in a Topological Superconductor. 2025. 合作校研究說明. https://www.s.u-tokyo.ac.jp/en/press/10902/
DOI: 未提供
查核範圍：核對兩校研究團隊及 Bi/Ni 薄膜與環形幾何。


---

# 超導二極體效率 15%，正反向臨界電流究竟差多少？

A scaling relation of vortex-induced rectification effects in a superconducting thin-film heterostructure

學門：P07, P04, P02
機構：大阪大學
關係：Yusuke Kobayashi、Junichi Shiogai 與 Jobu Matsuno 等作者署名大阪大學物理系，並與日本東北大學合作。
機構 ni2026-094：Yusuke Kobayashi、Junichi Shiogai 與 Jobu Matsuno 等作者署名大阪大學物理系，並與日本東北大學合作。 [1](<https://doi.org/10.1038/s42005-025-02118-w>) [2](<https://resou.osaka-u.ac.jp/en/research/2025/20250514_4>)
狀態：已核算指定推論。核算作者所報效率對應的臨界電流比
查核：2026-12-05

## 研究問題

超導二極體的臨界電流不對稱，如何和微小驅動下的非互易電阻連在一起？

Fe(Se,Te)/FeTe 薄膜的正反向去釘扎需克服不同斜率。簡化的非對稱位阱可把大電流閾值差和小電流的二次電壓項寫成同一個幾何不對稱量。

## 前沿意義

跨磁場與溫度的尺度關係可檢查熱活化渦旋解釋。臨界電流不對稱本身尚難定位微觀的反演對稱破缺來源。

## 先備理論

- 渦旋動力學
- 熱活化速率
- 非線性響應

## 形式系統

```text
η=(J₊−J₋)/(J₊+J₋)
```

- J 是電流密度
- η 是整流效率
- d± 是兩側位壘寬度

假設：
- 兩側位壘等高的鋸齒近似
- 弱驅動展開只用於熱活化區

兩個臨界電流密度都以正的大小代入。符號隨選定的正方向改變。

## 核心理論推導

### 1. 從力平衡求閾值

```text
J± B Vc = U₀/d±
```

洛倫茲驅動克服位壘斜率時渦旋脫離。 [1](<https://doi.org/10.1038/s42005-025-02118-w>) [3](<https://arxiv.org/abs/2504.12853>)

成立條件：固定正 B，共同有效體積 Vc，U₀ 為位壘高。

### 2. 消去未知高度

```text
η=(d₋−d₊)/(d₋+d₊)
```

較短的爬坡距離意味較大閾值。 [1](<https://doi.org/10.1038/s42005-025-02118-w>) [3](<https://arxiv.org/abs/2504.12853>)

成立條件：依驅動方向標記 d，兩側高度相同。

### 3. 算出電流比

```text
J₊/J₋=(1+η)/(1−η)
```

η=0.15 對應約 1.353，因效率以兩方向之和作分母。 [1](<https://doi.org/10.1038/s42005-025-02118-w>) [3](<https://arxiv.org/abs/2504.12853>) [4](<https://doi.org/10.1038/s41586-020-2590-4>)

成立條件：採效率為正的場向。

### 4. 展開淨跳躍速率

```text
v ∝ exp(fd₊/kBT)−exp(−fd₋/kBT)
```

令 f=JBVc。二次項除以一次項的係數為 (d₊−d₋)/(2kBT)，因此大小含 η。 [1](<https://doi.org/10.1038/s42005-025-02118-w>) [3](<https://arxiv.org/abs/2504.12853>)

成立條件：共同零力速率，fd 遠小於 kBT。

### 5. 代入渦旋面積

```text
abs(γ)≈Vc d₀ abs(η)/(kBT)≈Φ₀ λ d₀ abs(η)/(kB B T)
```

d₀ 是平均寬度。將電阻寫成 R₀(1+γBJ)，單渦旋佔據面積約 Φ₀/B，得到可檢查的直線。 [1](<https://doi.org/10.1038/s42005-025-02118-w>) [3](<https://arxiv.org/abs/2504.12853>)

成立條件：忽略渦旋集體運動，係數正負取決於接線。

## 證據與結果

團隊看到隨磁場反向而翻轉的整流，作者稿報告效率最高約 15%。 [1](<https://doi.org/10.1038/s42005-025-02118-w>) [3](<https://arxiv.org/abs/2504.12853>)

證據閱讀範圍：full-text
限制：取極值的溫度與磁場決定數值，不能套用於整個超導相圖。

熱活化區的非互易係數可與 η/(BT) 對照。在假設穿透深度約 580 nm 下，作者估特徵寬度約 2.3 nm。 [1](<https://doi.org/10.1038/s42005-025-02118-w>) [3](<https://arxiv.org/abs/2504.12853>)

證據閱讀範圍：full-text
限制：估算依賴渦旋束體積與穿透深度模型。

## 方法

- 依相同電壓準則取兩向閾值。
- 用磁場反轉取整流奇部。
- 按驅動振幅外推低電流非互易係數。

## 未解問題

- 把穿透深度改為獨立測得的 λ(T) 後，推回的位壘寬度是否仍近常數？（編輯延伸提案）[1](<https://doi.org/10.1038/s42005-025-02118-w>) [3](<https://arxiv.org/abs/2504.12853>)
- 改變邊界粗糙度並保持界面方向時，尺度斜率如何隨樣品寬度變動？（編輯延伸提案）[1](<https://doi.org/10.1038/s42005-025-02118-w>) [3](<https://arxiv.org/abs/2504.12853>) [4](<https://doi.org/10.1038/s41586-020-2590-4>)

## 重現研究設計：核算作者所報效率對應的臨界電流比

輸入：取 η=0.15。檢驗尺度律另需圖 2 的方向閾值與圖 3 的諧波資料。

1. 依相同電壓準則取兩向閾值。
2. 用磁場反轉取整流奇部。
3. 按驅動振幅外推低電流非互易係數。
4. 逐溫度擬合並比較 λ 修正後斜率。

基線：先依原文分出熱活化區，再對照所有溫度合併的擬合。

診斷：
- 排除 B 接近零的除法放大。
- 檢查電流與電流密度的截面換算。

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。Critical-current ratio 1.352941, reversed 0.739130
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：15% 對應約 1.353 倍，交換方向後比值互為倒數。

## 已執行的數值核對

核算作者所報效率對應的臨界電流比

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-035/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-035/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://resou.osaka-u.ac.jp/en/research/2025/20250514_4>) Yusuke Kobayashi、Junichi Shiogai 與 Jobu Matsuno 等作者署名大阪大學物理系，並與日本東北大學合作。
- [1](<https://doi.org/10.1038/s42005-025-02118-w>) 核對作者稿圖 2、圖 3 及式 3、4，採用文中臨界電流大小定義。
- [3](<https://arxiv.org/abs/2504.12853>) 查閱熱活化渦旋移動的假設及尺度關係適用區域。
- [4](<https://doi.org/10.1038/s41586-020-2590-4>) 對照方向相關臨界電流的先前實驗。

## 參考文獻

[1] Yusuke Kobayashi, Junichi Shiogai, Tsutomu Nojima, Jobu Matsuno. A scaling relation of vortex-induced rectification effects in a superconducting thin-film heterostructure. 2025. Communications Physics 原始研究. https://doi.org/10.1038/s42005-025-02118-w
DOI: 10.1038/s42005-025-02118-w
查核範圍：核對作者稿圖 2、圖 3 及式 3、4，採用文中臨界電流大小定義。

[2] 大阪大學. Resistance is futile: superconducting diodes are the future. 2025. 校方研究說明. https://resou.osaka-u.ac.jp/en/research/2025/20250514_4
DOI: 未提供
查核範圍：Yusuke Kobayashi、Junichi Shiogai 與 Jobu Matsuno 等作者署名大阪大學物理系，並與日本東北大學合作。

[3] Yusuke Kobayashi, Junichi Shiogai, Tsutomu Nojima, Jobu Matsuno. A scaling relation of vortex-induced rectification effects in a superconducting thin-film heterostructure. 2025. 同篇作者稿. https://arxiv.org/abs/2504.12853
DOI: 未提供
查核範圍：查閱熱活化渦旋移動的假設及尺度關係適用區域。

[4] F. Ando 等. Observation of superconducting diode effect. 2020. 延伸論文. https://doi.org/10.1038/s41586-020-2590-4
DOI: 10.1038/s41586-020-2590-4
查核範圍：對照方向相關臨界電流的先前實驗。


---

# 不同溫度的光譜何時能疊成一條曲線？CeRhSn 的兩個晶軸給出不同答案

Anisotropic non-Fermi liquid and dynamical Planckian scaling of a quasi-kagome Kondo lattice system

學門：P07, P04, C04
機構：大阪大學
關係：Shin-ichi Kimura 在大阪大學與廣島大學等合作，分別量測 CeRhSn 面內與面外偏振的光學響應。
機構 ni2026-094：Shin-ichi Kimura 在大阪大學與廣島大學等合作，分別量測 CeRhSn 面內與面外偏振的光學響應。 [1](<https://doi.org/10.1038/s41535-025-00797-w>) [2](<https://resou.osaka-u.ac.jp/en/research/2025/20250820_2>)
狀態：已核算指定推論。核對熱時間與作者稿指數給出的固定尺度振幅比
查核：2026-12-05

## 研究問題

CeRhSn 光譜如何檢驗散逸是否由溫度設定唯一時間尺度？

將光子能量除以熱能，並嘗試用同一冪次修正光譜振幅。只有在多個溫度的共同能量區仍能預測未參與擬合的曲線，這項檢驗才有辨別力。

## 前沿意義

同一晶體的兩個偏振方向提供內部對照，能追問近藤相干與幾何挫折如何共同限制尺度行為。

## 先備理論

- 複電導
- 尺度不變性
- 對數回歸

## 形式系統

```text
σin(ω,T)Tᵅ=F(ℏω/kBT)
```

- σin 為扣背景後重載子電導
- ω 為角頻率
- α 為尺度指數

假設：
- 只比較共同頻率範圍
- 固定溫度單位和一致背景模型

固定無因次頻率，光譜對溫度的對數斜率應為 −α。

## 核心理論推導

### 1. 定義熱時間

```text
τP=ℏ/(kBT)
```

熱能除以 ℏ 給特徵角頻率。40 K 約 191 fs，80 K 約 95.5 fs。 [1](<https://doi.org/10.1038/s41535-025-00797-w>) [4](<https://doi.org/10.1103/RevModPhys.94.041002>)

成立條件：這是比較尺度，實測散射時間可有額外係數。

### 2. 配對對應頻率

```text
x=ωτP，E₂/E₁=T₂/T₁
```

同一 x 要在高溫曲線讀較高光子能量。 [1](<https://doi.org/10.1038/s41535-025-00797-w>) [3](<https://arxiv.org/abs/2402.18176>)

成立條件：E=ℏω，兩段波譜皆有覆蓋。

### 3. 剝離背景

```text
σin=σ₁−σlight−σinter
```

平滑但隨溫度改變的背景也能扭曲尺度指數。 [1](<https://doi.org/10.1038/s41535-025-00797-w>) [3](<https://arxiv.org/abs/2402.18176>)

成立條件：各通道可加，殘餘電導為正才取對數。

### 4. 取固定 x 的比值

```text
α=−ln(σ₂/σ₁)/ln(T₂/T₁)
```

共同函數 F 被消去。若採 1.02，溫度翻倍時振幅比約 0.493。 [1](<https://doi.org/10.1038/s41535-025-00797-w>) [3](<https://arxiv.org/abs/2402.18176>)

成立條件：在同一尺度區間插值。

### 5. 驗證整條曲線

```text
r=ln σin+α ln T−ln F(x)
```

留一溫度估 F，再看殘差是否仍隨 x 或溫度系統改變。對 c 軸重做可檢查方向專一性。 [1](<https://doi.org/10.1038/s41535-025-00797-w>) [3](<https://arxiv.org/abs/2402.18176>)

成立條件：此為交叉驗證延伸，須限制函數複雜度。

## 證據與結果

作者稿在約 80 K 以下、電場沿 a 軸時看到動態尺度行為，圖 4 的最佳 α 約 1.02。 [1](<https://doi.org/10.1038/s41535-025-00797-w>) [3](<https://arxiv.org/abs/2402.18176>)

證據閱讀範圍：full-text
限制：數值依背景扣除和擬合區域而變。

沿 c 軸的資料在作者測試的指數下仍難疊合。 [1](<https://doi.org/10.1038/s41535-025-00797-w>) [3](<https://arxiv.org/abs/2402.18176>)

證據閱讀範圍：full-text
限制：方向依賴支持各向異性解釋，光學疊合無法直接量得多體糾纏量。

## 方法

- 按晶軸拆分光譜。
- 在數個合理背景下重算 σin。
- 插值到共同的 x 格點。

## 未解問題

- 將帶間躍遷背景的協方差帶入後，α 與一的差異是否仍可解析？（編輯延伸提案）[1](<https://doi.org/10.1038/s41535-025-00797-w>) [3](<https://arxiv.org/abs/2402.18176>)
- 單軸應變改變幾何挫折時，兩個偏振的尺度溫區會否一起移動？（編輯延伸提案）[1](<https://doi.org/10.1038/s41535-025-00797-w>) [3](<https://arxiv.org/abs/2402.18176>) [4](<https://doi.org/10.1103/RevModPhys.94.041002>)

## 重現研究設計：核對熱時間與作者稿指數給出的固定尺度振幅比

輸入：精確 SI 常數與作者稿 α≈1.02。重擬合還需偏振電導及背景估計。

1. 按晶軸拆分光譜。
2. 在數個合理背景下重算 σin。
3. 插值到共同的 x 格點。
4. 留一溫度估計並預測振幅，按晶軸報殘差。

基線：α 固定為一，對照由資料自由估計。

診斷：
- 檢查角頻率與普通頻率的 2π 因子。
- 縮小高能端以檢查帶間背景。

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。Thermal times (fs) [190.956, 95.478] predicted ratio 0.49312
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：40、80 K 的熱時間相差兩倍，固定 x 的預測振幅比約 0.493。

## 已執行的數值核對

核對熱時間與作者稿指數給出的固定尺度振幅比

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-036/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-036/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://resou.osaka-u.ac.jp/en/research/2025/20250820_2>) Shin-ichi Kimura 在大阪大學與廣島大學等合作，分別量測 CeRhSn 面內與面外偏振的光學響應。
- [1](<https://doi.org/10.1038/s41535-025-00797-w>) 核對作者稿圖 3、4 及尺度指數的擬合方式。指數與溫度範圍採所讀作者稿。
- [3](<https://arxiv.org/abs/2402.18176>) 核對重載子光譜的背景扣除、a 軸最佳指數與 c 軸對照。
- [4](<https://doi.org/10.1103/RevModPhys.94.041002>) 比對普朗克散逸時間的定義及不同實驗中散射率的物理意義。

## 參考文獻

[1] Shin-ichi Kimura, Muhammad Frassetia Lubis, Hiroshi Watanabe, Yasuyuki Shimura, Toshiro Takabatake. Anisotropic non-Fermi liquid and dynamical Planckian scaling of a quasi-kagome Kondo lattice system. 2025. npj Quantum Materials 原始研究. https://doi.org/10.1038/s41535-025-00797-w
DOI: 10.1038/s41535-025-00797-w
查核範圍：核對作者稿圖 3、4 及尺度指數的擬合方式。指數與溫度範圍採所讀作者稿。

[2] 大阪大學. Heavy fermions entangled: Quantum computing’s new frontier?. 2025. 校方研究說明. https://resou.osaka-u.ac.jp/en/research/2025/20250820_2
DOI: 未提供
查核範圍：Shin-ichi Kimura 在大阪大學與廣島大學等合作，分別量測 CeRhSn 面內與面外偏振的光學響應。

[3] Shin-ichi Kimura, Muhammad Frassetia Lubis, Hiroshi Watanabe, Yasuyuki Shimura, Toshiro Takabatake. Anisotropic Non-Fermi Liquid and Dynamical Planckian Scaling of a Quasi-Kagome Kondo Lattice System. 2024. 同篇作者稿. https://arxiv.org/abs/2402.18176
DOI: 未提供
查核範圍：核對重載子光譜的背景扣除、a 軸最佳指數與 c 軸對照。

[4] S. A. Hartnoll, A. P. Mackenzie. Colloquium: Planckian dissipation in metals. 2022. 延伸論文. https://doi.org/10.1103/RevModPhys.94.041002
DOI: 10.1103/RevModPhys.94.041002
查核範圍：比對普朗克散逸時間的定義及不同實驗中散射率的物理意義。


---

# 十路原子光子介面中，偵測率、耦合率和串擾各代表什麼？

Waveguide-array-based multiplexed photonic interface for an atom array

學門：X05, P03, M06
機構：大阪大學
關係：大阪大學 Takashi Yamamoto 團隊與日本情報通信研究機構、濱松光子合作，將中性原子陣列的放光分配至積體波導。
機構 ni2026-094：大阪大學 Takashi Yamamoto 團隊與日本情報通信研究機構、濱松光子合作，將中性原子陣列的放光分配至積體波導。 [1](<https://doi.org/10.1364/OPTICA.588749>) [2](<https://resou.osaka-u.ac.jp/en/research/2026/20260901_2>)
狀態：已核算指定推論。依作者稿表 I 逐路回算十個耦合率，另估背景及假設獨立時的並行點擊機率
查核：2026-12-05

## 研究問題

十路原子光子實驗中，單路點擊機率低於 0.5%，如何回推出波導耦合效率？

同一個點擊率同時包含原子準備、激發、波導耦合、轉接與偵測。先扣背景再除以已校準的因子，另用空位測試鄰道洩漏。

## 前沿意義

多路化要同時維持空間對準、低串擾與量子態相關。單一路徑的通光效率難以代表網路層的糾纏產生率。

## 先備理論

- 條件機率
- 光學損耗
- 卜瓦松計數

## 形式系統

```text
ηguide ≈ (pon−pbg)/(ηinit ηexc ηadapter ηdet)
```

- pon 是有原子時點擊機率
- pbg 是背景點擊機率
- η 是各段成功率

假設：
- 稀有事件，訊號和背景重疊可略
- 外部效率校準可套用於該通道

將端到端機率按條件機率鏈拆開，保留所求的波導耦合項。

## 核心理論推導

### 1. 計算時間窗背景

```text
pbg=1−exp(−rΔt)
```

16–48 Hz 對 100 ns 約為 1.6–4.8 百萬分之一。 [1](<https://doi.org/10.1364/OPTICA.588749>) [3](<https://arxiv.org/abs/2512.21533>)

成立條件：背景近似平穩卜瓦松過程。

### 2. 處理重疊點擊

```text
ps=(pon−pbg)/(1−pbg)
```

由無點擊機率相乘得到。如此可評估直接減背景的近似誤差。 [1](<https://doi.org/10.1364/OPTICA.588749>) [3](<https://arxiv.org/abs/2512.21533>)

成立條件：背景與訊號獨立，二元讀出。

### 3. 合併外部損耗

```text
ηother≈0.90×0.67×0.80×0.80=0.38592
```

依序納入初始化、激發、光纖轉接及偵測，總效率隨環節相乘。 [1](<https://doi.org/10.1364/OPTICA.588749>) [3](<https://arxiv.org/abs/2512.21533>)

成立條件：採作者稿給的典型數值。

### 4. 反算耦合

```text
ηguide=ps/ηother
```

忽略極小背景時，報告範圍兩端約為 0.285% 和 1.218%。 [1](<https://doi.org/10.1364/OPTICA.588749>) [3](<https://arxiv.org/abs/2512.21533>)

成立條件：端點換算未用個別通道校準。

### 5. 把洩漏相對主通道表示

```text
Cij=10 log₁₀[P(click i ∣ i空,j有)/P(click i ∣ i有)]
```

−20 dB 相當於機率比 1%。需再與無激發時的背景相比，才知道能否分辨洩漏。 [1](<https://doi.org/10.1364/OPTICA.588749>) [3](<https://arxiv.org/abs/2512.21533>)

成立條件：功率或計數機率比，採十倍對數。

### 6. 推估並行收益

```text
Pany=1−∏(1−pi)
```

若十路各有 0.3% 點擊且獨立，至少一路點擊約 2.96%。 [1](<https://doi.org/10.1364/OPTICA.588749>) [3](<https://arxiv.org/abs/2512.21533>)

成立條件：教學假設。遠端糾纏還要滿足額外的符合條件。

## 證據與結果

研究在 32 路波導中展示 10 路耦合，期刊摘要報原子態與光子偏振相關可見度 0.87。 [1](<https://doi.org/10.1364/OPTICA.588749>) [2](<https://resou.osaka-u.ac.jp/en/research/2026/20260901_2>) [4](<https://v4-www1.nict.go.jp/en/press/2026/09/09-1.html>)

證據閱讀範圍：full-text
限制：單一相關可見度不足以完整重建聯合量子態。

作者稿的有原子條件點擊率約 0.11% 至 0.47%，扣其他損耗後估耦合約 0.3% 至 1.2%。 [1](<https://doi.org/10.1364/OPTICA.588749>) [3](<https://arxiv.org/abs/2512.21533>)

證據閱讀範圍：full-text
限制：通道間校準差異與背景不確定度均會傳到耦合估計。

## 方法

- 按原子佔據分類每次試驗。
- 對每路估計有原子與無原子點擊率。
- 逐段傳播校準誤差並估耦合。

## 未解問題

- 通道數增加時，共同對準漂移是否限制每輪至少一次成功的增益？（編輯延伸提案）[1](<https://doi.org/10.1364/OPTICA.588749>) [3](<https://arxiv.org/abs/2512.21533>)
- 若以多組互補偏振基底讀出，考慮偶然符合後能得到多緊的糾纏保真度下限？（編輯延伸提案）[1](<https://doi.org/10.1364/OPTICA.588749>) [3](<https://arxiv.org/abs/2512.21533>) [4](<https://v4-www1.nict.go.jp/en/press/2026/09/09-1.html>)

## 重現研究設計：依作者稿表 I 逐路回算十個耦合率，另估背景及假設獨立時的並行點擊機率

輸入：表 I 十路有原子的條件點擊率與作者估計耦合率，取其列出的有效位數。使用典型效率、100 ns 時窗和背景率。進一步分析需各次原子佔據及光子時間標記。

1. 按原子佔據分類每次試驗。
2. 對每路估計有原子與無原子點擊率。
3. 逐段傳播校準誤差並估耦合。
4. 建立串擾矩陣並以共同漂移分段重估。

基線：以無激發背景對照有鄰道原子、本站空置時的計數。

診斷：
- 低計數以二項區間報上限。
- 改變時間窗檢查偶然點擊比例。

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。Coupling (%) [0.881, 0.7774, 0.9069, 1.0106, 0.6737, 0.3369, 0.9847, 1.2179, 0.285, 0.4923] background ppm [1.6, 4.8] assuming independent channels, any click probability 0.02883
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：忽略極小背景時十路耦合端點約為 0.285%、1.218%。四捨五入到百分比小數一位，十路均與表 I 吻合。

## 已執行的數值核對

依作者稿表 I 逐路回算十個耦合率，另估背景及假設獨立時的並行點擊機率

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-037/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-037/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://resou.osaka-u.ac.jp/en/research/2026/20260901_2>) 大阪大學 Takashi Yamamoto 團隊與日本情報通信研究機構、濱松光子合作，將中性原子陣列的放光分配至積體波導。
- [1](<https://doi.org/10.1364/OPTICA.588749>) 核對期刊摘要及作者稿表 I、圖 3 附近的條件偵測機率、效率因子和串擾對照。
- [3](<https://arxiv.org/abs/2512.21533>) 依表 I 附近數值回推波導耦合與背景，保留作者稿的版本。
- [4](<https://v4-www1.nict.go.jp/en/press/2026/09/09-1.html>) 核對合作分工、實際展示通道數與未來擴展目標。

## 參考文獻

[1] Yuya Maeda, Toshiki Kobayashi, Takuma Ueno, Kentaro Shibata, Shinichi Takenaka, Kazuki Ito, Yuma Fujiwara, Shigehito Miki, Hirotaka Terai, Tsuyoshi Kodama, Hideki Shimoi, Rikizo Ikuta, Makoto Yamashita, Shuta Nakajima, Takashi Yamamoto. Waveguide-array-based multiplexed photonic interface for an atom array. 2026. Optica 原始研究. https://doi.org/10.1364/OPTICA.588749
DOI: 10.1364/OPTICA.588749
查核範圍：核對期刊摘要及作者稿表 I、圖 3 附近的條件偵測機率、效率因子和串擾對照。

[2] 大阪大學. A Multiplexed Quantum Photonic Interface for Neutral-Atom Quantum Computers. 2026. 校方研究說明. https://resou.osaka-u.ac.jp/en/research/2026/20260901_2
DOI: 未提供
查核範圍：大阪大學 Takashi Yamamoto 團隊與日本情報通信研究機構、濱松光子合作，將中性原子陣列的放光分配至積體波導。

[3] Yuya Maeda, Toshiki Kobayashi, Takuma Ueno, Kentaro Shibata, Shinichi Takenaka, Kazuki Ito, Yuma Fujiwara, Shigehito Miki, Hirotaka Terai, Tsuyoshi Kodama, Hideki Shimoi, Rikizo Ikuta, Makoto Yamashita, Shuta Nakajima, Takashi Yamamoto. Waveguide-array-based multiplexed photonic interface for atom array. 2025. 同篇作者稿. https://arxiv.org/abs/2512.21533
DOI: 未提供
查核範圍：依表 I 附近數值回推波導耦合與背景，保留作者稿的版本。

[4] NICT. A Multiplexed Quantum Photonic Interface for Neutral-Atom Quantum Computers. 2026. 機構說明. https://v4-www1.nict.go.jp/en/press/2026/09/09-1.html
DOI: 未提供
查核範圍：核對合作分工、實際展示通道數與未來擴展目標。


---

# 把晶體從藍光壓到黃光，37.4 奈米每吉帕相當於多少能量變化？

Pressure-induced fluorescence enhancement and highly sensitive colour change of anthracene-introduced phenacene derivatives in solid state

學門：C04, C05, P03
機構：大阪大學
關係：大阪大學 Ryusei Oketani 與合作者以發光光譜、拉曼與同步輻射繞射比較兩種芳香烴晶體。
機構 ni2026-094：大阪大學 Ryusei Oketani 與合作者以發光光譜、拉曼與同步輻射繞射比較兩種芳香烴晶體。 [1](<https://doi.org/10.1039/D6TC01401A>) [2](<https://resou.osaka-u.ac.jp/en/research/2026/20260916_1>)
狀態：已核算指定推論。依兩端峰位核對波長與能量的平均壓力靈敏度
查核：2026-12-05

## 研究問題

受壓晶體的放光峰紅移 131 nm，為何用能量刻度讀出的靈敏度隨起始波長而變？

波長與光子能量互為倒數。同樣的波長位移在短波端對應更大的能量變化。將峰位與亮度分開記錄，才看得清壓縮如何改變發光態。

## 前沿意義

壓力同時改變堆疊間距與分子振動。光子能量可約束能階差，發光強度還受吸收、非輻射衰減和收光幾何影響。

## 先備理論

- 光譜座標轉換
- 微分靈敏度
- 晶格應變

## 形式系統

```text
dE/dP=−(hc/λ²)dλ/dP
```

- P 是壓力
- λ 是真空波長
- E 是該波長的光子能量

假設：
- 追蹤同一波長峰位置
- 以 hc≈1239.84 eV nm 換算

即使波長對壓力為直線，能量曲線的局部斜率仍會改變。

## 核心理論推導

### 1. 以端點求割線

```text
Δλ/ΔP=(589−458)/3.5
```

得到約 37.43 nm/GPa，與期刊摘要相符。 [1](<https://doi.org/10.1039/D6TC01401A>) [2](<https://resou.osaka-u.ac.jp/en/research/2026/20260916_1>)

成立條件：起點壓力相對 3.5 GPa 可略。

### 2. 換算光子能量

```text
E=hc/λ
```

兩個峰的光子能量約為 2.707 和 2.105 eV。 [1](<https://doi.org/10.1039/D6TC01401A>) [2](<https://resou.osaka-u.ac.jp/en/research/2026/20260916_1>) [4](<https://physics.nist.gov/cuu/pdf/wallet_2022.pdf>)

成立條件：以原波長峰作標記。

### 3. 直接取能量差

```text
ΔE=hc(1/589−1/458)
```

能量減少約 0.602 eV，平均斜率約 −0.172 eV/GPa。 [1](<https://doi.org/10.1039/D6TC01401A>) [2](<https://resou.osaka-u.ac.jp/en/research/2026/20260916_1>) [4](<https://physics.nist.gov/cuu/pdf/wallet_2022.pdf>)

成立條件：波長以 nm 計。

### 4. 比較兩端局部尺度

```text
abs(E′₄₅₈/E′₅₈₉)=(589/458)²
```

若兩端 dλ/dP 相同，短波端能量靈敏度約高 65%。 [1](<https://doi.org/10.1039/D6TC01401A>) [4](<https://physics.nist.gov/cuu/pdf/wallet_2022.pdf>)

成立條件：相等斜率是用來分離座標效應的假設。

### 5. 轉換整條光譜

```text
IE(E)=Iλ(λ)λ²/(hc)
```

要求同一小區間的積分光子數相同。乘上的 Jacobian 可改變寬譜峰位置。 [1](<https://doi.org/10.1039/D6TC01401A>) [4](<https://physics.nist.gov/cuu/pdf/wallet_2022.pdf>)

成立條件：兩者皆為每單位橫軸的光子計數密度，已校正響應。

## 證據與結果

較細長分子的晶體在壓力升至 3.5 GPa 時，峰位從 458 移到 589 nm。 [1](<https://doi.org/10.1039/D6TC01401A>) [2](<https://resou.osaka-u.ac.jp/en/research/2026/20260916_1>) [3](<https://ir.library.osaka-u.ac.jp/repo/ouka/all/106094/>)

證據閱讀範圍：abstract
限制：兩端點給平均靈敏度，區間內線性程度需更多壓力點。

校方列出 0.4 至 1.4 GPa 間亮度約增至 1.7 倍，並報告卸壓後光譜恢復。 [1](<https://doi.org/10.1039/D6TC01401A>) [2](<https://resou.osaka-u.ac.jp/en/research/2026/20260916_1>)

證據閱讀範圍：abstract
限制：亮度資料的壓力範圍短於完整紅移區間。

## 方法

- 逐次校準光譜響應並保留壓力歷史。
- 在波長域擬合峰位和峰寬。
- 分別轉換峰位與完整計數密度。

## 未解問題

- 若把峰能量對層間距作圖，不同分子及壓力循環是否落在共同曲線？（編輯延伸提案）[1](<https://doi.org/10.1039/D6TC01401A>) [2](<https://resou.osaka-u.ac.jp/en/research/2026/20260916_1>)
- 同時量絕對量子產率與壽命，增亮可分配給輻射與非輻射速率各多少？（編輯延伸提案）[1](<https://doi.org/10.1039/D6TC01401A>) [3](<https://ir.library.osaka-u.ac.jp/repo/ouka/all/106094/>)

## 重現研究設計：依兩端峰位核對波長與能量的平均壓力靈敏度

輸入：使用 458、589 nm 和 3.5 GPa。局部校準需逐壓力光譜和壓力誤差。

1. 逐次校準光譜響應並保留壓力歷史。
2. 在波長域擬合峰位和峰寬。
3. 分別轉換峰位與完整計數密度。
4. 對照加壓與卸壓的能量斜率及積分亮度。

基線：以端點割線對照局部平滑斜率。

診斷：
- 檢查座標轉換前後總計數。
- 將峰重疊造成的漂移與單一峰移動分開。

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。37.4286 nm/GPa, -0.60208 eV, -0.17202 eV/GPa, illustrative slope ratio 1.6539
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：平均波長斜率 37.43 nm/GPa，能量斜率約 −0.172 eV/GPa。

## 已執行的數值核對

依兩端峰位核對波長與能量的平均壓力靈敏度

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-038/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-038/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://resou.osaka-u.ac.jp/en/research/2026/20260916_1>) 大阪大學 Ryusei Oketani 與合作者以發光光譜、拉曼與同步輻射繞射比較兩種芳香烴晶體。
- [1](<https://doi.org/10.1039/D6TC01401A>) 核對大阪大學典藏摘要中的波長靈敏度與校方說明中的兩段壓力範圍。
- [3](<https://ir.library.osaka-u.ac.jp/repo/ouka/all/106094/>) 典藏書目及摘要。核對壓致增亮範圍、最高壓和總紅移。
- [4](<https://physics.nist.gov/cuu/pdf/wallet_2022.pdf>) 依 NIST SP 959 核對國際單位制基本常數和能量換算。

## 參考文獻

[1] Ryusei Oketani, Kaisei Niibori, Hikaru Sotome, Yuki Nakamoto, Naohisa Hirao, Hirokazu Kadobayashi, Ryoya Kamiyama, Hiroyasu Sato, Ichiro Hisaki. Pressure-induced fluorescence enhancement and highly sensitive colour change of anthracene-introduced phenacene derivatives in solid state. 2026. Journal of Materials Chemistry C 原始研究. https://doi.org/10.1039/D6TC01401A
DOI: 10.1039/D6TC01401A
查核範圍：核對大阪大學典藏摘要中的波長靈敏度與校方說明中的兩段壓力範圍。

[2] 大阪大學. Crystal brightens and changes color under pressure. 2026. 校方研究說明. https://resou.osaka-u.ac.jp/en/research/2026/20260916_1
DOI: 未提供
查核範圍：大阪大學 Ryusei Oketani 與合作者以發光光譜、拉曼與同步輻射繞射比較兩種芳香烴晶體。

[3] Ryusei Oketani, Kaisei Niibori, Hikaru Sotome, Yuki Nakamoto, Naohisa Hirao, Hirokazu Kadobayashi, Ryoya Kamiyama, Hiroyasu Sato, Ichiro Hisaki. Pressure-induced fluorescence enhancement and highly sensitive colour change of anthracene-introduced phenacene derivatives in solid state. 2026. 大阪大學典藏書目與摘要. https://ir.library.osaka-u.ac.jp/repo/ouka/all/106094/
DOI: 未提供
查核範圍：典藏書目及摘要。核對壓致增亮範圍、最高壓和總紅移。

[4] NIST. 2022 CODATA Recommended Values of the Fundamental Constants of Physics and Chemistry. 2024. 方法或常數. https://physics.nist.gov/cuu/pdf/wallet_2022.pdf
DOI: 未提供
查核範圍：依 NIST SP 959 核對國際單位制基本常數和能量換算。


---

# 近紅外放光量子產率達 0.66，能否只靠一個壽命推回輻射速率？

High quantum yield NIR emission via charge transfer states in buckybowl-TPA based D–A systems

學門：C03, C04, P05
機構：大阪大學
關係：大阪大學 Yumi Yakiyama、Junyi Han 等與慶應義塾大學合作研究碗形受體 TPA-TOS 的近紅外放光。篇名、DOI 與量子產率以皇家化學學會期刊為準。
機構 ni2026-094：大阪大學 Yumi Yakiyama、Junyi Han 等與慶應義塾大學合作研究碗形受體 TPA-TOS 的近紅外放光。篇名、DOI 與量子產率以皇家化學學會期刊為準。 [1](<https://doi.org/10.1039/D5QM00818B>) [2](<https://resou.osaka-u.ac.jp/en/research/2026/20260210_2>)
狀態：已核算指定推論。用相同產率的兩個教學模型檢查速率可辨識性
查核：2026-12-05

## 研究問題

碗形分子 TPA-TOS 的放光量子產率約 0.66，這個數字能決定單重態的輻射速率嗎？

先推導單一激發態的標準關係，再把單重態、三重態往返加回模型。不同路徑能產生相同總光子數，延遲光的譜形與溫度依賴提供額外約束。

## 前沿意義

電荷轉移、熱活化延遲螢光與磷光能在不同時間窗重疊。使用錯誤的動力學模型，即使精確測得總產率也會誤判速率。

## 先備理論

- 激發態動力學
- 連立線性微分方程
- 光子收支

## 形式系統

```text
Φ = ∫₀^∞ [kF S(t)+kP T(t)]dt
```

- S 是單重態佔據
- T 是三重態佔據
- kF 與 kP 是輻射速率

假設：
- 弱激發且無多激子效應
- 用兩個有效態作教學近似，其他通道合併進損耗

每吸收一個光子後，沿時間累加單重態螢光與三重態磷光的光子機率。

## 核心理論推導

### 1. 先解單態模型

```text
S(t)=exp[−(kF+knr)t]
```

若只有兩條不可逆衰減路徑，積分壽命 τ=1/(kF+knr)。 [1](<https://doi.org/10.1039/D5QM00818B>) [4](<https://doi.org/10.1351/goldbook.Q04991>)

成立條件：初始 S=1，速率與時間無關。

### 2. 檢查單態反推

```text
Φ=kFτ，kF/knr=Φ/(1−Φ)
```

代入 0.66 得 1.94。這只是單態反推的條件值。 [1](<https://doi.org/10.1039/D5QM00818B>) [4](<https://doi.org/10.1351/goldbook.Q04991>)

成立條件：所有放光皆來自單一態。

### 3. 把往返寫成矩陣

```text
d(S,T)ᵀ/dt=−M(S,T)ᵀ，M=[[a,−b],[−c,d]]
```

c 是去三重態的速率，b 是回單重態的速率。a、d 各含該態所有離開速率。 [1](<https://doi.org/10.1039/D5QM00818B>) [3](<https://pubs.rsc.org/en/content/articlehtml/2026/qm/d5qm00818b>)

成立條件：忽略額外電荷分離態的顯式時間演化。

### 4. 對時間積分

```text
∫(S,T)ᵀdt=M⁻¹(1,0)ᵀ=(d,c)ᵀ/(ad−bc)
```

長時間兩態都回到零。積分佔據包含反覆返回的貢獻。 [1](<https://doi.org/10.1039/D5QM00818B>) [3](<https://pubs.rsc.org/en/content/articlehtml/2026/qm/d5qm00818b>)

成立條件：ad>bc 且 a、d 為正。

### 5. 分解發光

```text
Φ=(kF d+kP c)/(ad−bc)
```

單一總量只能限制一個組合。示例令 a=d=1、b=0、c=0.4、kF=0.5、kP=0.4，也得到 0.66。 [1](<https://doi.org/10.1039/D5QM00818B>) [3](<https://pubs.rsc.org/en/content/articlehtml/2026/qm/d5qm00818b>) [4](<https://doi.org/10.1351/goldbook.Q04991>)

成立條件：示例速率以同一任意時間單位表示，剩餘非輻射速率非負。

## 證據與結果

作者報告氮氣下己烷中的 TPA-TOS 在約 703 nm 放光，量子產率約 0.66。 [1](<https://doi.org/10.1039/D5QM00818B>) [3](<https://pubs.rsc.org/en/content/articlehtml/2026/qm/d5qm00818b>) [4](<https://doi.org/10.1351/goldbook.Q04991>)

證據閱讀範圍：full-text
限制：分母為吸收光子數。光譜峰值無法直接取代積分光子數。

非極性溶劑有強近紅外發光，乙腈中呈較弱而快速的放光。作者討論延遲螢光、室溫磷光及電荷分離。 [1](<https://doi.org/10.1039/D5QM00818B>) [3](<https://pubs.rsc.org/en/content/articlehtml/2026/qm/d5qm00818b>)

證據閱讀範圍：full-text
限制：對個別態的歸屬還倚賴時間解析光譜和模型。

## 方法

- 按吸收光子數校準不同溶劑的光譜。
- 以儀器響應卷積候選衰減。
- 同時擬合早期及延遲光子數並限制速率非負。

## 未解問題

- 將不同溫度的延遲光譜聯合擬合，能否分離反系間竄越與三重態直接放光？（編輯延伸提案）[1](<https://doi.org/10.1039/D5QM00818B>) [3](<https://pubs.rsc.org/en/content/articlehtml/2026/qm/d5qm00818b>)
- 控制吸收光子數與溶氧後，溶劑極性和黏度對非輻射速率各提供多少解釋？（編輯延伸提案）[1](<https://doi.org/10.1039/D5QM00818B>) [3](<https://pubs.rsc.org/en/content/articlehtml/2026/qm/d5qm00818b>) [4](<https://doi.org/10.1351/goldbook.Q04991>)

## 重現研究設計：用相同產率的兩個教學模型檢查速率可辨識性

輸入：目標產率採文中約 0.66。兩態速率為構造反例所設。實驗延伸需分時光譜與絕對產率。

1. 按吸收光子數校準不同溶劑的光譜。
2. 以儀器響應卷積候選衰減。
3. 同時擬合早期及延遲光子數並限制速率非負。
4. 以不同溫度的保留光譜比較模型。

基線：比較單態與可往返的雙態模型。

診斷：
- 檢查所有分支機率和為一。
- 掃描反系間竄越速率，畫出可容許的參數範圍。

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。Illustrative yields 0.66, 0.66. Single-state rate ratio 1.9412
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：兩模型均得 0.66，但直接螢光貢獻分別為 0.66 與 0.50。

## 已執行的數值核對

用相同產率的兩個教學模型檢查速率可辨識性

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-039/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-039/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://resou.osaka-u.ac.jp/en/research/2026/20260210_2>) 大阪大學 Yumi Yakiyama、Junyi Han 等與慶應義塾大學合作研究碗形受體 TPA-TOS 的近紅外放光。篇名、DOI 與量子產率以皇家化學學會期刊為準。
- [1](<https://doi.org/10.1039/D5QM00818B>) 讀取 RSC 期刊摘要及溶劑光譜、時間解析討論段落。校方英文稿末尾的 DOI 指向其他出版品，本文依期刊頁修正。
- [3](<https://pubs.rsc.org/en/content/articlehtml/2026/qm/d5qm00818b>) 核對己烷、氮氣及 703 nm 放光條件，對照乙腈中的快速衰減與補充光譜。
- [4](<https://doi.org/10.1351/goldbook.Q04991>) 核對光化學量子產率的分母為吸收的光子數。

## 參考文獻

[1] Yumi Yakiyama, Junyi Han, Hayato Sakai, Taku Hasobe, Youhei Takeda, Ryohei Kishi, Kei Ohkubo, Hidehiro Sakurai. High quantum yield NIR emission via charge transfer states in buckybowl-TPA based D–A systems. 2026. Materials Chemistry Frontiers 原始研究. https://doi.org/10.1039/D5QM00818B
DOI: 10.1039/D5QM00818B
查核範圍：讀取 RSC 期刊摘要及溶劑光譜、時間解析討論段落。校方英文稿末尾的 DOI 指向其他出版品，本文依期刊頁修正。

[2] 大阪大學. Generating light that deeply penetrates the body by engineering molecular shape. 2026. 校方研究說明. https://resou.osaka-u.ac.jp/en/research/2026/20260210_2
DOI: 未提供
查核範圍：大阪大學 Yumi Yakiyama、Junyi Han 等與慶應義塾大學合作研究碗形受體 TPA-TOS 的近紅外放光。篇名、DOI 與量子產率以皇家化學學會期刊為準。

[3] Yumi Yakiyama, Junyi Han, Hayato Sakai, Taku Hasobe, Youhei Takeda, Ryohei Kishi, Kei Ohkubo, Hidehiro Sakurai. High quantum yield NIR emission via charge transfer states in buckybowl-TPA based D–A systems. 2026. 同篇公開版本. https://pubs.rsc.org/en/content/articlehtml/2026/qm/d5qm00818b
DOI: 未提供
查核範圍：核對己烷、氮氣及 703 nm 放光條件，對照乙腈中的快速衰減與補充光譜。

[4] IUPAC. Quantum yield. 頁面未標年份. 方法或常數. https://doi.org/10.1351/goldbook.Q04991
DOI: 10.1351/goldbook.Q04991
查核範圍：核對光化學量子產率的分母為吸收的光子數。


---

# 量子反常霍爾平台上，電阻與電導為何差了一點？

Experimental Observation of the Quantum Anomalous Hall Effect in a Magnetic Topological Insulator

學門：P07, P05, M02
機構：北京清華大學與中國科學院物理研究所
關係：Chang、Xue 等作者列清華物理系，另有中科院與史丹佛合作者。
機構 ni2026-008：Chang、Xue 等作者列清華物理系，另有中科院與史丹佛合作者。 [2](<https://arxiv.org/pdf/1605.08829>) [3](<https://www.tsinghua.edu.cn/en/info/1418/14914.htm>)
狀態：查讀作者稿指定段落，已執行局部數值核對。
查核：2026-12-05

## 研究問題

零外加磁場時霍爾電阻已接近 h/e²，為什麼霍爾電導仍低於 e²/h？

在約 30 mK 與電中性閘壓附近，作者量到零場縱向片電阻約 0.098 h/e²，霍爾角約 84.4°，並報告約 0.987 e²/h 的橫向電導平台。 薄膜沿電流方向仍有耗散。兩個方向的電場同時參與矩陣反演，縱向電阻的平方會進入分母。即使橫向值恰為一個電阻量子，仍會留下二階修正。

## 前沿意義

平台支持手徵邊緣輸運。單一電阻比值無法區分殘餘體導電、磁疇與接點混合。 能否藉非局域電阻與樣品寬度依賴分離邊緣與體傳導？

## 先備理論

- 線性響應
- 二階矩陣反演
- 拓樸能帶

## 形式系統

```text
gₓᵧ=y/(x²+y²)
```

- x、y 分別是以 h/e² 正規化的縱向與橫向片電阻
- g 是以 e²/h 正規化的片電導，角度取絕對值

假設：
- 面內近似等向，取正磁化方向。
- 張量可逆。

由 E=ρJ 解回 J，得到橫向電導。

## 核心理論推導

### 1. 寫出橫向響應

```text
ρ=[[x,−y],[y,x]]
```

磁化破壞時間反演，允許反對稱的橫向項。 [1](<https://doi.org/10.1126/science.1234414>) [2](<https://arxiv.org/pdf/1605.08829>)

成立條件：面內近似等向，取正磁化方向。

### 2. 求行列式

```text
det ρ=x²+y²
```

兩個非對角元異號，因此相乘後在行列式中貢獻正項。 [1](<https://doi.org/10.1126/science.1234414>) [2](<https://arxiv.org/pdf/1605.08829>)

成立條件：電流與電場採同一座標。

### 3. 反演片電阻

```text
gₓᵧ=y/(x²+y²)
```

由 E=ρJ 解回 J，得到橫向電導。 [1](<https://doi.org/10.1126/science.1234414>) [2](<https://arxiv.org/pdf/1605.08829>)

成立條件：張量可逆。

### 4. 量化偏差

```text
y=1 時 gₓᵧ=1−x²+O(x⁴)
```

小耗散使平台偏離整數，首項與縱向電阻平方成正比。 [1](<https://doi.org/10.1126/science.1234414>) [2](<https://arxiv.org/pdf/1605.08829>)

成立條件：固定橫向值且 x 遠小於一。

### 5. 核對角度

```text
θ=atan(y/x)≈84.4°
```

橫向電壓遠大於縱向電壓，仍與理想直角相差數度。 [1](<https://doi.org/10.1126/science.1234414>) [2](<https://arxiv.org/pdf/1605.08829>)

成立條件：取 x=0.098、y≈1。

## 證據與結果

在約 30 mK 與電中性閘壓附近，作者量到零場縱向片電阻約 0.098 h/e²，霍爾角約 84.4°，並報告約 0.987 e²/h 的橫向電導平台。 [1](<https://doi.org/10.1126/science.1234414>) [2](<https://arxiv.org/pdf/1605.08829>)

證據閱讀範圍：full-text
限制：平台支持手徵邊緣輸運。單一電阻比值無法區分殘餘體導電、磁疇與接點混合。

以取整橫向值算得 gₓᵧ 約 0.9905，霍爾角約 84.4°。保留與原文平台相差約 0.0035 的結果。 [2](<https://arxiv.org/pdf/1605.08829>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。橫向值取整會改變反演結果。

## 方法

- 求行列式。兩個非對角元異號，因此相乘後在行列式中貢獻正項。
- 反演片電阻。由 E=ρJ 解回 J，得到橫向電導。
- 量化偏差。小耗散使平台偏離整數，首項與縱向電阻平方成正比。

## 未解問題

- 能否藉非局域電阻與樣品寬度依賴分離邊緣與體傳導？（編輯延伸提案）[2](<https://arxiv.org/pdf/1605.08829>)
- 若以閘壓改變載子密度，理論中的交換能隙與耗散極小值是否對齊？（編輯延伸提案）[2](<https://arxiv.org/pdf/1605.08829>) [4](<https://doi.org/10.1126/science.1187485>)

## 重現研究設計：局部核算與敏感度檢查

輸入：縱向 0.098，橫向取理想近似 1。

1. 對照作者稿。對照圖 2A–D 的零場閘壓掃描與電導換算，並讀高場耗散討論。
2. 兩個非對角元異號，因此相乘後在行列式中貢獻正項。 先核算 det ρ=x²+y²，檢查條件是否成立。
3. 執行 python3 check.py，記下輸出並與下列預期結果比對。橫向值取整會改變反演結果。
4. 進一步改變假設。用逐點讀取的兩分量重算並比較磁化反轉前後的符號。

基線：與作者平台 0.987 及霍爾角 84.4° 比較。

診斷：
- 橫向值取整會改變反演結果。
- 用逐點讀取的兩分量重算並比較磁化反轉前後的符號。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：以取整橫向值算得 gₓᵧ 約 0.9905，霍爾角約 84.4°。保留與原文平台相差約 0.0035 的結果。

## 已執行的數值核對

以取整橫向值算得 gₓᵧ 約 0.9905，霍爾角約 84.4°。保留與原文平台相差約 0.0035 的結果。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-040/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-040/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://arxiv.org/pdf/1605.08829>) 對照圖 2A–D 的零場閘壓掃描與電導換算，並讀高場耗散討論。
- [4](<https://doi.org/10.1126/science.1187485>) 核對篇名與書目，供比較相關方法及測量背景。
- [1](<https://doi.org/10.1126/science.1234414>) 引用時查核正式出版版本。

## 參考文獻

[1] Cui-Zu Chang, Jinsong Zhang, Xiao Feng 等. Experimental Observation of the Quantum Anomalous Hall Effect in a Magnetic Topological Insulator. 2013. Science. https://doi.org/10.1126/science.1234414
DOI: 10.1126/science.1234414
查核範圍：正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。

[2] Cui-Zu Chang, Jinsong Zhang, Xiao Feng 等. Experimental Observation of the Quantum Anomalous Hall Effect in a Magnetic Topological Insulator（作者稿）. 2016. arXiv 1605.08829，年份採首版. https://arxiv.org/pdf/1605.08829
DOI: 未提供
查核範圍：對照圖 2A–D 的零場閘壓掃描與電導換算，並讀高場耗散討論。

[3] 北京清華大學. The Experimental Realization of the Quantum Anomalous Hall Effect. 頁面未標年份. 研究機構或團隊資料. https://www.tsinghua.edu.cn/en/info/1418/14914.htm
DOI: 未提供
查核範圍：Chang、Xue 等作者列清華物理系，另有中科院與史丹佛合作者。 作者單位以論文署名為準。

[4] Rui Yu, Wei Zhang, Hai-Jun Zhang 等. Quantized Anomalous Hall Effect in Magnetic Topological Insulators. 2010. Science. https://doi.org/10.1126/science.1187485
DOI: 10.1126/science.1187485
查核範圍：核對篇名與書目，供比較相關方法及測量背景。


---

# 擴散取樣為何能跳過許多小步？從半對數訊噪比推導 DPM-Solver

DPM-Solver: A Fast ODE Solver for Diffusion Probabilistic Model Sampling in Around 10 Steps

學門：X01, M07, X02
機構：北京清華大學與中國人民大學
關係：Lu、Zhu 等作者列清華大學電腦科學與技術系，合作者另列中國人民大學。
機構 ni2026-008：Lu、Zhu 等作者列清華大學電腦科學與技術系，合作者另列中國人民大學。 [2](<https://arxiv.org/pdf/2206.00927v3>) [3](<https://ml.cs.tsinghua.edu.cn/publications.html>)
狀態：查讀作者稿指定段落，已執行局部數值核對。
查核：2026-12-05

## 研究問題

如何把擴散常微分方程中可以精確處理的部分抽出來，節省神經網路呼叫？

作者在 CIFAR-10 報告呼叫 10 與 20 次的 FID 分別為 4.70 與 2.87。論文用不同階數配置分配有限呼叫次數。 先把狀態除以訊號尺度，再用半對數訊噪比當時間。線性傳播與指數權重可解析積分，只需近似沿途的網路輸出。

## 前沿意義

FID 反映整個生成樣本分布。積分階數描述局部數值誤差，兩者之間還隔著模型偏差與評估樣本量。 固定呼叫預算時，能否以局部曲率分配步長並改善最壞誤差？

## 先備理論

- 常微分方程
- 變數變換
- 泰勒展開

## 形式系統

```text
xₜ/αₜ=xₛ/αₛ−∫[λₛ, λₜ] exp(−λ) ε(λ) dλ
```

- α 是訊號尺度，σ 是擾動標準差
- λ 是半對數訊噪比，ε 是模型預測的噪音
- s、t 分別是本步起點、終點

假設：
- α、σ 為正且 λ 單調。
- 解在區間內存在。

積分上下限為兩端的 λ 值，網路輸出隨軌跡改變。

## 核心理論推導

### 1. 改寫時間

```text
λ=ln(α/σ)，h=λₜ−λₛ
```

反向取樣由低訊噪比走向高訊噪比。 [1](<https://proceedings.neurips.cc/paper_files/paper/2022/hash/260a14acce2a89dad36adc8eefe7c59e-Abstract-Conference.html>) [2](<https://arxiv.org/pdf/2206.00927v3>)

成立條件：α、σ 為正且 λ 單調。

### 2. 移除線性項

```text
d(x/α)/dλ=−exp(−λ)ε
```

商數微分消去與 x 成正比的漂移，再用噪音參數化改寫分數函數。 [1](<https://proceedings.neurips.cc/paper_files/paper/2022/hash/260a14acce2a89dad36adc8eefe7c59e-Abstract-Conference.html>) [2](<https://arxiv.org/pdf/2206.00927v3>)

成立條件：採論文的機率流 ODE。

### 3. 沿解軌跡積分

```text
xₜ/αₜ=xₛ/αₛ−∫[λₛ, λₜ] exp(−λ) ε(λ) dλ
```

積分上下限為兩端的 λ 值，網路輸出隨軌跡改變。 [1](<https://proceedings.neurips.cc/paper_files/paper/2022/hash/260a14acce2a89dad36adc8eefe7c59e-Abstract-Conference.html>) [2](<https://arxiv.org/pdf/2206.00927v3>)

成立條件：解在區間內存在。

### 4. 凍結噪音預測

```text
xₜ≈(αₜ/αₛ)xₛ−σₜ expm1(h)εₛ
```

對指數權重精確積分，在小步長時用 expm1 避免相消。 [1](<https://proceedings.neurips.cc/paper_files/paper/2022/hash/260a14acce2a89dad36adc8eefe7c59e-Abstract-Conference.html>) [2](<https://arxiv.org/pdf/2206.00927v3>)

成立條件：把 ε 近似為起點值。

### 5. 估算截斷誤差

```text
∫₀ʰ exp(−u)u du=1−(1+h)exp(−h)
```

被略去的一次變化乘上這個矩，其小步長首項為 h²/2。 [1](<https://proceedings.neurips.cc/paper_files/paper/2022/hash/260a14acce2a89dad36adc8eefe7c59e-Abstract-Conference.html>) [2](<https://arxiv.org/pdf/2206.00927v3>)

成立條件：沿解的一階導數有界，尺度固定。

## 證據與結果

作者在 CIFAR-10 報告呼叫 10 與 20 次的 FID 分別為 4.70 與 2.87。論文用不同階數配置分配有限呼叫次數。 [1](<https://proceedings.neurips.cc/paper_files/paper/2022/hash/260a14acce2a89dad36adc8eefe7c59e-Abstract-Conference.html>) [2](<https://arxiv.org/pdf/2206.00927v3>)

證據閱讀範圍：full-text
限制：FID 反映整個生成樣本分布。積分階數描述局部數值誤差，兩者之間還隔著模型偏差與評估樣本量。

教學例得到 1.8。論文兩個 FID 相差 1.83，較低值相對下降約 38.94%。 [2](<https://arxiv.org/pdf/2206.00927v3>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。範例只測一階更新和分數的算術差。

## 方法

- 移除線性項。商數微分消去與 x 成正比的漂移，再用噪音參數化改寫分數函數。
- 沿解軌跡積分。積分上下限為兩端的 λ 值，網路輸出隨軌跡改變。
- 凍結噪音預測。對指數權重精確積分，在小步長時用 expm1 避免相消。

## 未解問題

- 固定呼叫預算時，能否以局部曲率分配步長並改善最壞誤差？（編輯延伸提案）[2](<https://arxiv.org/pdf/2206.00927v3>)
- 強引導下的噪音預測變化較快時，多步歷史值會累積多少偏差？（編輯延伸提案）[2](<https://arxiv.org/pdf/2206.00927v3>) [4](<https://github.com/LuChengTHU/dpm-solver>)

## 重現研究設計：局部核算與敏感度檢查

輸入：令 α 恆為一、σ 由 1 降至 0.5，取 xₛ=2、ε=0.4。另讀作者兩個 FID。

1. 對照作者稿。讀命題中的擴散 ODE 積分表示、第一階更新、CIFAR-10 摘要指標。
2. 商數微分消去與 x 成正比的漂移，再用噪音參數化改寫分數函數。 先核算 d(x/α)/dλ=−exp(−λ)ε，檢查條件是否成立。
3. 執行 python3 check.py，記下輸出並與下列預期結果比對。範例只測一階更新和分數的算術差。
4. 進一步改變假設。令噪音對 λ 呈線性，再把步長減半觀察誤差比例。

基線：常數噪音下的精確積分。

診斷：
- 範例只測一階更新和分數的算術差。
- 令噪音對 λ 呈線性，再把步長減半觀察誤差比例。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：教學例得到 1.8。論文兩個 FID 相差 1.83，較低值相對下降約 38.94%。

## 已執行的數值核對

教學例得到 1.8。論文兩個 FID 相差 1.83，較低值相對下降約 38.94%。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-041/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-041/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://arxiv.org/pdf/2206.00927v3>) 讀命題中的擴散 ODE 積分表示、第一階更新、CIFAR-10 摘要指標。
- [4](<https://github.com/LuChengTHU/dpm-solver>) 延伸對讀。比較單步與多步更新的模型呼叫次數。
- [1](<https://proceedings.neurips.cc/paper_files/paper/2022/hash/260a14acce2a89dad36adc8eefe7c59e-Abstract-Conference.html>) 引用時查核正式出版版本。

## 參考文獻

[1] Cheng Lu, Yuhao Zhou, Fan Bao 等. DPM-Solver: A Fast ODE Solver for Diffusion Probabilistic Model Sampling in Around 10 Steps. 2022. NeurIPS 2022. https://proceedings.neurips.cc/paper_files/paper/2022/hash/260a14acce2a89dad36adc8eefe7c59e-Abstract-Conference.html
DOI: 未提供
查核範圍：正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。

[2] Cheng Lu, Yuhao Zhou, Fan Bao 等. DPM-Solver: A Fast ODE Solver for Diffusion Probabilistic Model Sampling in Around 10 Steps（作者稿）. 2022. arXiv 2206.00927v3，年份採首版. https://arxiv.org/pdf/2206.00927v3
DOI: 未提供
查核範圍：讀命題中的擴散 ODE 積分表示、第一階更新、CIFAR-10 摘要指標。

[3] 北京清華大學 TSAIL. TSAIL publications. 頁面未標年份. 研究機構或團隊資料. https://ml.cs.tsinghua.edu.cn/publications.html
DOI: 未提供
查核範圍：Lu、Zhu 等作者列清華大學電腦科學與技術系，合作者另列中國人民大學。 作者單位以論文署名為準。

[4] LuChengTHU. LuChengTHU/dpm-solver 作者程式. 頁面未標年份. 作者專案入口. https://github.com/LuChengTHU/dpm-solver
DOI: 未提供
查核範圍：延伸對讀。比較單步與多步更新的模型呼叫次數。


---

# Autoformer 如何從頻域找出值得重用的時間延遲？

Autoformer: Decomposition Transformers with Auto-Correlation for Long-Term Series Forecasting

學門：X02, X01, M06
機構：北京清華大學軟體學院
關係：Wu、Xu、Wang、Long 的作者稿列清華軟體學院與 BNRist。
機構 ni2026-008：Wu、Xu、Wang、Long 的作者稿列清華軟體學院與 BNRist。 [2](<https://arxiv.org/pdf/2106.13008v5>) [3](<https://ise.thss.tsinghua.edu.cn/~mlong/>)
狀態：查讀作者稿指定段落，已執行局部數值核對。
查核：2026-12-05

## 研究問題

長序列預測中，為什麼週期訊號可以用少量延遲來聚合？

作者把趨勢分解放進模型。在多變量預測表的 ETT、預測長度 96 一列，Autoformer 與 Informer 的均方誤差為 0.255 和 0.365。 重複波形讓相關函數在週期倍數處產生峰。模型以快速傅立葉變換一次算出所有循環延遲的分數，再選少數峰對整段序列做加權平移。

## 前沿意義

循環平移會把視窗兩端接起來。若資料含突發轉折，延遲峰也可能來自端點或諧波。 用零填充線性相關替代循環相關，靠近端點的預測會改善多少？

## 先備理論

- 離散傅立葉變換
- 循環相關
- 時間序列分解

## 形式系統

```text
R=IFFT(FFT(Q)·FFT(K)*)
```

- L 是視窗長度，τ 是離散延遲
- Q、K、V 是查詢、鍵、值序列，星號代表複共軛

假設：
- 邊界採固定補值規則。
- 採正向不縮放、反向除以 L 的約定。

把延遲和式代入離散變換，移位因子分離後得到逐頻相乘。

## 核心理論推導

### 1. 移除緩變成分

```text
S=X−AvgPool(X)
```

移動平均提供局部趨勢，剩餘波動較容易顯出重複結構。 [1](<https://proceedings.neurips.cc/paper/2021/hash/bcc0d400288793e8bdcd7c19a8ac0c2b-Abstract.html>) [2](<https://arxiv.org/pdf/2106.13008v5>)

成立條件：邊界採固定補值規則。

### 2. 定義延遲分數

```text
R(τ)=Σₜ Qₜ K₍ₜ₋τ₎
```

逐點內積沿時間相加，共同位移可跨整段累積。 [1](<https://proceedings.neurips.cc/paper/2021/hash/bcc0d400288793e8bdcd7c19a8ac0c2b-Abstract.html>) [2](<https://arxiv.org/pdf/2106.13008v5>)

成立條件：以單通道、實數與循環索引說明。

### 3. 利用相關定理

```text
R=IFFT(FFT(Q)·FFT(K)*)
```

把延遲和式代入離散變換，移位因子分離後得到逐頻相乘。 [1](<https://proceedings.neurips.cc/paper/2021/hash/bcc0d400288793e8bdcd7c19a8ac0c2b-Abstract.html>) [2](<https://arxiv.org/pdf/2106.13008v5>)

成立條件：採正向不縮放、反向除以 L 的約定。

### 4. 保留強峰

```text
wⱼ=exp Rⱼ / Σₖ exp Rₖ
```

只在所選延遲集合內正規化，使多種週期可以並存。 [1](<https://proceedings.neurips.cc/paper/2021/hash/bcc0d400288793e8bdcd7c19a8ac0c2b-Abstract.html>) [2](<https://arxiv.org/pdf/2106.13008v5>)

成立條件：固定選峰數與分數尺度。

### 5. 聚合平移

```text
Yₜ=Σⱼ wⱼ V₍ₜ₋τⱼ₎
```

同一延遲的權重沿整個視窗共用。取對數級峰數時，平移成本與 FFT 同階。 [1](<https://proceedings.neurips.cc/paper/2021/hash/bcc0d400288793e8bdcd7c19a8ac0c2b-Abstract.html>) [2](<https://arxiv.org/pdf/2106.13008v5>)

成立條件：延遲正負與前面定義一致。

## 證據與結果

作者把趨勢分解放進模型。在多變量預測表的 ETT、預測長度 96 一列，Autoformer 與 Informer 的均方誤差為 0.255 和 0.365。 [1](<https://proceedings.neurips.cc/paper/2021/hash/bcc0d400288793e8bdcd7c19a8ac0c2b-Abstract.html>) [2](<https://arxiv.org/pdf/2106.13008v5>)

證據閱讀範圍：full-text
限制：循環平移會把視窗兩端接起來。若資料含突發轉折，延遲峰也可能來自端點或諧波。

教學例在延遲 4 得到 4，在延遲 2 得到 −4。原表該列 MSE 相對減少 30.14%。 [2](<https://arxiv.org/pdf/2106.13008v5>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。單列相對改善不同於跨資料集平均。

## 方法

- 定義延遲分數。逐點內積沿時間相加，共同位移可跨整段累積。
- 利用相關定理。把延遲和式代入離散變換，移位因子分離後得到逐頻相乘。
- 保留強峰。只在所選延遲集合內正規化，使多種週期可以並存。

## 未解問題

- 用零填充線性相關替代循環相關，靠近端點的預測會改善多少？（編輯延伸提案）[2](<https://arxiv.org/pdf/2106.13008v5>)
- 固定參數量時，趨勢分解和延遲稀疏化各貢獻多少增益？（編輯延伸提案）[2](<https://arxiv.org/pdf/2106.13008v5>) [4](<https://github.com/thuml/Autoformer>)

## 重現研究設計：局部核算與敏感度檢查

輸入：長度八的週期例與 ETT 表中同一列的兩個 MSE。

1. 對照作者稿。查讀序列分解、自相關機制與多變量預測表 ETT 的 96 步列。
2. 逐點內積沿時間相加，共同位移可跨整段累積。 先核算 R(τ)=Σₜ Qₜ K₍ₜ₋τ₎，檢查條件是否成立。
3. 執行 python3 check.py，記下輸出並與下列預期結果比對。單列相對改善不同於跨資料集平均。
4. 進一步改變假設。加入非週期趨勢後，比較分解前後的峰位置。

基線：逐延遲直接相乘求和，另用 Informer 作誤差分母。

診斷：
- 單列相對改善不同於跨資料集平均。
- 加入非週期趨勢後，比較分解前後的峰位置。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：教學例在延遲 4 得到 4，在延遲 2 得到 −4。原表該列 MSE 相對減少 30.14%。

## 已執行的數值核對

教學例在延遲 4 得到 4，在延遲 2 得到 −4。原表該列 MSE 相對減少 30.14%。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-042/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-042/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://arxiv.org/pdf/2106.13008v5>) 查讀序列分解、自相關機制與多變量預測表 ETT 的 96 步列。
- [4](<https://github.com/thuml/Autoformer>) 延伸對讀。檢視移動平均兩端如何補值及延遲方向。
- [1](<https://proceedings.neurips.cc/paper/2021/hash/bcc0d400288793e8bdcd7c19a8ac0c2b-Abstract.html>) 引用時查核正式出版版本。

## 參考文獻

[1] Haixu Wu, Jiehui Xu, Jianmin Wang, Mingsheng Long. Autoformer: Decomposition Transformers with Auto-Correlation for Long-Term Series Forecasting. 2021. NeurIPS 2021. https://proceedings.neurips.cc/paper/2021/hash/bcc0d400288793e8bdcd7c19a8ac0c2b-Abstract.html
DOI: 未提供
查核範圍：正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。

[2] Haixu Wu, Jiehui Xu, Jianmin Wang, Mingsheng Long. Autoformer: Decomposition Transformers with Auto-Correlation for Long-Term Series Forecasting（作者稿）. 2021. arXiv 2106.13008v5，年份採首版. https://arxiv.org/pdf/2106.13008v5
DOI: 未提供
查核範圍：查讀序列分解、自相關機制與多變量預測表 ETT 的 96 步列。

[3] 清華大學軟體學院. Mingsheng Long 研究與著作. 頁面未標年份. 研究機構或團隊資料. https://ise.thss.tsinghua.edu.cn/~mlong/
DOI: 未提供
查核範圍：Wu、Xu、Wang、Long 的作者稿列清華軟體學院與 BNRist。 作者單位以論文署名為準。

[4] thuml. thuml/Autoformer 作者程式. 頁面未標年份. 作者專案入口. https://github.com/thuml/Autoformer
DOI: 未提供
查核範圍：延伸對讀。檢視移動平均兩端如何補值及延遲方向。


---

# TimesNet 把時間折成平面後，卷積看見了什麼？

TimesNet: Temporal 2D-Variation Modeling for General Time Series Analysis

學門：X02, X01, M01
機構：北京清華大學軟體學院
關係：Wu、Hu、Liu 等作者列清華軟體學院與 BNRist。
機構 ni2026-008：Wu、Hu、Liu 等作者列清華軟體學院與 BNRist。 [2](<https://arxiv.org/pdf/2210.02186v3>) [3](<https://ise.thss.tsinghua.edu.cn/~mlong/>)
狀態：查讀作者稿指定段落，已執行局部數值核對。
查核：2026-12-05

## 研究問題

單一時間軸上的相鄰採樣，如何同時呈現同一天內與相鄰兩天同一時刻的變化？

作者把二維表徵用於預測、插補、異常偵測、分類等任務。在長期預測彙總表 Traffic 列，TimesNet 的 MSE 為 0.620、MAE 為 0.336。 先用頻譜峰估計週期，再按週期折疊序列。沿一個軸移動一步對應相鄰時刻，沿另一軸移動一步對應下一週期的相同相位。多個峰產生多種折法。

## 前沿意義

若週期隨時間漂移，固定折疊會使相位逐列錯開。補零還可能影響邊界卷積。 若同一頻段含兩個相近峰，週期取整造成的相位偏差如何隨列數累積？

## 先備理論

- 傅立葉幅度
- 離散取整
- 卷積感受野

## 形式系統

```text
q=ceil(T/p)，補點數=qp−T
```

- T 為時間點數，f 為每個視窗內的週期數
- p 是折疊寬度，q 為所需列數，X 是原序列

假設：
- 忽略直流項。
- 此處採每列一個週期的等價軸序。

最後一列不足時補零，讓所有列長相同。

## 核心理論推導

### 1. 抽出顯著頻率

```text
A(f)=mean通道 abs(FFT(X)ᶠ)
```

各通道先取幅度再平均，避免相位相反直接抵消。 [1](<https://openreview.net/forum?id=ju_Uqw384Oq>) [2](<https://arxiv.org/pdf/2210.02186v3>)

成立條件：忽略直流項。

### 2. 換成整數週期

```text
p=ceil(T/f)
```

頻率索引表示整段走了幾圈，每圈約含 T/f 個樣本。 [1](<https://openreview.net/forum?id=ju_Uqw384Oq>) [2](<https://arxiv.org/pdf/2210.02186v3>)

成立條件：採樣均勻，取正頻索引。

### 3. 鋪成矩形

```text
q=ceil(T/p)，補點數=qp−T
```

最後一列不足時補零，讓所有列長相同。 [1](<https://openreview.net/forum?id=ju_Uqw384Oq>) [2](<https://arxiv.org/pdf/2210.02186v3>)

成立條件：依週期長度補到最小整倍數，以每列一個週期作圖。

### 4. 讀取鄰域

```text
Y[a,b]=X[ap+b]
```

同欄相鄰兩格的時間差為 p，同列相鄰兩格相差一個樣本。 [1](<https://openreview.net/forum?id=ju_Uqw384Oq>) [2](<https://arxiv.org/pdf/2210.02186v3>)

成立條件：零起始，避開補值區。

### 5. 合併多個尺度

```text
Z=Σⱼ softmax(A)ⱼ Zⱼ
```

卷積結果攤回時間軸並裁去補值，再以頻譜強度整合。 [1](<https://openreview.net/forum?id=ju_Uqw384Oq>) [2](<https://arxiv.org/pdf/2210.02186v3>)

成立條件：各分支輸出長度相同，此式省略殘差。

## 證據與結果

作者把二維表徵用於預測、插補、異常偵測、分類等任務。在長期預測彙總表 Traffic 列，TimesNet 的 MSE 為 0.620、MAE 為 0.336。 [1](<https://openreview.net/forum?id=ju_Uqw384Oq>) [2](<https://arxiv.org/pdf/2210.02186v3>)

證據閱讀範圍：full-text
限制：若週期隨時間漂移，固定折疊會使相位逐列錯開。補零還可能影響邊界卷積。

教學例補三點。Traffic 上 TimesNet 的 MSE 比 FEDformer 高 0.010，MAE 低 0.040，兩個指標的排序相反。 [2](<https://arxiv.org/pdf/2210.02186v3>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。取整示例是理想等間隔訊號。

## 方法

- 換成整數週期。頻率索引表示整段走了幾圈，每圈約含 T/f 個樣本。
- 鋪成矩形。最後一列不足時補零，讓所有列長相同。
- 讀取鄰域。同欄相鄰兩格的時間差為 p，同列相鄰兩格相差一個樣本。

## 未解問題

- 若同一頻段含兩個相近峰，週期取整造成的相位偏差如何隨列數累積？（編輯延伸提案）[2](<https://arxiv.org/pdf/2210.02186v3>)
- 以遮罩卷積處理補零區，是否能改善短視窗下的異常定位？（編輯延伸提案）[2](<https://arxiv.org/pdf/2210.02186v3>) [4](<https://github.com/thuml/TimesNet>)

## 重現研究設計：局部核算與敏感度檢查

輸入：用 97 個樣本與第 4 頻格示範，另取 Traffic 的 TimesNet 與 FEDformer 兩組誤差。

1. 對照作者稿。讀週期擷取、二維重排、振幅加權公式及長期預測彙總表。
2. 頻率索引表示整段走了幾圈，每圈約含 T/f 個樣本。 先核算 p=ceil(T/f)，檢查條件是否成立。
3. 執行 python3 check.py，記下輸出並與下列預期結果比對。取整示例是理想等間隔訊號。
4. 進一步改變假設。把 T 改為 96，檢查相位偏差消失的條件。

基線：比較同一表內 MSE 與 MAE 排序。

診斷：
- 取整示例是理想等間隔訊號。
- 把 T 改為 96，檢查相位偏差消失的條件。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：教學例補三點。Traffic 上 TimesNet 的 MSE 比 FEDformer 高 0.010，MAE 低 0.040，兩個指標的排序相反。

## 已執行的數值核對

教學例補三點。Traffic 上 TimesNet 的 MSE 比 FEDformer 高 0.010，MAE 低 0.040，兩個指標的排序相反。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-043/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-043/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://arxiv.org/pdf/2210.02186v3>) 讀週期擷取、二維重排、振幅加權公式及長期預測彙總表。
- [4](<https://github.com/thuml/TimesNet>) 延伸對讀。檢視週期選擇與二維卷積的實作入口。
- [1](<https://openreview.net/forum?id=ju_Uqw384Oq>) 引用時查核正式出版版本。

## 參考文獻

[1] Haixu Wu, Tengge Hu, Yong Liu 等. TimesNet: Temporal 2D-Variation Modeling for General Time Series Analysis. 2023. ICLR 2023. https://openreview.net/forum?id=ju_Uqw384Oq
DOI: 未提供
查核範圍：正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。

[2] Haixu Wu, Tengge Hu, Yong Liu 等. TimesNet: Temporal 2D-Variation Modeling for General Time Series Analysis（作者稿）. 2022. arXiv 2210.02186v3，年份採首版. https://arxiv.org/pdf/2210.02186v3
DOI: 未提供
查核範圍：讀週期擷取、二維重排、振幅加權公式及長期預測彙總表。

[3] 清華大學軟體學院. Mingsheng Long 研究與著作. 頁面未標年份. 研究機構或團隊資料. https://ise.thss.tsinghua.edu.cn/~mlong/
DOI: 未提供
查核範圍：Wu、Hu、Liu 等作者列清華軟體學院與 BNRist。 作者單位以論文署名為準。

[4] thuml. thuml/TimesNet 作者程式. 頁面未標年份. 作者專案入口. https://github.com/thuml/TimesNet
DOI: 未提供
查核範圍：延伸對讀。檢視週期選擇與二維卷積的實作入口。


---

# iTransformer 將注意力轉向變量，計算成本何時下降？

iTransformer: Inverted Transformers Are Effective for Time Series Forecasting

學門：X02, M02, X01
機構：北京清華大學軟體學院與螞蟻集團
關係：Liu、Hu、Zhang 等列清華軟體學院，論文另列螞蟻集團合作者。
機構 ni2026-008：Liu、Hu、Zhang 等列清華軟體學院，論文另列螞蟻集團合作者。 [2](<https://arxiv.org/pdf/2310.06625v4>) [3](<https://ise.thss.tsinghua.edu.cn/~mlong/>)
狀態：查讀作者稿指定段落，已執行局部數值核對。
查核：2026-12-05

## 研究問題

把每個變量的一整段歷史當成一個 token，會怎樣改變注意力的意義與成本？

作者的長期預測表在 ECL 上列出 iTransformer 的平均 MSE 0.178、TimesNet 0.192。兩者在該表使用相同的評估任務。 注意力矩陣改為比較變量的歷史表徵。變量數比時間長度少時，分數矩陣縮小。若有大量感測器且只看短視窗，成本關係會倒轉。

## 前沿意義

注意力權重隨輸入改變，還受正規化與其他變量影響。僅憑高權重無法識別因果方向。 在觀測缺失率差異很大的變量之間，注意力是否偏好缺失模式相近者？

## 先備理論

- 張量形狀
- 矩陣乘法
- 條件預測

## 形式系統

```text
A=softmax列(QKᵀ/√dₖ)∈ℝ^(N×N)
```

- T、N、d 分別為視窗長度、變量數和隱層寬度
- H 是預測長度，dₖ 是每頭鍵維度

假設：
- 各通道有一致的觀測格點。
- 此處列指橫列，單頭且無遮罩。

兩個變量的歷史先各自投影，再做內積，每一列在所有鍵上正規化。

## 核心理論推導

### 1. 沿變量切片

```text
X∈ℝ^(T×N)，xᵢ=X[:,i]
```

每個變量保留完整時間順序。 [1](<https://proceedings.iclr.cc/paper_files/paper/2024/hash/2ea18fdc667e0ef2ad82b2b4d65147ad-Abstract-Conference.html>) [2](<https://arxiv.org/pdf/2310.06625v4>)

成立條件：各通道有一致的觀測格點。

### 2. 共用嵌入

```text
hᵢ=φ(xᵢ)∈ℝᵈ
```

時間方向的線性映射可為每個滯後位置分配不同係數。 [1](<https://proceedings.iclr.cc/paper_files/paper/2024/hash/2ea18fdc667e0ef2ad82b2b4d65147ad-Abstract-Conference.html>) [2](<https://arxiv.org/pdf/2310.06625v4>)

成立條件：同一次前向傳播採固定 T。

### 3. 建立變量間權重

```text
A=softmax列(QKᵀ/√dₖ)∈ℝ^(N×N)
```

兩個變量的歷史先各自投影，再做內積，每一列在所有鍵上正規化。 [1](<https://proceedings.iclr.cc/paper_files/paper/2024/hash/2ea18fdc667e0ef2ad82b2b4d65147ad-Abstract-Conference.html>) [2](<https://arxiv.org/pdf/2310.06625v4>)

成立條件：此處列指橫列，單頭且無遮罩。

### 4. 還原預測形狀

```text
ŷᵢ=ψ(h′ᵢ)∈ℝᴴ
```

注意力混合資訊後，前饋層與輸出投影按變量共用。 [1](<https://proceedings.iclr.cc/paper_files/paper/2024/hash/2ea18fdc667e0ef2ad82b2b4d65147ad-Abstract-Conference.html>) [2](<https://arxiv.org/pdf/2310.06625v4>)

成立條件：略去正規化和殘差的書寫。

### 5. 比較分數矩陣

```text
元素數比=N²/T²
```

把時間 token 換成變量 token，兩個索引同時改變長度。 [1](<https://proceedings.iclr.cc/paper_files/paper/2024/hash/2ea18fdc667e0ef2ad82b2b4d65147ad-Abstract-Conference.html>) [2](<https://arxiv.org/pdf/2310.06625v4>)

成立條件：同頭數、同批次，僅計密集分數元素。

## 證據與結果

作者的長期預測表在 ECL 上列出 iTransformer 的平均 MSE 0.178、TimesNet 0.192。兩者在該表使用相同的評估任務。 [1](<https://proceedings.iclr.cc/paper_files/paper/2024/hash/2ea18fdc667e0ef2ad82b2b4d65147ad-Abstract-Conference.html>) [2](<https://arxiv.org/pdf/2310.06625v4>)

證據閱讀範圍：full-text
限制：注意力權重隨輸入改變，還受正規化與其他變量影響。僅憑高權重無法識別因果方向。

N=24、T=96 時元素比為 1/16，N=192 時為 4。ECL 表列 MSE 相對下降 7.29%。 [2](<https://arxiv.org/pdf/2310.06625v4>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。矩陣元素比只描述注意力的其中一項成本。

## 方法

- 共用嵌入。時間方向的線性映射可為每個滯後位置分配不同係數。
- 建立變量間權重。兩個變量的歷史先各自投影，再做內積，每一列在所有鍵上正規化。
- 還原預測形狀。注意力混合資訊後，前饋層與輸出投影按變量共用。

## 未解問題

- 在觀測缺失率差異很大的變量之間，注意力是否偏好缺失模式相近者？（編輯延伸提案）[2](<https://arxiv.org/pdf/2310.06625v4>)
- 若新測站具有不同的尺度與延遲，共用投影能否在留站驗證中維持準確度？（編輯延伸提案）[2](<https://arxiv.org/pdf/2310.06625v4>) [4](<https://github.com/thuml/iTransformer>)

## 重現研究設計：局部核算與敏感度檢查

輸入：比較兩組教學形狀，再取 ECL 平均 MSE 0.178 與 0.192。

1. 對照作者稿。讀倒置嵌入與注意力模組、ECL 長期預測表及多變量實驗討論。
2. 時間方向的線性映射可為每個滯後位置分配不同係數。 先核算 hᵢ=φ(xᵢ)∈ℝᵈ，檢查條件是否成立。
3. 執行 python3 check.py，記下輸出並與下列預期結果比對。矩陣元素比只描述注意力的其中一項成本。
4. 進一步改變假設。固定 N、逐步拉長 T，實測記憶體並另記投影耗時。

基線：時間 token 的密集矩陣及 TimesNet 誤差。

診斷：
- 矩陣元素比只描述注意力的其中一項成本。
- 固定 N、逐步拉長 T，實測記憶體並另記投影耗時。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：N=24、T=96 時元素比為 1/16，N=192 時為 4。ECL 表列 MSE 相對下降 7.29%。

## 已執行的數值核對

N=24、T=96 時元素比為 1/16，N=192 時為 4。ECL 表列 MSE 相對下降 7.29%。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-044/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-044/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://arxiv.org/pdf/2310.06625v4>) 讀倒置嵌入與注意力模組、ECL 長期預測表及多變量實驗討論。
- [4](<https://github.com/thuml/iTransformer>) 延伸對讀。檢視變量嵌入與跨變量注意力的程式入口。
- [1](<https://proceedings.iclr.cc/paper_files/paper/2024/hash/2ea18fdc667e0ef2ad82b2b4d65147ad-Abstract-Conference.html>) 引用時查核正式出版版本。

## 參考文獻

[1] Yong Liu, Tengge Hu, Haoran Zhang 等. iTransformer: Inverted Transformers Are Effective for Time Series Forecasting. 2024. ICLR 2024. https://proceedings.iclr.cc/paper_files/paper/2024/hash/2ea18fdc667e0ef2ad82b2b4d65147ad-Abstract-Conference.html
DOI: 未提供
查核範圍：正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。

[2] Yong Liu, Tengge Hu, Haoran Zhang 等. iTransformer: Inverted Transformers Are Effective for Time Series Forecasting（作者稿）. 2023. arXiv 2310.06625v4，年份採首版. https://arxiv.org/pdf/2310.06625v4
DOI: 未提供
查核範圍：讀倒置嵌入與注意力模組、ECL 長期預測表及多變量實驗討論。

[3] 清華大學軟體學院. Mingsheng Long 研究與著作. 頁面未標年份. 研究機構或團隊資料. https://ise.thss.tsinghua.edu.cn/~mlong/
DOI: 未提供
查核範圍：Liu、Hu、Zhang 等列清華軟體學院，論文另列螞蟻集團合作者。 作者單位以論文署名為準。

[4] thuml. thuml/iTransformer 作者程式. 頁面未標年份. 作者專案入口. https://github.com/thuml/iTransformer
DOI: 未提供
查核範圍：延伸對讀。檢視變量嵌入與跨變量注意力的程式入口。


---

# 紅移 6.30 的類星體如何得到百億太陽質量？

An ultraluminous quasar with a twelve-billion-solar-mass black hole at redshift 6.30

學門：E05, P06, M06
機構：北京大學科維理天文與天體物理研究所及合作者
關係：Wu、Wang 等作者列北京大學天文系與科維理研究所。多個觀測團隊共同取得光譜。
機構 ni2026-006：Wu、Wang 等作者列北京大學天文系與科維理研究所。多個觀測團隊共同取得光譜。 [2](<https://arxiv.org/pdf/1502.07418v2>) [3](<https://kiaa.pku.edu.cn/info/1076/5499.htm>)
狀態：查讀作者稿指定段落，已執行局部數值核對。
查核：2026-12-05

## 研究問題

J0100+2802 的黑洞質量估計中，光度與譜線寬度各自提供什麼資訊？

原文從 Mg II 寬線估得約 1.24×10¹⁰ 個太陽質量，線寬為 5,130±150 km/s。假定恰在愛丁頓極限發光也得到相近質量。 紫外連續譜可估總輻射功率，配合電子散射的輻射壓給出愛丁頓尺度。寬線法另用氣體速度與經驗半徑估重力質量。兩條途徑共用光度，因此誤差相關。

## 前沿意義

寬線區幾何、維里係數與輻射各向異性都會影響質量。只傳播光譜測量誤差會低估系統不確定度。 若極亮端的半徑與光度關係變平，估出的愛丁頓比如何移動？

## 先備理論

- 輻射壓
- 維里定理
- 誤差傳播

## 形式系統

```text
LEdd≈1.26×10³⁸(M/M☉) erg/s
```

- L₃₀₀₀ 指靜止系 λLλ，Lbol 是總輻射光度
- σT 是湯姆森截面，mp 為質子質量，v 為線寬速度

假設：
- 固定經驗光度修正。
- 忽略自轉改變的輻射角分布。

將常數合併後，極限光度與質量呈線性。

## 核心理論推導

### 1. 轉換總光度

```text
Lbol=5.15 L₃₀₀₀
```

代入 3.15×10⁴⁷ erg/s，得到約 1.62×10⁴⁸ erg/s。 [1](<https://doi.org/10.1038/nature14241>) [2](<https://arxiv.org/pdf/1502.07418v2>)

成立條件：固定經驗光度修正。

### 2. 平衡每對質子與電子所受的力

```text
GMmp/r²=σT L/(4πr²c)
```

電子承受輻射推力，質子主導重力。兩項皆隨距離平方反比衰減。 [1](<https://doi.org/10.1038/nature14241>) [2](<https://arxiv.org/pdf/1502.07418v2>)

成立條件：完全電離氫，球對稱且散射主導。

### 3. 消去半徑

```text
LEdd≈1.26×10³⁸(M/M☉) erg/s
```

將常數合併後，極限光度與質量呈線性。 [1](<https://doi.org/10.1038/nature14241>) [2](<https://arxiv.org/pdf/1502.07418v2>)

成立條件：忽略自轉改變的輻射角分布。

### 4. 加入線寬

```text
Mvir=f R v²/G，R∝L₃₀₀₀^β
```

寬線區用經驗半徑與速度平方估重，傾角與結構藏在係數 f。 例如固定光度與幾何時，線寬增大 10% 會使維里質量增大 21%。 [1](<https://doi.org/10.1038/nature14241>) [2](<https://arxiv.org/pdf/1502.07418v2>)

成立條件：速度主要由中心引力決定。

### 5. 比較兩種質量尺度

```text
λEdd=Lbol/LEdd(Mvir)≈1.04
```

用寬線質量求極限光度，再與實測總光度相除，得到接近一的比值。 [1](<https://doi.org/10.1038/nature14241>) [2](<https://arxiv.org/pdf/1502.07418v2>)

成立條件：使用原文中心值，忽略校準散布。

## 證據與結果

原文從 Mg II 寬線估得約 1.24×10¹⁰ 個太陽質量，線寬為 5,130±150 km/s。假定恰在愛丁頓極限發光也得到相近質量。 [1](<https://doi.org/10.1038/nature14241>) [2](<https://arxiv.org/pdf/1502.07418v2>)

證據閱讀範圍：full-text
限制：寬線區幾何、維里係數與輻射各向異性都會影響質量。只傳播光譜測量誤差會低估系統不確定度。

由光度重算極限質量 1.2875×10¹⁰ 個太陽質量，按寬線質量算得愛丁頓比約 1.038。 [2](<https://arxiv.org/pdf/1502.07418v2>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。檢查光度單位為 erg/s。

## 方法

- 平衡每對質子與電子所受的力。電子承受輻射推力，質子主導重力。兩項皆隨距離平方反比衰減。
- 消去半徑。將常數合併後，極限光度與質量呈線性。
- 加入線寬。寬線區用經驗半徑與速度平方估重，傾角與結構藏在係數 f。 例如固定光度與幾何時，線寬增大 10% 會使維里質量增大 21%。

## 未解問題

- 若極亮端的半徑與光度關係變平，估出的愛丁頓比如何移動？（編輯延伸提案）[2](<https://arxiv.org/pdf/1502.07418v2>)
- EIGER 的 Hβ 與 Mg II 若給出不同質量，能否由同一幾何模型解釋？（編輯延伸提案）[2](<https://arxiv.org/pdf/1502.07418v2>) [4](<https://arxiv.org/abs/2211.16261>)

## 重現研究設計：局部核算與敏感度檢查

輸入：原文連續譜光度 3.15×10⁴⁷、修正 5.15、寬線質量 1.24×10¹⁰。

1. 對照作者稿。查讀 Mg II 擬合、3000 Å 連續譜、總光度修正及文中質量誤差說明。
2. 電子承受輻射推力，質子主導重力。兩項皆隨距離平方反比衰減。 先核算 GMmp/r²=σT L/(4πr²c)，檢查條件是否成立。
3. 執行 python3 check.py，記下輸出並與下列預期結果比對。檢查光度單位為 erg/s。
4. 進一步改變假設。讓光度修正與維里係數同時改變，畫出比值等高線。

基線：原文按極限光度取整的 1.3×10¹⁰ 個太陽質量。

診斷：
- 檢查光度單位為 erg/s。
- 讓光度修正與維里係數同時改變，畫出比值等高線。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：由光度重算極限質量 1.2875×10¹⁰ 個太陽質量，按寬線質量算得愛丁頓比約 1.038。

## 已執行的數值核對

由光度重算極限質量 1.2875×10¹⁰ 個太陽質量，按寬線質量算得愛丁頓比約 1.038。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-045/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-045/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://arxiv.org/pdf/1502.07418v2>) 查讀 Mg II 擬合、3000 Å 連續譜、總光度修正及文中質量誤差說明。
- [4](<https://arxiv.org/abs/2211.16261>) 延伸對讀。摘要以靜止系光學 Hβ 提供另一種估質量途徑。
- [1](<https://doi.org/10.1038/nature14241>) 引用時查核正式出版版本。

## 參考文獻

[1] Xue-Bing Wu, Feige Wang, Xiaohui Fan 等. An ultraluminous quasar with a twelve-billion-solar-mass black hole at redshift 6.30. 2015. Nature. https://doi.org/10.1038/nature14241
DOI: 10.1038/nature14241
查核範圍：正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。

[2] Xue-Bing Wu, Feige Wang, Xiaohui Fan 等. An ultraluminous quasar with a twelve-billion-solar-mass black hole at redshift 6.30（作者稿）. 2015. arXiv 1502.07418v2，年份採首版. https://arxiv.org/pdf/1502.07418v2
DOI: 未提供
查核範圍：查讀 Mg II 擬合、3000 Å 連續譜、總光度修正及文中質量誤差說明。

[3] 北京大學科維理天文與天體物理研究所. J0100+2802 論文典藏. 頁面未標年份. 研究機構或團隊資料. https://kiaa.pku.edu.cn/info/1076/5499.htm
DOI: 未提供
查核範圍：Wu、Wang 等作者列北京大學天文系與科維理研究所。多個觀測團隊共同取得光譜。 作者單位以論文署名為準。

[4] Anna-Christina Eilers 等. EIGER III. JWST/NIRCam observations of the ultra-luminous high-redshift quasar J0100+2802. 2022. arXiv 首版. https://arxiv.org/abs/2211.16261
DOI: 未提供
查核範圍：延伸對讀。摘要以靜止系光學 Hβ 提供另一種估質量途徑。


---

# GN-z11 的早期紅移為何被修訂？重查三條候選譜線

Evidence for GN-z11 as a luminous galaxy at redshift 10.957

學門：E05, P03, M06
機構：北京大學、日本與美國合作團隊
關係：Jiang 等作者列北京大學科維理研究所與天文系。研究使用 Keck 的 MOSFIRE 光譜。
機構 ni2026-006：Jiang 等作者列北京大學科維理研究所與天文系。研究使用 Keck 的 MOSFIRE 光譜。 [2](<https://arxiv.org/pdf/2012.06936>) [3](<https://english.phy.pku.edu.cn/info/1031/4665.htm>)
狀態：查讀作者稿指定段落，已執行局部數值核對。
查核：2026-12-05

## 研究問題

早期的三條候選線可以給出很小的紅移誤差，為何後續 JADES 仍把 GN-z11 的紅移改為 10.603？

Jiang 等以 19,922、22,797、22,823 Å 三個峰提出 z=10.957±0.001，個別顯著度為 3.3、2.6、5.3σ。後續 Bunker 等用 JADES 得到 10.603，閱讀時採此更新的系統紅移。 峰中心的誤差是在指定線種後估算的。若峰來自噪音或線種配錯，條件誤差便無法代表全部可能性。韋伯更寬波段的多線結果可直接檢查早期指認。

## 前沿意義

早期峰值可用來重建當時推論。判斷每個峰的成因還需要二維光譜、天空背景與獨立曝光。 若在相同波段抽取空白狹縫，出現同等峰組合的頻率有多高？

## 先備理論

- 光譜紅移
- 加權最小平方法
- 條件推論

## 形式系統

```text
1+ẑ=Σ(wᵢλ₀ᵢλobs,ᵢ)/Σ(wᵢλ₀ᵢ²)
```

- λ₀ 為靜止真空波長，λobs 為觀測值
- z 表示紅移，σᵢ 是第 i 個峰心的波長誤差

假設：
- 忽略線種間的本地速度差。
- wᵢ=1/σᵢ²，峰心獨立且線種已定。

將加權殘差平方和對伸長因子微分並設為零。

## 核心理論推導

### 1. 建立波長映射

```text
λobs=(1+z)λ₀
```

所有靜止系譜線共享同一伸長因子。 [1](<https://doi.org/10.1038/s41550-020-01275-y>) [2](<https://arxiv.org/pdf/2012.06936>)

成立條件：忽略線種間的本地速度差。

### 2. 反推候選線

```text
λ₀=λobs/11.957
```

三峰回推出約 1666.1、1906.6、1908.9 Å，說明早期配線的依據。 [1](<https://doi.org/10.1038/s41550-020-01275-y>) [2](<https://arxiv.org/pdf/2012.06936>)

成立條件：暫採當年提出的紅移。

### 3. 對固定配線估計尺度

```text
1+ẑ=Σ(wᵢλ₀ᵢλobs,ᵢ)/Σ(wᵢλ₀ᵢ²)
```

將加權殘差平方和對伸長因子微分並設為零。 [1](<https://doi.org/10.1038/s41550-020-01275-y>) [2](<https://arxiv.org/pdf/2012.06936>)

成立條件：wᵢ=1/σᵢ²，峰心獨立且線種已定。

### 4. 用新紅移作外部預測

```text
λ′=1908.73×11.603 Å
```

同一碳線應出現在約 22147 Å，距 22823 Å 約 676 Å。 [1](<https://doi.org/10.1038/s41550-020-01275-y>) [2](<https://arxiv.org/pdf/2012.06936>) [4](<https://doi.org/10.1051/0004-6361/202346159>)

成立條件：指定靜止線 1908.73 Å。

### 5. 回到配線的不確定性

```text
p(z∣D)=Σₘ p(z∣D,m)p(m∣D)
```

把各種配線及假峰模型的後驗混合，可容納相隔很遠的紅移解。 [1](<https://doi.org/10.1038/s41550-020-01275-y>) [2](<https://arxiv.org/pdf/2012.06936>)

成立條件：模型清單須含噪音與非偵測情況。

## 證據與結果

Jiang 等以 19,922、22,797、22,823 Å 三個峰提出 z=10.957±0.001，個別顯著度為 3.3、2.6、5.3σ。後續 Bunker 等用 JADES 得到 10.603，閱讀時採此更新的系統紅移。 [1](<https://doi.org/10.1038/s41550-020-01275-y>) [2](<https://arxiv.org/pdf/2012.06936>) [4](<https://doi.org/10.1051/0004-6361/202346159>)

證據閱讀範圍：full-text
限制：早期峰值可用來重建當時推論。判斷每個峰的成因還需要二維光譜、天空背景與獨立曝光。

按早期紅移換回三個靜止波長，再按 JADES 紅移預測 1908.73 Å 線的位置約 22147 Å。 [2](<https://arxiv.org/pdf/2012.06936>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。候選峰的顯著度不能直接當峰心權重。

## 方法

- 反推候選線。三峰回推出約 1666.1、1906.6、1908.9 Å，說明早期配線的依據。
- 對固定配線估計尺度。將加權殘差平方和對伸長因子微分並設為零。
- 用新紅移作外部預測。同一碳線應出現在約 22147 Å，距 22823 Å 約 676 Å。

## 未解問題

- 若在相同波段抽取空白狹縫，出現同等峰組合的頻率有多高？（編輯延伸提案）[2](<https://arxiv.org/pdf/2012.06936>)
- 加入 JADES 所見其他譜線的非偵測上限，早期各配線模型的後驗會改變多少？（編輯延伸提案）[2](<https://arxiv.org/pdf/2012.06936>) [4](<https://doi.org/10.1051/0004-6361/202346159>)

## 重現研究設計：局部核算與敏感度檢查

輸入：三條候選線、兩次紅移與 C III] 1908.73 Å。

1. 對照作者稿。讀早期文獻圖 1、候選線波長與辨識，並對讀 Bunker 等摘要和多線結果（本輯 G09-050）。
2. 三峰回推出約 1666.1、1906.6、1908.9 Å，說明早期配線的依據。 先核算 λ₀=λobs/11.957，檢查條件是否成立。
3. 執行 python3 check.py，記下輸出並與下列預期結果比對。候選峰的顯著度不能直接當峰心權重。
4. 進一步改變假設。把每一條候選線依次移除，檢查共同紅移的穩定性。

基線：早期與後續研究各自採用的系統紅移。

診斷：
- 候選峰的顯著度不能直接當峰心權重。
- 把每一條候選線依次移除，檢查共同紅移的穩定性。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：按早期紅移換回三個靜止波長，再按 JADES 紅移預測 1908.73 Å 線的位置約 22147 Å。

## 已執行的數值核對

按早期紅移換回三個靜止波長，再按 JADES 紅移預測 1908.73 Å 線的位置約 22147 Å。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-046/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-046/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://arxiv.org/pdf/2012.06936>) 讀早期文獻圖 1、候選線波長與辨識，並對讀 Bunker 等摘要和多線結果（本輯 G09-050）。
- [4](<https://doi.org/10.1051/0004-6361/202346159>) 對讀兩篇 GN-z11 的波長、線種指認與系統紅移。
- [1](<https://doi.org/10.1038/s41550-020-01275-y>) 引用時查核正式出版版本。

## 參考文獻

[1] Linhua Jiang, Nobunari Kashikawa, Shu Wang 等. Evidence for GN-z11 as a luminous galaxy at redshift 10.957. 2020. Nature Astronomy. https://doi.org/10.1038/s41550-020-01275-y
DOI: 10.1038/s41550-020-01275-y
查核範圍：正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。

[2] Linhua Jiang, Nobunari Kashikawa, Shu Wang 等. Evidence for GN-z11 as a luminous galaxy at redshift 10.957（作者稿）. 2020. arXiv 2012.06936，年份採首版. https://arxiv.org/pdf/2012.06936
DOI: 未提供
查核範圍：讀早期文獻圖 1、候選線波長與辨識，並對讀 Bunker 等摘要和多線結果（本輯 G09-050）。

[3] 北京大學物理學院. GN-z11 早期光譜研究. 頁面未標年份. 研究機構或團隊資料. https://english.phy.pku.edu.cn/info/1031/4665.htm
DOI: 未提供
查核範圍：Jiang 等作者列北京大學科維理研究所與天文系。研究使用 Keck 的 MOSFIRE 光譜。 作者單位以論文署名為準。

[4] Andrew J. Bunker, Aayush Saxena, Alex J. Cameron 等. JADES NIRSpec Spectroscopy of GN-z11: Lyman-α emission and possible enhanced nitrogen abundance in a z = 10.60 luminous galaxy. 2023. Astronomy & Astrophysics. https://doi.org/10.1051/0004-6361/202346159
DOI: 10.1051/0004-6361/202346159
查核範圍：對讀兩篇 GN-z11 的波長、線種指認與系統紅移。


---

# FAST 毫秒射電暴能量出恆星黑子上空的磁場梯度嗎？

Starspots as the origin of ultrafast drifting radio bursts from an active M dwarf

學門：E05, P02, P03
機構：北京大學地球與空間科學學院及 FAST 合作團隊
關係：Zhang、Tian 等列北京大學地球與空間科學學院。團隊分析活躍紅矮星 AD Leo 的射電動態譜。
機構 ni2026-006：Zhang、Tian 等列北京大學地球與空間科學學院。團隊分析活躍紅矮星 AD Leo 的射電動態譜。 [2](<https://arxiv.org/pdf/2510.17547v1>) [3](<https://newsen.pku.edu.cn/news_events/news/research/15264.html>)
狀態：查讀作者稿指定段落，已執行局部數值核對。
查核：2026-12-05

## 研究問題

AD Leo 的射電暴每秒漂移約 8 GHz，怎麼把這個速率換成磁場結構的長度尺度？

FAST 在 1.0–1.5 GHz 觀測到毫秒級快速漂移結構。作者在其源運動模型下推得磁場尺度高度小於恆星半徑的 0.15，支持局部強磁結構。 若訊號追蹤局部電子迴旋頻率，頻率的相對漂移就是磁場的相對變化率。除以沿磁場梯度的速度即可估空間梯度。速度與諧波假設都要寫明。

## 前沿意義

不同諧波會改變場強。若傳播延遲改寫時間軸，或同時看到不同發射區，單一移動源的梯度換算會偏移。 若由其他波段限制電子速度，短尺度結論對投影角有多敏感？

## 先備理論

- 洛倫茲力
- 鏈式法則
- 動態頻譜

## 形式系統

```text
d ln ν/dt=v d ln B/ds
```

- s 是沿路徑距離，v 是路徑速度，n 是諧波階數
- B 用高斯表示，H 是沿路徑磁場變化尺度

假設：
- 弱相對論修正，B 在此式用特斯拉。
- 單一發射區沿穩定場移動。

頻率與場強成正比，比例常數在微分後消去。

## 核心理論推導

### 1. 從迴旋運動起算

```text
νB=eB/(2πmₑ)
```

在 SI 制下將角頻率除以 2π 得每秒圈數。 [1](<https://doi.org/10.1126/sciadv.adw6116>) [2](<https://arxiv.org/pdf/2510.17547v1>)

成立條件：弱相對論修正，B 在此式用特斯拉。

### 2. 換算觀測場強

```text
ν/MHz≈2.80 n B/G
```

把 1,000 至 1,500 MHz 除以 2.80n 即得場強範圍。 [1](<https://doi.org/10.1126/sciadv.adw6116>) [2](<https://arxiv.org/pdf/2510.17547v1>)

成立條件：訊號來自固定的第 n 諧波。

### 3. 對時間取對數導數

```text
d ln ν/dt=v d ln B/ds
```

頻率與場強成正比，比例常數在微分後消去。 [1](<https://doi.org/10.1126/sciadv.adw6116>) [2](<https://arxiv.org/pdf/2510.17547v1>)

成立條件：單一發射區沿穩定場移動。

### 4. 反解尺度高度

```text
H=abs(v)ν/abs(dν/dt)
```

1.25 GHz 除以每秒 8 GHz 得 0.15625 秒，乘速度才是長度。 [1](<https://doi.org/10.1126/sciadv.adw6116>) [2](<https://arxiv.org/pdf/2510.17547v1>)

成立條件：局部斜率在短時段近似穩定。

### 5. 與簡單幾何比較

```text
B∝r⁻³ ⇒ Hᵣ=r/3
```

徑向偶極標度給出恆星表面約三分之一個星半徑的尺度，較作者估計大。 [1](<https://doi.org/10.1126/sciadv.adw6116>) [2](<https://arxiv.org/pdf/2510.17547v1>)

成立條件：只比較固定磁緯的徑向變化。

## 證據與結果

FAST 在 1.0–1.5 GHz 觀測到毫秒級快速漂移結構。作者在其源運動模型下推得磁場尺度高度小於恆星半徑的 0.15，支持局部強磁結構。 [1](<https://doi.org/10.1126/sciadv.adw6116>) [2](<https://arxiv.org/pdf/2510.17547v1>)

證據閱讀範圍：full-text
限制：不同諧波會改變場強。若傳播延遲改寫時間軸，或同時看到不同發射區，單一移動源的梯度換算會偏移。

基頻場強約 357–536 G。取 1.25 GHz 和示例速度，得到沿路徑尺度約 4688 km。 [2](<https://arxiv.org/pdf/2510.17547v1>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。示例速度是教學假設。

## 方法

- 換算觀測場強。把 1,000 至 1,500 MHz 除以 2.80n 即得場強範圍。
- 對時間取對數導數。頻率與場強成正比，比例常數在微分後消去。
- 反解尺度高度。1.25 GHz 除以每秒 8 GHz 得 0.15625 秒，乘速度才是長度。

## 未解問題

- 若由其他波段限制電子速度，短尺度結論對投影角有多敏感？（編輯延伸提案）[2](<https://arxiv.org/pdf/2510.17547v1>)
- 不同觀測夜的漂移符號與圓偏振，能否由同一共轉磁區解釋？（編輯延伸提案）[2](<https://arxiv.org/pdf/2510.17547v1>) [4](<https://arxiv.org/abs/2306.00895>)

## 重現研究設計：局部核算與敏感度檢查

輸入：1,000–1,500 MHz、漂移絕對值 8 GHz/s 與示例速度 30,000 km/s。

1. 對照作者稿。讀電子迴旋頻率關係、動態譜漂移及尺度高度與偶極場比較。
2. 把 1,000 至 1,500 MHz 除以 2.80n 即得場強範圍。 先核算 ν/MHz≈2.80 n B/G，檢查條件是否成立。
3. 執行 python3 check.py，記下輸出並與下列預期結果比對。示例速度是教學假設。
4. 進一步改變假設。逐步改變速度，將 H 對速度作圖並加入漂移誤差。

基線：基頻與二次諧波，以及純徑向偶極場。

診斷：
- 示例速度是教學假設。
- 逐步改變速度，將 H 對速度作圖並加入漂移誤差。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：基頻場強約 357–536 G。取 1.25 GHz 和示例速度，得到沿路徑尺度約 4688 km。

## 已執行的數值核對

基頻場強約 357–536 G。取 1.25 GHz 和示例速度，得到沿路徑尺度約 4688 km。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-047/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-047/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://arxiv.org/pdf/2510.17547v1>) 讀電子迴旋頻率關係、動態譜漂移及尺度高度與偶極場比較。
- [4](<https://arxiv.org/abs/2306.00895>) 延伸對讀。對照較早的 AD Leo 動態譜研究與時間解析度。
- [1](<https://doi.org/10.1126/sciadv.adw6116>) 引用時查核正式出版版本。

## 參考文獻

[1] Jiale Zhang, Hui Tian, Stefano Bellotti 等. Starspots as the origin of ultrafast drifting radio bursts from an active M dwarf. 2025. Science Advances. https://doi.org/10.1126/sciadv.adw6116
DOI: 10.1126/sciadv.adw6116
查核範圍：正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。

[2] Jiale Zhang, Hui Tian, Stefano Bellotti 等. Starspots as the origin of ultrafast drifting radio bursts from an active M dwarf（作者稿）. 2025. arXiv 2510.17547v1，年份採首版. https://arxiv.org/pdf/2510.17547v1
DOI: 未提供
查核範圍：讀電子迴旋頻率關係、動態譜漂移及尺度高度與偶極場比較。

[3] 北京大學. PKU Researchers Discovered Radio Bursts from Starspots with the FAST Telescope. 頁面未標年份. 研究機構或團隊資料. https://newsen.pku.edu.cn/news_events/news/research/15264.html
DOI: 未提供
查核範圍：Zhang、Tian 等列北京大學地球與空間科學學院。團隊分析活躍紅矮星 AD Leo 的射電動態譜。 作者單位以論文署名為準。

[4] Jiale Zhang 等. Fine structures of radio bursts from flare star AD Leo with FAST observations. 2023. arXiv 首版. https://arxiv.org/abs/2306.00895
DOI: 未提供
查核範圍：延伸對讀。對照較早的 AD Leo 動態譜研究與時間解析度。


---

# 把石墨烯量子點拉成橢圓，為何 s 與 d 軌域開始混合？

Orbital hybridization in graphene-based artificial atoms

學門：P07, P05, M03
機構：北京大學與北京師範大學
關係：Mao 等列北京大學量子材料科學中心，論文另列北京師範大學的共同研究團隊。
機構 ni2026-006：Mao 等列北京大學量子材料科學中心，論文另列北京師範大學的共同研究團隊。 [2](<https://arxiv.org/pdf/2509.04012>) [3](<https://newsen.pku.edu.cn/news_events/news/research/14784.html>)
狀態：查讀作者稿指定段落，已執行局部數值核對。
查核：2026-12-05

## 研究問題

圓形侷限勢變成橢圓後，哪些原本被對稱性排除的軌域耦合會出現？

作者以掃描穿隧量測觀察石墨烯人造原子的準束縛態。隨侷限勢各向異性增加，混成態的能量分裂增大，並伴有可辨識的空間重分布。 橢圓形變的最低角向分量帶有兩倍方位角。它能把相差兩個角動量單位的分量連起來。靠近簡併時，小耦合就能明顯改變空間圖樣。

## 前沿意義

二態模型展示選擇律與避交叉。真實石墨烯還有贗自旋、漏逸線寬及多軌域耦合，單看能量間距無法唯一反推耦合。 能否以空間態密度的節線移動，獨立估出失諧與混成角？

## 先備理論

- 角動量選擇律
- 簡併微擾
- 局域態密度

## 形式系統

```text
⟨m′∣cos(2φ)∣m⟩=(δₘ′,ₘ₊₂+δₘ′,ₘ₋₂)/2
```

- r₁、r₂ 是短與長半徑，φ 是方位角
- V 是有效混成矩陣元，δ 是未耦合能量差

假設：
- 半徑取正且 r₂≥r₁。
- 只展示純角向基底，徑向重疊另計。

把餘弦拆成兩個指數並用角向正交性，s 型分量因此可連到 d 型分量。

## 核心理論推導

### 1. 建立形變量

```text
η=(r₂−r₁)/(r₂+r₁)
```

同時放大兩個半徑不改變 η，可在不同大小的量子點間比較形狀。 [1](<https://doi.org/10.1038/s41586-025-08620-z>) [2](<https://arxiv.org/pdf/2509.04012>)

成立條件：半徑取正且 r₂≥r₁。

### 2. 展開角向勢

```text
δU≈u₂(r)cos(2φ)
```

橢圓旋轉半圈後重合，取最低非平凡角向諧波。 [1](<https://doi.org/10.1038/s41586-025-08620-z>) [2](<https://arxiv.org/pdf/2509.04012>)

成立條件：弱形變，座標軸沿主軸。

### 3. 計算選擇律

```text
⟨m′∣cos(2φ)∣m⟩=(δₘ′,ₘ₊₂+δₘ′,ₘ₋₂)/2
```

把餘弦拆成兩個指數並用角向正交性，s 型分量因此可連到 d 型分量。 [1](<https://doi.org/10.1038/s41586-025-08620-z>) [2](<https://arxiv.org/pdf/2509.04012>)

成立條件：只展示純角向基底，徑向重疊另計。

### 4. 對角化二態矩陣

```text
ΔE=√(δ²+4 abs(V)²)
```

由兩個對角能量與共軛非對角耦合寫出特徵多項式，兩根差即為分裂。 [1](<https://doi.org/10.1038/s41586-025-08620-z>) [2](<https://arxiv.org/pdf/2509.04012>)

成立條件：附近只有兩個主導態。

### 5. 判斷可辨識性

```text
δ=0 ⇒ ΔE=2 abs(V)
```

只有在裸能級對齊時，間距的一半才直接給出耦合大小。 [1](<https://doi.org/10.1038/s41586-025-08620-z>) [2](<https://arxiv.org/pdf/2509.04012>)

成立條件：線寬小於可辨間距。

## 證據與結果

作者以掃描穿隧量測觀察石墨烯人造原子的準束縛態。隨侷限勢各向異性增加，混成態的能量分裂增大，並伴有可辨識的空間重分布。 [1](<https://doi.org/10.1038/s41586-025-08620-z>) [2](<https://arxiv.org/pdf/2509.04012>)

證據閱讀範圍：full-text
限制：二態模型展示選擇律與避交叉。真實石墨烯還有贗自旋、漏逸線寬及多軌域耦合，單看能量間距無法唯一反推耦合。

原圖半徑給 η≈0.158。教學例反推耦合 4 meV，若忽略失諧會估成 5 meV。 [2](<https://arxiv.org/pdf/2509.04012>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。半徑比直接取自圖說近似值，能量例為假設。

## 方法

- 展開角向勢。橢圓旋轉半圈後重合，取最低非平凡角向諧波。
- 計算選擇律。把餘弦拆成兩個指數並用角向正交性，s 型分量因此可連到 d 型分量。
- 對角化二態矩陣。由兩個對角能量與共軛非對角耦合寫出特徵多項式，兩根差即為分裂。

## 未解問題

- 能否以空間態密度的節線移動，獨立估出失諧與混成角？（編輯延伸提案）[2](<https://arxiv.org/pdf/2509.04012>)
- 若穿隧造成兩態線寬不同，複數極點與實測峰值的避交叉如何偏離？（編輯延伸提案）[2](<https://arxiv.org/pdf/2509.04012>) [4](<https://doi.org/10.1038/nphys384>)

## 重現研究設計：局部核算與敏感度檢查

輸入：原圖示例半徑約 8、11 nm。能量另採 6、10 meV 的教學例。

1. 對照作者稿。查讀量子點半徑、歸一化各向異性定義、掃描穿隧圖樣與能級分裂。下列是簡化角向投影。
2. 橢圓旋轉半圈後重合，取最低非平凡角向諧波。 先核算 δU≈u₂(r)cos(2φ)，檢查條件是否成立。
3. 執行 python3 check.py，記下輸出並與下列預期結果比對。半徑比直接取自圖說近似值，能量例為假設。
4. 進一步改變假設。固定耦合掃描失諧，對照最小間距與線寬。

基線：圓形極限與零失諧極限。

診斷：
- 半徑比直接取自圖說近似值，能量例為假設。
- 固定耦合掃描失諧，對照最小間距與線寬。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：原圖半徑給 η≈0.158。教學例反推耦合 4 meV，若忽略失諧會估成 5 meV。

## 已執行的數值核對

原圖半徑給 η≈0.158。教學例反推耦合 4 meV，若忽略失諧會估成 5 meV。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-048/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-048/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://arxiv.org/pdf/2509.04012>) 查讀量子點半徑、歸一化各向異性定義、掃描穿隧圖樣與能級分裂。下列是簡化角向投影。
- [4](<https://doi.org/10.1038/nphys384>) 延伸對讀。閱讀石墨烯穿隧的角度依賴，追問準束縛態為何有有限線寬。
- [1](<https://doi.org/10.1038/s41586-025-08620-z>) 引用時查核正式出版版本。

## 參考文獻

[1] Yue Mao, Hui-Ying Ren, Xiao-Feng Zhou 等. Orbital hybridization in graphene-based artificial atoms. 2025. Nature. https://doi.org/10.1038/s41586-025-08620-z
DOI: 10.1038/s41586-025-08620-z
查核範圍：正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。

[2] Yue Mao, Hui-Ying Ren, Xiao-Feng Zhou 等. Orbital hybridization in graphene-based artificial atoms（作者稿）. 2025. arXiv 2509.04012，年份採首版. https://arxiv.org/pdf/2509.04012
DOI: 未提供
查核範圍：查讀量子點半徑、歸一化各向異性定義、掃描穿隧圖樣與能級分裂。下列是簡化角向投影。

[3] 北京大學. Quantum leap: graphene unlocks orbital hybridization. 頁面未標年份. 研究機構或團隊資料. https://newsen.pku.edu.cn/news_events/news/research/14784.html
DOI: 未提供
查核範圍：Mao 等列北京大學量子材料科學中心，論文另列北京師範大學的共同研究團隊。 作者單位以論文署名為準。

[4] M. I. Katsnelson, K. S. Novoselov, A. K. Geim. Chiral tunnelling and the Klein paradox in graphene. 2006. Nature Physics. https://doi.org/10.1038/nphys384
DOI: 10.1038/nphys384
查核範圍：延伸對讀。閱讀石墨烯穿隧的角度依賴，追問準束縛態為何有有限線寬。


---

# 兩顆小紅點同時發出強 X 光，足以證明它們正在變成類星體嗎？

The discovery of two little red dots in transition into quasars

學門：E05, P02, M06
機構：北京大學科維理研究所與國際合作團隊
關係：Fu、Zhang、Jiang 等列北京大學天文系與科維理研究所。團隊對照 JWST 光譜、影像及其他波段。
機構 ni2026-006：Fu、Zhang、Jiang 等列北京大學天文系與科維理研究所。團隊對照 JWST 光譜、影像及其他波段。 [2](<https://arxiv.org/pdf/2512.02096v1>) [3](<https://kiaa.pku.edu.cn/info/1031/12032.htm>)
狀態：查讀作者稿指定段落，已執行局部數值核對。
查核：2026-12-05

## 研究問題

如何在兩個小紅點中區分宿主星光、被遮蔽的吸積源與可能的演化階段？

Fu 等研究兩個具有小紅點光譜特徵、同時有 X 光、電波及中紅外訊號的天體。作者稿列出兩者的 2–10 keV 觀測光度為 2.6×10⁴⁴ 與 8.9×10⁴⁴ erg/s。 先把空間上延展的光與點源分開，再以寬線及高能輻射檢查中心吸積。多波段觀測支持正在顯露的活動星系核。要驗證演化順序還需要母體樣本與選擇函數。

## 前沿意義

兩個特選天體能支持過渡階段假說。若視線傾角或吸收柱密度不同，同類系統也可能展現不同光譜，樣本本身無法給出演化壽命。 能否用多時段 X 光硬度與寬線變化的時間延遲區分吸收層散去和吸積率上升？

## 先備理論

- 光譜能量分布
- 點擴散函數
- 輻射傳輸

## 形式系統

```text
Fobs(E)=Fint(E) exp[−Nᴴσ(E)]
```

- F 是波段通量，Dᴸ 是光度距離，K 將觀測帶換到指定靜止帶
- Nᴴ 是氫柱密度，σ 是能量相關的有效截面

假設：
- 每個波段獨立校準 Pλ。
- 簡化為前景吸收屏，忽略散射回填。

吸收隨能量改變，光譜曲率因此能限制柱密度。

## 核心理論推導

### 1. 拆開空間分量

```text
Iλ=Pλ∗(aλδ+Gλ)+噪音
```

點源和延展宿主都要先與相同的點擴散函數卷積才能比較。 [1](<https://doi.org/10.1038/s41550-026-02885-8>) [2](<https://arxiv.org/pdf/2512.02096v1>)

成立條件：每個波段獨立校準 Pλ。

### 2. 把通量換成光度

```text
L=4πDᴸ² F K
```

距離平方修正幾何稀釋，帶通修正取決於光譜形狀。 [1](<https://doi.org/10.1038/s41550-026-02885-8>) [2](<https://arxiv.org/pdf/2512.02096v1>)

成立條件：採各向同性等效光度。

### 3. 追蹤吸收

```text
Fobs(E)=Fint(E) exp[−Nᴴσ(E)]
```

吸收隨能量改變，光譜曲率因此能限制柱密度。 [1](<https://doi.org/10.1038/s41550-026-02885-8>) [2](<https://arxiv.org/pdf/2512.02096v1>)

成立條件：簡化為前景吸收屏，忽略散射回填。

### 4. 比較同帶光度

```text
L₂/L₁=8.9/2.6≈3.42
```

相同單位與十的冪次相消，得到觀測亮度經距離校正後的比值。 [1](<https://doi.org/10.1038/s41550-026-02885-8>) [2](<https://arxiv.org/pdf/2512.02096v1>)

成立條件：同用作者稿的觀測光度定義。

### 5. 檢查內禀比值

```text
L₂,int/L₁,int=(L₂/L₁)exp(τ₂−τ₁)
```

若有效光深不同，觀測比值還須乘上差分吸收修正。 [1](<https://doi.org/10.1038/s41550-026-02885-8>) [2](<https://arxiv.org/pdf/2512.02096v1>)

成立條件：用單一有效光深近似整個波段。

## 證據與結果

Fu 等研究兩個具有小紅點光譜特徵、同時有 X 光、電波及中紅外訊號的天體。作者稿列出兩者的 2–10 keV 觀測光度為 2.6×10⁴⁴ 與 8.9×10⁴⁴ erg/s。 [1](<https://doi.org/10.1038/s41550-026-02885-8>) [2](<https://arxiv.org/pdf/2512.02096v1>)

證據閱讀範圍：full-text
限制：兩個特選天體能支持過渡階段假說。若視線傾角或吸收柱密度不同，同類系統也可能展現不同光譜，樣本本身無法給出演化壽命。

依作者稿重算觀測光度比為 3.423。若第二源多承受 ln 2 的光深，模型中的內禀比為 6.846。 [2](<https://arxiv.org/pdf/2512.02096v1>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。光深差是敏感度例，未由光譜擬合。

## 方法

- 把通量換成光度。距離平方修正幾何稀釋，帶通修正取決於光譜形狀。
- 追蹤吸收。吸收隨能量改變，光譜曲率因此能限制柱密度。
- 比較同帶光度。相同單位與十的冪次相消，得到觀測亮度經距離校正後的比值。

## 未解問題

- 能否用多時段 X 光硬度與寬線變化的時間延遲區分吸收層散去和吸積率上升？（編輯延伸提案）[2](<https://arxiv.org/pdf/2512.02096v1>)
- 把典型亮類星體與小紅點放入同一通量限制樣本後，過渡候選體所占比例如何改變？（編輯延伸提案）[2](<https://arxiv.org/pdf/2512.02096v1>) [4](<https://doi.org/10.1038/nature14241>)

## 重現研究設計：局部核算與敏感度檢查

輸入：作者稿兩個觀測光度，另設有效光深差為 ln 2。

1. 對照作者稿。查讀作者稿影像分解、Chandra 光度與吸收柱密度段落，並核對 2026 年正式篇名。算例沿用作者稿第一版的數值。
2. 距離平方修正幾何稀釋，帶通修正取決於光譜形狀。 先核算 L=4πDᴸ² F K，檢查條件是否成立。
3. 執行 python3 check.py，記下輸出並與下列預期結果比對。光深差是敏感度例，未由光譜擬合。
4. 進一步改變假設。把有效光深換成能量相依截面並對能帶積分。

基線：兩源受到同樣衰減時的光度比。

診斷：
- 光深差是敏感度例，未由光譜擬合。
- 把有效光深換成能量相依截面並對能帶積分。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：依作者稿重算觀測光度比為 3.423。若第二源多承受 ln 2 的光深，模型中的內禀比為 6.846。

## 已執行的數值核對

依作者稿重算觀測光度比為 3.423。若第二源多承受 ln 2 的光深，模型中的內禀比為 6.846。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-049/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-049/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://arxiv.org/pdf/2512.02096v1>) 查讀作者稿影像分解、Chandra 光度與吸收柱密度段落，並核對 2026 年正式篇名。算例沿用作者稿第一版的數值。
- [4](<https://doi.org/10.1038/nature14241>) 核對篇名與書目，供比較相關方法及測量背景。
- [1](<https://doi.org/10.1038/s41550-026-02885-8>) 引用時查核正式出版版本。

## 參考文獻

[1] Shuqi Fu, Zijian Zhang, Danyang Jiang 等. The discovery of two little red dots in transition into quasars. 2026. Nature Astronomy. https://doi.org/10.1038/s41550-026-02885-8
DOI: 10.1038/s41550-026-02885-8
查核範圍：正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。

[2] Shuqi Fu, Zijian Zhang, Danyang Jiang 等. Discovery of two little red dots transitioning into quasars（作者稿第一版）. 2025. arXiv 2512.02096v1，年份採首版. https://arxiv.org/pdf/2512.02096v1
DOI: 未提供
查核範圍：查讀作者稿影像分解、Chandra 光度與吸收柱密度段落，並核對 2026 年正式篇名。算例沿用作者稿第一版的數值。

[3] 北京大學科維理天文與天體物理研究所. Observations Reveal Little Red Dots as Growing Supermassive Black Holes. 頁面未標年份. 研究機構或團隊資料. https://kiaa.pku.edu.cn/info/1031/12032.htm
DOI: 未提供
查核範圍：Fu、Zhang、Jiang 等列北京大學天文系與科維理研究所。團隊對照 JWST 光譜、影像及其他波段。 作者單位以論文署名為準。

[4] Xue-Bing Wu, Feige Wang, Xiaohui Fan 等. An ultraluminous quasar with a twelve-billion-solar-mass black hole at redshift 6.30. 2015. Nature. https://doi.org/10.1038/nature14241
DOI: 10.1038/nature14241
查核範圍：核對篇名與書目，供比較相關方法及測量背景。


---

# 韋伯怎樣用多條譜線固定 GN-z11 的紅移，再量出萊曼 α 的速度偏移？

JADES NIRSpec Spectroscopy of GN-z11: Lyman-α emission and possible enhanced nitrogen abundance in a z = 10.60 luminous galaxy

學門：E05, P03, M06
機構：牛津大學與 JADES 團隊
關係：第一作者 Bunker 列牛津大學物理系。JADES 合作團隊使用韋伯 NIRSpec 取得跨波段光譜。
機構 ni2026-029：第一作者 Bunker 列牛津大學物理系。JADES 合作團隊使用韋伯 NIRSpec 取得跨波段光譜。 [2](<https://arxiv.org/pdf/2302.07256v2>) [3](<https://www.physics.ox.ac.uk/our-people/bunker>)
狀態：查讀作者稿指定段落，已執行局部數值核對。
查核：2026-12-05

## 研究問題

為什麼推算 GN-z11 的系統紅移時，要先把萊曼 α 的峰位置留出來？

JADES 從 0.8–5.3 μm 光譜得到系統紅移 10.603，萊曼 α 相對向紅端偏移約 555 km/s。這組多線結果修訂了先前地面觀測的指認。 萊曼 α 會被中性氫反覆共振散射，逃逸時的峰位會隨氣體分布而變。先用多條其他星雲線定出共同紅移，才能量出這條線相對星系的速度差。

## 前沿意義

線峰位移混合源內氣體運動、共振轉移及星系際吸收，無法單憑偏移量解出中性氫比例。 若以空間分辨光譜量出線峰隨位置的變化，能否區分外流與星系際吸收？

## 先備理論

- 宇宙紅移
- 共振散射
- 光譜解析度

## 形式系統

```text
Δλ/λref≈Δv/c
```

- zsys 為星系系統紅移，λα 為萊曼 α 靜止真空波長
- Δv 是扣除宇宙伸長後的局部速度等效量

假設：
- 選取可代表系統速度的線。
- 先除去宇宙伸長，不對整個紅移作低速展開。

局部速度小，可對相對論都卜勒因子保留一階。

## 核心理論推導

### 1. 固定星系基準

```text
λᵢ,obs≈(1+zsys)λᵢ,0
```

不同線種應能由同一個伸長量解釋，離群線要檢查物理位移。 [1](<https://doi.org/10.1051/0004-6361/202346159>) [2](<https://arxiv.org/pdf/2302.07256v2>)

成立條件：選取可代表系統速度的線。

### 2. 預測未偏移位置

```text
λref=1215.67×11.603 Å
```

把實驗室波長搬到觀測框架，得到約 1.4105 μm。 [1](<https://doi.org/10.1051/0004-6361/202346159>) [2](<https://arxiv.org/pdf/2302.07256v2>)

成立條件：採用 zsys=10.603。

### 3. 將紅端偏移換成波長

```text
Δλ/λref≈Δv/c
```

局部速度小，可對相對論都卜勒因子保留一階。 [1](<https://doi.org/10.1051/0004-6361/202346159>) [2](<https://arxiv.org/pdf/2302.07256v2>)

成立條件：先除去宇宙伸長，不對整個紅移作低速展開。

### 4. 估算偏移大小

```text
Δλ≈26.1 Å
```

以每秒 555 公里乘上基準波長再除以光速。 [1](<https://doi.org/10.1051/0004-6361/202346159>) [2](<https://arxiv.org/pdf/2302.07256v2>)

成立條件：將線峰視為可定位的單一特徵。

### 5. 換回紅移差

```text
Δz≈(1+zsys)Δv/c≈0.0215
```

峰位對應的紅移約 10.6245，相對系統紅移只增加約 0.0215，無法解釋兩次系統紅移估計相差的 0.354。 [1](<https://doi.org/10.1051/0004-6361/202346159>) [2](<https://arxiv.org/pdf/2302.07256v2>) [4](<https://doi.org/10.1038/s41550-020-01275-y>)

成立條件：只做尺度比較，兩次分析涉及不同線種。

## 證據與結果

JADES 從 0.8–5.3 μm 光譜得到系統紅移 10.603，萊曼 α 相對向紅端偏移約 555 km/s。這組多線結果修訂了先前地面觀測的指認。 [1](<https://doi.org/10.1051/0004-6361/202346159>) [2](<https://arxiv.org/pdf/2302.07256v2>) [4](<https://doi.org/10.1038/s41550-020-01275-y>)

證據閱讀範圍：full-text
限制：線峰位移混合源內氣體運動、共振轉移及星系際吸收，無法單憑偏移量解出中性氫比例。

由作者的速度偏移換得約 26.11 Å，等效紅移增量約 0.02148。 [2](<https://arxiv.org/pdf/2302.07256v2>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。推算的是給定速度的等效峰位。

## 方法

- 預測未偏移位置。把實驗室波長搬到觀測框架，得到約 1.4105 μm。
- 將紅端偏移換成波長。局部速度小，可對相對論都卜勒因子保留一階。
- 估算偏移大小。以每秒 555 公里乘上基準波長再除以光速。

## 未解問題

- 若以空間分辨光譜量出線峰隨位置的變化，能否區分外流與星系際吸收？（編輯延伸提案）[2](<https://arxiv.org/pdf/2302.07256v2>)
- 將新紅移固定後重新擷取 Keck 光譜，哪些原候選峰能在分時曝光中重現？（編輯延伸提案）[2](<https://arxiv.org/pdf/2302.07256v2>) [4](<https://doi.org/10.1038/s41550-020-01275-y>)

## 重現研究設計：局部核算與敏感度檢查

輸入：1215.67 Å、z=10.603、Δv=555 km/s，光速 299792.458 km/s。

1. 對照作者稿。查讀系統紅移、多線辨識及萊曼 α 速度偏移，與 G09-046 的早期三峰對照。
2. 把實驗室波長搬到觀測框架，得到約 1.4105 μm。 先核算 λref=1215.67×11.603 Å，檢查條件是否成立。
3. 執行 python3 check.py，記下輸出並與下列預期結果比對。推算的是給定速度的等效峰位。
4. 進一步改變假設。把系統紅移與峰位的協方差傳到速度差。

基線：與無局部位移時的觀測波長比較。

診斷：
- 推算的是給定速度的等效峰位。
- 把系統紅移與峰位的協方差傳到速度差。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：由作者的速度偏移換得約 26.11 Å，等效紅移增量約 0.02148。

## 已執行的數值核對

由作者的速度偏移換得約 26.11 Å，等效紅移增量約 0.02148。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-050/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-050/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://arxiv.org/pdf/2302.07256v2>) 查讀系統紅移、多線辨識及萊曼 α 速度偏移，與 G09-046 的早期三峰對照。
- [4](<https://doi.org/10.1038/s41550-020-01275-y>) 對讀兩篇 GN-z11 的波長、線種指認與系統紅移。
- [1](<https://doi.org/10.1051/0004-6361/202346159>) 引用時查核正式出版版本。

## 參考文獻

[1] Andrew J. Bunker, Aayush Saxena, Alex J. Cameron 等. JADES NIRSpec Spectroscopy of GN-z11: Lyman-α emission and possible enhanced nitrogen abundance in a z = 10.60 luminous galaxy. 2023. Astronomy & Astrophysics. https://doi.org/10.1051/0004-6361/202346159
DOI: 10.1051/0004-6361/202346159
查核範圍：正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。

[2] Andrew J. Bunker, Aayush Saxena, Alex J. Cameron 等. JADES NIRSpec Spectroscopy of GN-z11: Lyman-α emission and possible enhanced nitrogen abundance in a z = 10.60 luminous galaxy（作者稿）. 2023. arXiv 2302.07256v2，年份採首版. https://arxiv.org/pdf/2302.07256v2
DOI: 未提供
查核範圍：查讀系統紅移、多線辨識及萊曼 α 速度偏移，與 G09-046 的早期三峰對照。

[3] 牛津大學物理系. Professor Andrew Bunker. 頁面未標年份. 研究機構或團隊資料. https://www.physics.ox.ac.uk/our-people/bunker
DOI: 未提供
查核範圍：第一作者 Bunker 列牛津大學物理系。JADES 合作團隊使用韋伯 NIRSpec 取得跨波段光譜。 作者單位以論文署名為準。

[4] Linhua Jiang, Nobunari Kashikawa, Shu Wang 等. Evidence for GN-z11 as a luminous galaxy at redshift 10.957. 2020. Nature Astronomy. https://doi.org/10.1038/s41550-020-01275-y
DOI: 10.1038/s41550-020-01275-y
查核範圍：對讀兩篇 GN-z11 的波長、線種指認與系統紅移。


---

# Planck 精密量到聲學角尺度後，還需要哪些假設才能推回哈伯常數？

Planck 2018 results. VI. Cosmological parameters

學門：E05, P06, M07
機構：劍橋大學參與的 Planck 國際合作組
關係：劍橋大學典藏收錄本篇，合作組署名包含劍橋大學研究人員。參數來自整個 Planck 合作組。
機構 ni2026-027：劍橋大學典藏收錄本篇，合作組署名包含劍橋大學研究人員。參數來自整個 Planck 合作組。 [2](<https://arxiv.org/pdf/1807.06209v4>) [3](<https://www.repository.cam.ac.uk/items/13afa496-7458-438a-b3a1-1354471b2bff>)
狀態：查讀作者稿指定段落，已執行局部數值核對。
查核：2026-12-05

## 研究問題

聲學角尺度的相對誤差只有約 0.03%，為什麼 H₀ 的相對誤差大得多？

Planck 報告 100θ*=1.0411±0.0003。在基準平坦 ΛCDM 模型下，推得 H₀=67.4±0.5 km/s/Mpc 與 Ωm=0.315±0.007。 天空中的角度固定的是一把標準尺與距離的比值。尺長受早期膨脹和聲速控制，距離又積分了後期膨脹史。不同參數組合可以給出幾乎相同的角度。

## 前沿意義

放寬曲率或改變復合前膨脹史會改變參數退化。聲學尺度本身不能決定所有宇宙學參數。 若增加早期輻射密度並保持 θ*，阻尼尾能在多大程度上打破退化？

## 先備理論

- 弗里德曼方程
- 共動距離
- 參數退化

## 形式系統

```text
θ*=rₛ/Dᴹ
```

- z* 是最後散射附近的紅移，rₛ 和 Dᴹ 均採共動長度
- H 是膨脹率，cₛ 是重子與光子流體聲速

假設：
- 採緊耦合流體描述聲速。
- 使用最後散射時的聲學尺。

兩項長度採同一座標約定，尺度因子相消，得到弧度。

## 核心理論推導

### 1. 算聲波能走多遠

```text
rₛ(z*)=∫[z*,∞] cₛ(z)/H(z) dz
```

用紅移取代時間後，積分給出復合前累積的共動聲程。 [1](<https://doi.org/10.1051/0004-6361/201833910>) [2](<https://arxiv.org/pdf/1807.06209v4>)

成立條件：採緊耦合流體描述聲速。

### 2. 算光走過的共動距離

```text
Dᴹ(z*)=∫[0,z*] c/H(z) dz
```

平坦空間中徑向共動距離就是橫向共動距離。 [1](<https://doi.org/10.1051/0004-6361/201833910>) [2](<https://arxiv.org/pdf/1807.06209v4>)

成立條件：空間曲率為零。

### 3. 取兩個共動量的比

```text
θ*=rₛ/Dᴹ
```

兩項長度採同一座標約定，尺度因子相消，得到弧度。 [1](<https://doi.org/10.1051/0004-6361/201833910>) [2](<https://arxiv.org/pdf/1807.06209v4>)

成立條件：使用最後散射時的聲學尺。

### 4. 寫出退化方向

```text
δ ln θ*=δ ln rₛ−δ ln Dᴹ
```

尺長和距離若等比例改變，觀測角度保持固定。 [1](<https://doi.org/10.1051/0004-6361/201833910>) [2](<https://arxiv.org/pdf/1807.06209v4>)

成立條件：對小變化線性化。

### 5. 換成多極尺度

```text
ℓA=π/θ*≈301.76
```

這是聲學振盪的特徵多極間距。個別峰位還會受相位移影響。 [1](<https://doi.org/10.1051/0004-6361/201833910>) [2](<https://arxiv.org/pdf/1807.06209v4>)

成立條件：先將表中的 100θ* 除以 100。

## 證據與結果

Planck 報告 100θ*=1.0411±0.0003。在基準平坦 ΛCDM 模型下，推得 H₀=67.4±0.5 km/s/Mpc 與 Ωm=0.315±0.007。 [1](<https://doi.org/10.1051/0004-6361/201833910>) [2](<https://arxiv.org/pdf/1807.06209v4>)

證據閱讀範圍：full-text
限制：放寬曲率或改變復合前膨脹史會改變參數退化。聲學尺度本身不能決定所有宇宙學參數。

重算 ℓA 約 301.76。角尺度與 H₀ 的相對誤差分別約 0.0288% 和 0.742%。 [2](<https://arxiv.org/pdf/1807.06209v4>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。ℓA 是特徵間距，直接當成第一峰位置會出錯。

## 方法

- 算光走過的共動距離。平坦空間中徑向共動距離就是橫向共動距離。
- 取兩個共動量的比。兩項長度採同一座標約定，尺度因子相消，得到弧度。
- 寫出退化方向。尺長和距離若等比例改變，觀測角度保持固定。

## 未解問題

- 若增加早期輻射密度並保持 θ*，阻尼尾能在多大程度上打破退化？（編輯延伸提案）[2](<https://arxiv.org/pdf/1807.06209v4>)
- 與本地距離梯隊比較時，哪些校準量真正獨立，哪些需要共同建模？（編輯延伸提案）[2](<https://arxiv.org/pdf/1807.06209v4>) [4](<https://doi.org/10.3847/2041-8213/ac5c5b>)

## 重現研究設計：局部核算與敏感度檢查

輸入：取 100θ* 與 H₀ 的中心值及一倍標準差。

1. 對照作者稿。閱讀摘要、基準 ΛCDM 參數表與聲學尺度討論，核對 θ* 與晚期推論所用假設。
2. 平坦空間中徑向共動距離就是橫向共動距離。 先核算 Dᴹ(z*)=∫[0,z*] c/H(z) dz，檢查條件是否成立。
3. 執行 python3 check.py，記下輸出並與下列預期結果比對。ℓA 是特徵間距，直接當成第一峰位置會出錯。
4. 進一步改變假設。加入曲率時，把徑向距離換成對應的橫向距離。

基線：比較兩個無量綱相對誤差。

診斷：
- ℓA 是特徵間距，直接當成第一峰位置會出錯。
- 加入曲率時，把徑向距離換成對應的橫向距離。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：重算 ℓA 約 301.76。角尺度與 H₀ 的相對誤差分別約 0.0288% 和 0.742%。

## 已執行的數值核對

重算 ℓA 約 301.76。角尺度與 H₀ 的相對誤差分別約 0.0288% 和 0.742%。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-051/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-051/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://arxiv.org/pdf/1807.06209v4>) 閱讀摘要、基準 ΛCDM 參數表與聲學尺度討論，核對 θ* 與晚期推論所用假設。
- [4](<https://doi.org/10.3847/2041-8213/ac5c5b>) 核對篇名與書目，供比較相關方法及測量背景。
- [1](<https://doi.org/10.1051/0004-6361/201833910>) 引用時查核正式出版版本。

## 參考文獻

[1] Planck Collaboration. Planck 2018 results. VI. Cosmological parameters. 2020. Astronomy & Astrophysics. https://doi.org/10.1051/0004-6361/201833910
DOI: 10.1051/0004-6361/201833910
查核範圍：正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。

[2] Planck Collaboration. Planck 2018 results. VI. Cosmological parameters（作者稿）. 2018. arXiv 1807.06209v4，年份採首版. https://arxiv.org/pdf/1807.06209v4
DOI: 未提供
查核範圍：閱讀摘要、基準 ΛCDM 參數表與聲學尺度討論，核對 θ* 與晚期推論所用假設。

[3] 劍橋大學. Planck 2018 results VI 典藏. 頁面未標年份. 研究機構或團隊資料. https://www.repository.cam.ac.uk/items/13afa496-7458-438a-b3a1-1354471b2bff
DOI: 未提供
查核範圍：劍橋大學典藏收錄本篇，合作組署名包含劍橋大學研究人員。參數來自整個 Planck 合作組。 作者單位以論文署名為準。

[4] Adam G. Riess, Wenlong Yuan, Lucas M. Macri 等. A Comprehensive Measurement of the Local Value of the Hubble Constant with 1 km s −1 Mpc −1 Uncertainty from the Hubble Space Telescope and the SH0ES Team. 2022. The Astrophysical Journal Letters. https://doi.org/10.3847/2041-8213/ac5c5b
DOI: 10.3847/2041-8213/ac5c5b
查核範圍：核對篇名與書目，供比較相關方法及測量背景。


---

# 韋伯把造父變星看得更清楚，能解釋哈伯常數差異嗎？

JWST Observations Reject Unrecognized Crowding of Cepheid Photometry as an Explanation for the Hubble Tension at 8σ Confidence

學門：E05, M06, X06
機構：約翰霍普金斯大學與太空望遠鏡科學研究所
關係：Riess 等作者列約翰霍普金斯大學與太空望遠鏡科學研究所。NASA 公開對照兩部望遠鏡分離擁擠星場的影像。
機構 ni2026-065：Riess 等作者列約翰霍普金斯大學與太空望遠鏡科學研究所。NASA 公開對照兩部望遠鏡分離擁擠星場的影像。 [2](<https://arxiv.org/pdf/2401.04773v1>) [3](<https://science.nasa.gov/asset/webb/uncrowding-cepheids-in-the-near-infrared/>)
狀態：查讀作者稿指定段落，已執行局部數值核對。
查核：2026-12-05

## 研究問題

若哈伯望遠鏡把鄰星的光算進造父變星，這個偏差要多大才足以解釋兩種 H₀ 估計？

Riess 等比較幾何錨點 NGC 4258 與五個超新星宿主的千餘顆造父變星，兩套距離模數的平均差約 −0.01±0.03 星等。 額外光會讓星變亮，使推算距離變短。但距離梯隊比較宿主和錨點，兩邊共有的零點會抵消。真正需要量的是兩邊受擁擠影響的差額。

## 前沿意義

作者針對特定隨距離增加的擁擠假說進行檢定。簡單星等比值無法重建其完整顯著度，也無法排除所有距離梯隊系統誤差。 若讓擁擠偏差依局部表面亮度及週期共同變化，各宿主仍給出一致截距嗎？

## 先備理論

- 星等定義
- 距離梯隊
- 共同誤差

## 形式系統

```text
D₂/D₁=10^(Δμ/5)
```

- f 是混入通量占真實通量的比例，μ 為距離模數
- D 用秒差距表示，Z 為週期光度關係的截距

假設：
- 先把混光視為相加的恆定通量。
- 兩次採用相同光度標尺。

對兩次 μ=5 log₁₀(D/10 pc) 相減再取反函數。

## 核心理論推導

### 1. 加入鄰星光

```text
δm=−2.5 log₁₀(1+f)
```

總通量增加，星等數值減小。 [1](<https://doi.org/10.3847/2041-8213/ad1ddd>) [2](<https://arxiv.org/pdf/2401.04773v1>)

成立條件：先把混光視為相加的恆定通量。

### 2. 用錨點消去共同零點

```text
μhost=μanchor+Zhost−Zanchor
```

若兩個截距都多同一偏差，差分後抵消。 [1](<https://doi.org/10.3847/2041-8213/ad1ddd>) [2](<https://arxiv.org/pdf/2401.04773v1>)

成立條件：共同斜率，已做金屬量與消光修正。

### 3. 把星等差換成距離比

```text
D₂/D₁=10^(Δμ/5)
```

對兩次 μ=5 log₁₀(D/10 pc) 相減再取反函數。 [1](<https://doi.org/10.3847/2041-8213/ad1ddd>) [2](<https://arxiv.org/pdf/2401.04773v1>)

成立條件：兩次採用相同光度標尺。

### 4. 傳到膨脹率

```text
H₀,₂/H₀,₁=10^(−Δμ/5)
```

固定退行速度尺度，重新校準的距離與 H₀ 成反比。 [1](<https://doi.org/10.3847/2041-8213/ad1ddd>) [2](<https://arxiv.org/pdf/2401.04773v1>)

成立條件：只改變整體距離標定。

### 5. 做量級比較

```text
5 log₁₀(73/67.4)≈0.173 mag
```

將示例 73 降到 67.4 需要把距離模數整體上調約 0.17 星等，超過雙望遠鏡平均差的尺度。 [1](<https://doi.org/10.3847/2041-8213/ad1ddd>) [2](<https://arxiv.org/pdf/2401.04773v1>)

成立條件：73 是取整的教學基準，沒有對兩條完整後驗作檢定。

## 證據與結果

Riess 等比較幾何錨點 NGC 4258 與五個超新星宿主的千餘顆造父變星，兩套距離模數的平均差約 −0.01±0.03 星等。 [1](<https://doi.org/10.3847/2041-8213/ad1ddd>) [2](<https://arxiv.org/pdf/2401.04773v1>)

證據閱讀範圍：full-text
限制：作者針對特定隨距離增加的擁擠假說進行檢定。簡單星等比值無法重建其完整顯著度，也無法排除所有距離梯隊系統誤差。

0.03 星等對應約 1.39% 的距離變動。示例所需修正約 0.173 星等。 [2](<https://arxiv.org/pdf/2401.04773v1>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。平均差和隨距離變化的斜率是不同統計量。

## 方法

- 用錨點消去共同零點。若兩個截距都多同一偏差，差分後抵消。
- 把星等差換成距離比。對兩次 μ=5 log₁₀(D/10 pc) 相減再取反函數。
- 傳到膨脹率。固定退行速度尺度，重新校準的距離與 H₀ 成反比。

## 未解問題

- 若讓擁擠偏差依局部表面亮度及週期共同變化，各宿主仍給出一致截距嗎？（編輯延伸提案）[2](<https://arxiv.org/pdf/2401.04773v1>)
- 加入獨立錨點後，哪一部分距離協方差能縮小兩種 H₀ 推論的比較誤差？（編輯延伸提案）[2](<https://arxiv.org/pdf/2401.04773v1>) [4](<https://doi.org/10.1051/0004-6361/201833910>)

## 重現研究設計：局部核算與敏感度檢查

輸入：0.03 星等、示例 73 與 Planck 的 67.4 km/s/Mpc。

1. 對照作者稿。讀摘要、距離模數差分式與測光敏感度比較。另對照 Planck 基準模型結果。
2. 若兩個截距都多同一偏差，差分後抵消。 先核算 μhost=μanchor+Zhost−Zanchor，檢查條件是否成立。
3. 執行 python3 check.py，記下輸出並與下列預期結果比對。平均差和隨距離變化的斜率是不同統計量。
4. 進一步改變假設。加入宿主共用錨點引起的非對角協方差再估斜率。

基線：固定速度，僅調整光度標定。

診斷：
- 平均差和隨距離變化的斜率是不同統計量。
- 加入宿主共用錨點引起的非對角協方差再估斜率。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：0.03 星等對應約 1.39% 的距離變動。示例所需修正約 0.173 星等。

## 已執行的數值核對

0.03 星等對應約 1.39% 的距離變動。示例所需修正約 0.173 星等。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-052/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-052/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://arxiv.org/pdf/2401.04773v1>) 讀摘要、距離模數差分式與測光敏感度比較。另對照 Planck 基準模型結果。
- [4](<https://doi.org/10.1051/0004-6361/201833910>) 核對篇名與書目，供比較相關方法及測量背景。
- [1](<https://doi.org/10.3847/2041-8213/ad1ddd>) 引用時查核正式出版版本。

## 參考文獻

[1] Adam G. Riess, Gagandeep S. Anand, Wenlong Yuan 等. JWST Observations Reject Unrecognized Crowding of Cepheid Photometry as an Explanation for the Hubble Tension at 8σ Confidence. 2024. The Astrophysical Journal Letters. https://doi.org/10.3847/2041-8213/ad1ddd
DOI: 10.3847/2041-8213/ad1ddd
查核範圍：正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。

[2] Adam G. Riess, Gagandeep S. Anand, Wenlong Yuan 等. JWST Observations Reject Unrecognized Crowding of Cepheid Photometry as an Explanation for the Hubble Tension at 8σ Confidence（作者稿）. 2024. arXiv 2401.04773v1，年份採首版. https://arxiv.org/pdf/2401.04773v1
DOI: 未提供
查核範圍：讀摘要、距離模數差分式與測光敏感度比較。另對照 Planck 基準模型結果。

[3] NASA 與韋伯團隊. Uncrowding Cepheids in the Near Infrared. 頁面未標年份. 研究機構或團隊資料. https://science.nasa.gov/asset/webb/uncrowding-cepheids-in-the-near-infrared/
DOI: 未提供
查核範圍：NASA 圖片對照兩部望遠鏡的星場分辨能力。約翰霍普金斯大學署名見作者稿首頁。

[4] Planck Collaboration. Planck 2018 results. VI. Cosmological parameters. 2020. Astronomy & Astrophysics. https://doi.org/10.1051/0004-6361/201833910
DOI: 10.1051/0004-6361/201833910
查核範圍：核對篇名與書目，供比較相關方法及測量背景。


---

# 銀河中心亮環的直徑，怎麼換成黑洞質量？

First Sagittarius A* Event Horizon Telescope Results. I. The Shadow of the Supermassive Black Hole in the Center of the Milky Way

學門：P06, E05, P03
機構：亞利桑那大學參與的事件視界望遠鏡合作組
關係：合作組署名含亞利桑那大學，校方紀錄說明當地望遠鏡與成像研究人員的參與。
機構 ni2026-199：合作組署名含亞利桑那大學，校方紀錄說明當地望遠鏡與成像研究人員的參與。 [2](<https://arxiv.org/pdf/2311.08680v2>) [3](<https://news.arizona.edu/news/uarizona-astronomers-lead-efforts-reveal-black-hole-heart-our-galaxy>)
狀態：查讀作者稿指定段落，已執行局部數值核對。
查核：2026-12-05

## 研究問題

事件視界望遠鏡量到 51.8 微角秒的亮環，為什麼仍需模擬才能推算銀河中心的黑洞質量？

合作組在 1.3 mm 得到亮環直徑 51.8±2.3 微角秒。經校準的角重力半徑中心值為 4.8 微角秒，陰影直徑估計為 48.7±7.0 微角秒。 光線的臨界撞擊參數有解析解。望遠鏡看到的亮度峰還受發光電漿、散射及成像方法影響。必須用模擬校準亮環與重力半徑的關係，再配合距離估質量。

## 前沿意義

亮環、理想臨界曲線及事件視界各有自己的尺度。源在單次觀測中變動，也會影響靜態影像的解讀。 時間變動若與望遠鏡基線取樣相關，校準係數的可信區間會增寬多少？

## 先備理論

- 零測地線
- 有效位勢
- 干涉成像

## 形式系統

```text
bcrit=3√3 r_g，dcrit=6√3 θ_g
```

- r_g=GM/c²，D 是距離，b 是無窮遠所見的撞擊參數
- θ_g=r_g/D，d 是角直徑

假設：
- 史瓦西時空與真空幾何光學。
- 觀測者遠離黑洞。

代回轉向條件，乘二並除以距離便得到角直徑。

## 核心理論推導

### 1. 寫出轉向條件

```text
1/b²=(1−2r_g/r)/r²
```

將球對稱時空的能量與角動量守恆代入光線徑向方程，在轉向點消去徑向速度。 [1](<https://doi.org/10.3847/2041-8213/ac6674>) [2](<https://arxiv.org/pdf/2311.08680v2>)

成立條件：史瓦西時空與真空幾何光學。

### 2. 找臨界軌道

```text
d(r⁻²−2r_gr⁻³)/dr=0 ⇒ r=3r_g
```

有效位勢在外部的極大值對應不穩定圓形光子軌道。 [1](<https://doi.org/10.3847/2041-8213/ac6674>) [2](<https://arxiv.org/pdf/2311.08680v2>)

成立條件：只取視界外正根。

### 3. 算遠處臨界直徑

```text
bcrit=3√3 r_g，dcrit=6√3 θ_g
```

代回轉向條件，乘二並除以距離便得到角直徑。 [1](<https://doi.org/10.3847/2041-8213/ac6674>) [2](<https://arxiv.org/pdf/2311.08680v2>)

成立條件：觀測者遠離黑洞。

### 4. 引入成像校準

```text
α=d亮環/θ_g
```

以數值模型及合成觀測估計比例分布，才能傳播發射結構的不確定度。 [1](<https://doi.org/10.3847/2041-8213/ac6674>) [2](<https://arxiv.org/pdf/2311.08680v2>)

成立條件：模型須涵蓋合理的吸積流。

### 5. 帶入距離

```text
M=c²Dθ_g/G
```

固定角尺度時，質量正比於外部距離估計。 [1](<https://doi.org/10.3847/2041-8213/ac6674>) [2](<https://arxiv.org/pdf/2311.08680v2>)

成立條件：角度須換成弧度。

## 證據與結果

合作組在 1.3 mm 得到亮環直徑 51.8±2.3 微角秒。經校準的角重力半徑中心值為 4.8 微角秒，陰影直徑估計為 48.7±7.0 微角秒。 [1](<https://doi.org/10.3847/2041-8213/ac6674>) [2](<https://arxiv.org/pdf/2311.08680v2>)

證據閱讀範圍：full-text
限制：亮環、理想臨界曲線及事件視界各有自己的尺度。源在單次觀測中變動，也會影響靜態影像的解讀。

非旋轉臨界角直徑約 49.88 微角秒。換用示例距離與作者角重力半徑得約 399 萬太陽質量。 [2](<https://arxiv.org/pdf/2311.08680v2>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。中心值之比只供量級檢查。

## 方法

- 找臨界軌道。有效位勢在外部的極大值對應不穩定圓形光子軌道。
- 算遠處臨界直徑。代回轉向條件，乘二並除以距離便得到角直徑。
- 引入成像校準。以數值模型及合成觀測估計比例分布，才能傳播發射結構的不確定度。

## 未解問題

- 時間變動若與望遠鏡基線取樣相關，校準係數的可信區間會增寬多少？（編輯延伸提案）[2](<https://arxiv.org/pdf/2311.08680v2>)
- 在固定恆星軌道給出的質距比後，哪些亮環偏移仍可由電漿發射高度解釋？（編輯延伸提案）[2](<https://arxiv.org/pdf/2311.08680v2>) [4](<https://doi.org/10.3847/2041-8213/ac6756>)

## 重現研究設計：局部核算與敏感度檢查

輸入：角重力半徑 4.8、亮環直徑 51.8 微角秒，示例距離 8.2 kpc。

1. 對照作者稿。查讀環直徑、角重力半徑與陰影校準的結果表，對讀第六篇度規檢驗的書目。以下推導非旋轉極限。
2. 有效位勢在外部的極大值對應不穩定圓形光子軌道。 先核算 d(r⁻²−2r_gr⁻³)/dr=0 ⇒ r=3r_g，檢查條件是否成立。
3. 執行 python3 check.py，記下輸出並與下列預期結果比對。中心值之比只供量級檢查。
4. 進一步改變假設。在同一距離下改變模擬給出的校準係數，傳播到質量分布。

基線：史瓦西真空臨界曲線。

診斷：
- 中心值之比只供量級檢查。
- 在同一距離下改變模擬給出的校準係數，傳播到質量分布。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：非旋轉臨界角直徑約 49.88 微角秒。換用示例距離與作者角重力半徑得約 399 萬太陽質量。

## 已執行的數值核對

非旋轉臨界角直徑約 49.88 微角秒。換用示例距離與作者角重力半徑得約 399 萬太陽質量。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-053/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-053/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://arxiv.org/pdf/2311.08680v2>) 查讀環直徑、角重力半徑與陰影校準的結果表，對讀第六篇度規檢驗的書目。以下推導非旋轉極限。
- [4](<https://doi.org/10.3847/2041-8213/ac6756>) 核對篇名與書目，供比較相關方法及測量背景。
- [1](<https://doi.org/10.3847/2041-8213/ac6674>) 引用時查核正式出版版本。

## 參考文獻

[1] Event Horizon Telescope Collaboration. First Sagittarius A* Event Horizon Telescope Results. I. The Shadow of the Supermassive Black Hole in the Center of the Milky Way. 2022. The Astrophysical Journal Letters. https://doi.org/10.3847/2041-8213/ac6674
DOI: 10.3847/2041-8213/ac6674
查核範圍：正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。

[2] Event Horizon Telescope Collaboration. First Sagittarius A* Event Horizon Telescope Results. I. The Shadow of the Supermassive Black Hole in the Center of the Milky Way（作者稿）. 2023. arXiv 2311.08680v2，年份採首版. https://arxiv.org/pdf/2311.08680v2
DOI: 未提供
查核範圍：查讀環直徑、角重力半徑與陰影校準的結果表，對讀第六篇度規檢驗的書目。以下推導非旋轉極限。

[3] 亞利桑那大學. UArizona astronomers lead efforts that reveal the black hole at the heart of our galaxy. 頁面未標年份. 研究機構或團隊資料. https://news.arizona.edu/news/uarizona-astronomers-lead-efforts-reveal-black-hole-heart-our-galaxy
DOI: 未提供
查核範圍：合作組署名含亞利桑那大學，校方紀錄說明當地望遠鏡與成像研究人員的參與。 作者單位以論文署名為準。

[4] Event Horizon Telescope Collaboration. First Sagittarius A* Event Horizon Telescope Results. VI. Testing the Black Hole Metric. 2022. The Astrophysical Journal Letters. https://doi.org/10.3847/2041-8213/ac6756
DOI: 10.3847/2041-8213/ac6756
查核範圍：核對篇名與書目，供比較相關方法及測量背景。


---

# GW231123 的兩個黑洞有多重？先分清源端與探測器的時間尺度

GW231123: A Binary Black Hole Merger with Total Mass 190–265 M☉

學門：P06, E05, M06
機構：加州理工學院 LIGO 實驗室與 LIGO、Virgo、KAGRA 合作組
關係：論文列加州理工學院 LIGO 實驗室等機構，訊號由兩座 LIGO 觀測站記錄。
機構 ni2026-045：論文列加州理工學院 LIGO 實驗室等機構，訊號由兩座 LIGO 觀測站記錄。 [2](<https://arxiv.org/pdf/2507.08219v3>) [3](<https://dcc.ligo-wa.caltech.edu/LIGO-P2500026-v6/public>)
狀態：查讀作者稿指定段落，已執行局部數值核對。
查核：2026-12-05

## 研究問題

為什麼重力波形先約束帶紅移的質量？把兩個分量質量的中位數相加，又會漏掉什麼？

合作組報告源端分量質量中心值約為 137 與 101 個太陽質量，紅移中心值約 0.40。論文給出的總質量範圍為 190–265 個太陽質量。 宇宙膨脹拉長到達時間，波形中的質量時間尺度也乘上 1+z。要估源端質量須結合距離與宇宙學。總質量的可信區間還要保留兩個分量的後驗相關。

## 前沿意義

這類大質量訊號在可觀測頻帶的旋近段短，進動、自旋與合併波形的模型差異會影響推論。下列最低階公式只用於說明尺度。 不同波形家族若改用相同自旋先驗，質量範圍的差距會縮小多少？

## 先備理論

- 重力波相位
- 紅移變換
- 聯合後驗

## 形式系統

```text
df/dt=(96/5)π^(8/3)(Gℳ/c³)^(5/3) f^(11/3)
```

- M 是兩質量之和，η 是對稱質量比，ℳ 是啁啾質量
- f 為重力波頻率，下標 det 表探測器框架

假設：
- 兩質量為正，η 至多 1/4。
- 本式先把時間、質量與頻率置於相同框架。

係數的質量冪次決定時間伸長如何映射到質量。

## 核心理論推導

### 1. 把質量拆成尺度和形狀

```text
M=m₁+m₂，η=m₁m₂/M²
```

兩分量同乘一個常數時，η 保持不變。 [1](<https://doi.org/10.3847/2041-8213/ae0c9c>) [2](<https://arxiv.org/pdf/2507.08219v3>)

成立條件：兩質量為正，η 至多 1/4。

### 2. 組合啁啾質量

```text
ℳ=Mη^(3/5)
```

牛頓束縛能配上四極輻射能流，頻率演變係數含 ηM^(5/3)。 [1](<https://doi.org/10.3847/2041-8213/ae0c9c>) [2](<https://arxiv.org/pdf/2507.08219v3>)

成立條件：準圓軌道、最低階旋近。

### 3. 寫出觀測頻率變化

```text
df/dt=(96/5)π^(8/3)(Gℳ/c³)^(5/3) f^(11/3)
```

係數的質量冪次決定時間伸長如何映射到質量。 [1](<https://doi.org/10.3847/2041-8213/ae0c9c>) [2](<https://arxiv.org/pdf/2507.08219v3>)

成立條件：本式先把時間、質量與頻率置於相同框架。

### 4. 變換到觀測者

```text
fdet=f/(1+z)，tdet=(1+z)t ⇒ ℳdet=(1+z)ℳ
```

左側除以伸長因子的平方，右側頻率項除以其 11/3 次方，餘下由質量吸收。 [1](<https://doi.org/10.3847/2041-8213/ae0c9c>) [2](<https://arxiv.org/pdf/2507.08219v3>)

成立條件：事件期間紅移固定。

### 5. 保留後驗配對

```text
M⁽ⁱ⁾=m₁⁽ⁱ⁾+m₂⁽ⁱ⁾
```

應逐筆相加再取分位數，才能保留相關性。用中心值相加只能做算術檢查。 [1](<https://doi.org/10.3847/2041-8213/ae0c9c>) [2](<https://arxiv.org/pdf/2507.08219v3>)

成立條件：樣本必須來自同一聯合後驗。

## 證據與結果

合作組報告源端分量質量中心值約為 137 與 101 個太陽質量，紅移中心值約 0.40。論文給出的總質量範圍為 190–265 個太陽質量。 [1](<https://doi.org/10.3847/2041-8213/ae0c9c>) [2](<https://arxiv.org/pdf/2507.08219v3>)

證據閱讀範圍：full-text
限制：這類大質量訊號在可觀測頻帶的旋近段短，進動、自旋與合併波形的模型差異會影響推論。下列最低階公式只用於說明尺度。

兩個中心值相加為 238 個太陽質量。對應探測器總質量約 333.2 個太陽質量，對稱質量比約 0.244。 [2](<https://arxiv.org/pdf/2507.08219v3>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。中心值代入不會產生可信區間。

## 方法

- 組合啁啾質量。牛頓束縛能配上四極輻射能流，頻率演變係數含 ηM^(5/3)。
- 寫出觀測頻率變化。係數的質量冪次決定時間伸長如何映射到質量。
- 變換到觀測者。左側除以伸長因子的平方，右側頻率項除以其 11/3 次方，餘下由質量吸收。

## 未解問題

- 不同波形家族若改用相同自旋先驗，質量範圍的差距會縮小多少？（編輯延伸提案）[2](<https://arxiv.org/pdf/2507.08219v3>)
- 與頻帶內旋近較長的事件比較，移除低頻資料後哪些質量組合最不穩定？（編輯延伸提案）[2](<https://arxiv.org/pdf/2507.08219v3>) [4](<https://doi.org/10.1103/physrevlett.116.061102>)

## 重現研究設計：局部核算與敏感度檢查

輸入：分量質量中心值 137、101 個太陽質量，z=0.40。

1. 對照作者稿。讀摘要、源端參數與波形系統誤差討論。比較同組早期 GW150914 論文的質量標示。
2. 牛頓束縛能配上四極輻射能流，頻率演變係數含 ηM^(5/3)。 先核算 ℳ=Mη^(3/5)，檢查條件是否成立。
3. 執行 python3 check.py，記下輸出並與下列預期結果比對。中心值代入不會產生可信區間。
4. 進一步改變假設。下載聯合後驗，分波形模型逐筆換算並比較分位數。

基線：固定一組參數，對照源端與探測器框架。

診斷：
- 中心值代入不會產生可信區間。
- 下載聯合後驗，分波形模型逐筆換算並比較分位數。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：兩個中心值相加為 238 個太陽質量。對應探測器總質量約 333.2 個太陽質量，對稱質量比約 0.244。

## 已執行的數值核對

兩個中心值相加為 238 個太陽質量。對應探測器總質量約 333.2 個太陽質量，對稱質量比約 0.244。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-054/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-054/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://arxiv.org/pdf/2507.08219v3>) 讀摘要、源端參數與波形系統誤差討論。比較同組早期 GW150914 論文的質量標示。
- [4](<https://doi.org/10.1103/physrevlett.116.061102>) 核對篇名與書目，供比較相關方法及測量背景。
- [1](<https://doi.org/10.3847/2041-8213/ae0c9c>) 引用時查核正式出版版本。

## 參考文獻

[1] LIGO Scientific Collaboration、Virgo Collaboration、KAGRA Collaboration. GW231123: A Binary Black Hole Merger with Total Mass 190–265 M☉. 2025. The Astrophysical Journal Letters. https://doi.org/10.3847/2041-8213/ae0c9c
DOI: 10.3847/2041-8213/ae0c9c
查核範圍：正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。

[2] LIGO Scientific Collaboration、Virgo Collaboration、KAGRA Collaboration. GW231123: A Binary Black Hole Merger with Total Mass 190–265 M☉（作者稿）. 2025. arXiv 2507.08219v3，年份採首版. https://arxiv.org/pdf/2507.08219v3
DOI: 未提供
查核範圍：讀摘要、源端參數與波形系統誤差討論。比較同組早期 GW150914 論文的質量標示。

[3] LIGO 科學合作組. GW231123 研究文件. 頁面未標年份. 研究機構或團隊資料. https://dcc.ligo-wa.caltech.edu/LIGO-P2500026-v6/public
DOI: 未提供
查核範圍：論文列加州理工學院 LIGO 實驗室等機構，訊號由兩座 LIGO 觀測站記錄。 作者單位以論文署名為準。

[4] LIGO Scientific Collaboration、Virgo Collaboration. Observation of Gravitational Waves from a Binary Black Hole Merger. 2016. Physical Review Letters. https://doi.org/10.1103/physrevlett.116.061102
DOI: 10.1103/physrevlett.116.061102
查核範圍：核對篇名與書目，供比較相關方法及測量背景。


---

# 仙女座星系的 118 個超級氣泡，能維持中性氫湍流嗎？

Supernova origin of galactic turbulence revealed by superbubbles

學門：E05, P01, M07
機構：北京清華大學天文系與 FAST、JVLA 研究團隊
關係：作者稿列清華大學天文系，校方說明李菂團隊與多機構合作分析仙女座星系的中性氫。
機構 ni2026-008：作者稿列清華大學天文系，校方說明李菂團隊與多機構合作分析仙女座星系的中性氫。 [2](<https://arxiv.org/pdf/2609.21854v1v1>) [3](<https://astro.tsinghua.edu.cn/en/info/1026/2866.htm>)
狀態：查讀作者稿指定段落，已執行局部數值核對。
查核：2026-12-05

## 研究問題

用氣泡半徑和膨脹速度估算單位體積的能量注入率時，為什麼速度的誤差特別重要？

研究團隊合併 FAST 與 JVLA 的中性氫資料，辨識 118 個超級氣泡。作者比較膨脹動能注入與湍流耗散的徑向分布，發現成群超新星具有維持所見湍流的能量規模。 速度同時決定氣體動能和膨脹時間。若半徑遵循連續供能解，兩者合起來讓注入率正比於速度三次方。比較不同星系半徑的能量收支時，須同時處理密度與速度選樣。

## 前沿意義

能量充足仍須說明膨脹運動轉成隨機湍流的效率。氣泡互相投影重疊、盤厚與小氣泡漏檢都會改變估計。 以人工氣泡注入資料立方體後，能否量化外盤低速氣泡的漏檢率？

## 先備理論

- 自相似解
- 動能密度
- 對數誤差傳播

## 形式系統

```text
ė=(Mv²/2)/(Vt)=μnv²/(2t)
```

- r 是氣泡半徑，v 是膨脹速度，n 為氫原子數密度
- μ=2.34×10⁻²⁴ g 是計入氦後每個氫原子所代表的質量

假設：
- 連續供能且周圍介質近似均勻。
- 只計殼層整體膨脹動能。

質量正比於體積，除以體積時幾何因子消去。

## 核心理論推導

### 1. 由膨脹律估年齡

```text
r∝t^(3/5) ⇒ t=0.6r/v
```

對時間微分得到 v=0.6r/t，再反解年齡。 [1](<https://doi.org/10.1038/s41550-026-02981-9>) [2](<https://arxiv.org/pdf/2609.21854v1v1>)

成立條件：連續供能且周圍介質近似均勻。

### 2. 估掃過質量

```text
M=μnV，V=4πr³/3
```

把氣泡外圍估出的密度當成原先填滿體積的平均密度。 [1](<https://doi.org/10.1038/s41550-026-02981-9>) [2](<https://arxiv.org/pdf/2609.21854v1v1>)

成立條件：球對稱，足夠掌握盤厚。

### 3. 算單位體積供能率

```text
ė=(Mv²/2)/(Vt)=μnv²/(2t)
```

質量正比於體積，除以體積時幾何因子消去。 [1](<https://doi.org/10.1038/s41550-026-02981-9>) [2](<https://arxiv.org/pdf/2609.21854v1v1>)

成立條件：只計殼層整體膨脹動能。

### 4. 代回年齡

```text
ė=μnv³/(1.2r)
```

速度除了平方動能項，還透過較短的膨脹時間再多貢獻一次。 [1](<https://doi.org/10.1038/s41550-026-02981-9>) [2](<https://arxiv.org/pdf/2609.21854v1v1>)

成立條件：相同自相似指數。

### 5. 估敏感度

```text
δ ln ė=δ ln n+3δ ln v−δ ln r
```

速度的對數偏差放大三倍。若直接提高 10%，精確乘數為 1.331。 [1](<https://doi.org/10.1038/s41550-026-02981-9>) [2](<https://arxiv.org/pdf/2609.21854v1v1>)

成立條件：單獨變動速度時固定密度與半徑。

## 證據與結果

研究團隊合併 FAST 與 JVLA 的中性氫資料，辨識 118 個超級氣泡。作者比較膨脹動能注入與湍流耗散的徑向分布，發現成群超新星具有維持所見湍流的能量規模。 [1](<https://doi.org/10.1038/s41550-026-02981-9>) [2](<https://arxiv.org/pdf/2609.21854v1v1>)

證據閱讀範圍：full-text
限制：能量充足仍須說明膨脹運動轉成隨機湍流的效率。氣泡互相投影重疊、盤厚與小氣泡漏檢都會改變估計。

示例年齡約 11.73 Myr，供能率約 7.11×10⁻²⁸ erg cm⁻³ s⁻¹。初稿樣本中有投影重疊的比例約 35.6%。 [2](<https://arxiv.org/pdf/2609.21854v1v1>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。教學例代表單一理想氣泡。

## 方法

- 估掃過質量。把氣泡外圍估出的密度當成原先填滿體積的平均密度。
- 算單位體積供能率。質量正比於體積，除以體積時幾何因子消去。
- 代回年齡。速度除了平方動能項，還透過較短的膨脹時間再多貢獻一次。

## 未解問題

- 以人工氣泡注入資料立方體後，能否量化外盤低速氣泡的漏檢率？（編輯延伸提案）[2](<https://arxiv.org/pdf/2609.21854v1v1>)
- 若把投影重疊的氣泡視為同一供能區，徑向能量平衡還能維持嗎？（編輯延伸提案）[2](<https://arxiv.org/pdf/2609.21854v1v1>) [4](<https://cloud.tsinghua.edu.cn/d/459ac2c2c8c847e68781/>)

## 重現研究設計：局部核算與敏感度檢查

輸入：教學例取半徑 300 pc、速度 15 km/s、密度 0.1 cm⁻³。另用作者初稿投影重疊數 42/118。

1. 對照作者稿。查讀 2026 年作者初稿式 (1)、圖 2–3 與重疊討論，核對正式出版摘要與資料入口。數值例依初稿模型。
2. 把氣泡外圍估出的密度當成原先填滿體積的平均密度。 先核算 M=μnV，V=4πr³/3，檢查條件是否成立。
3. 執行 python3 check.py，記下輸出並與下列預期結果比對。教學例代表單一理想氣泡。
4. 進一步改變假設。對真實氣泡逐個傳播密度與速度協方差，再按星系半徑分箱。

基線：比較先算動能密度再除以年齡，與直接代入速度三次方兩條途徑。

診斷：
- 教學例代表單一理想氣泡。
- 對真實氣泡逐個傳播密度與速度協方差，再按星系半徑分箱。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：示例年齡約 11.73 Myr，供能率約 7.11×10⁻²⁸ erg cm⁻³ s⁻¹。初稿樣本中有投影重疊的比例約 35.6%。

## 已執行的數值核對

示例年齡約 11.73 Myr，供能率約 7.11×10⁻²⁸ erg cm⁻³ s⁻¹。初稿樣本中有投影重疊的比例約 35.6%。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-055/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G09-055/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://arxiv.org/pdf/2609.21854v1v1>) 查讀 2026 年作者初稿式 (1)、圖 2–3 與重疊討論，核對正式出版摘要與資料入口。數值例依初稿模型。
- [4](<https://cloud.tsinghua.edu.cn/d/459ac2c2c8c847e68781/>) 延伸對讀。期刊提供的資料立方體入口，可供逐泡量測。此次核算採公式與摘要數字。
- [1](<https://doi.org/10.1038/s41550-026-02981-9>) 引用時查核正式出版版本。

## 參考文獻

[1] Fanyi Meng, Chao-Wei Tsai, Jingwen Wu 等. Supernova origin of galactic turbulence revealed by superbubbles. 2026. Nature Astronomy. https://doi.org/10.1038/s41550-026-02981-9
DOI: 10.1038/s41550-026-02981-9
查核範圍：正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。

[2] Fanyi Meng, Chao-Wei Tsai, Jingwen Wu 等. Supernova origin of galactic turbulence revealed by superbubbles（作者稿）. 2026. arXiv 2609.21854v1，2026 年公開的初投版本. https://arxiv.org/pdf/2609.21854v1v1
DOI: 未提供
查核範圍：查讀 2026 年作者初稿式 (1)、圖 2–3 與重疊討論，核對正式出版摘要與資料入口。數值例依初稿模型。

[3] 北京清華大學天文系. Tsinghua-led team finds that superbubbles drive turbulence in the Andromeda galaxy. 頁面未標年份. 研究機構或團隊資料. https://astro.tsinghua.edu.cn/en/info/1026/2866.htm
DOI: 未提供
查核範圍：作者稿列清華大學天文系，校方說明李菂團隊與多機構合作分析仙女座星系的中性氫。 作者單位以論文署名為準。

[4] M31 研究團隊. M31 FAST + JVLA H I FITS data cube. 2026. 期刊資料可用性聲明所列典藏. https://cloud.tsinghua.edu.cn/d/459ac2c2c8c847e68781/
DOI: 未提供
查核範圍：延伸對讀。期刊提供的資料立方體入口，可供逐泡量測。此次核算採公式與摘要數字。
