# 全球前沿論文導讀合輯

# 從同一方向觀察奈米棒，怎麼區分整群傾斜與排列鬆散？

Orientation tomography of lanthanide-doped nanoprobes by polarization-resolved micro-spectroscopy

學門：P03, C04, M02
機構：巴黎理工學院聯盟（IP Paris）／École polytechnique
關係：Lilian Magermans、Marcello Bonetti 等署名 École polytechnique、CNRS 與 IP Paris 的凝態物理實驗室。

狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-06

## 研究問題

從同一方向觀察奈米棒，怎麼區分整群傾斜與排列鬆散？

研究以摻銪磷酸鑭奈米棒的電、磁偶極發射重建液晶和微流道內的取向。橫向與軸向解析度約 0.5 和 1 μm。量幾條具有不同偏振選擇性的銪離子發射線。傾斜與取向分散都會削弱單一偏振通道的對比，聯合光譜再加上邊界條件，才能限制局部指向與序參量。

## 前沿意義

重建三維指向場時，先指定的局部有序度和界面錨定會影響缺陷的判讀。可辨識性必須連同這些條件報告。

## 先備理論

- 偏振光譜
- 方向統計
- 張量特徵分解

## 形式系統

```text
V實/V理≈(0.50/0.14)²(1.0/0.30)
```

- u 是單根棒的單位軸，n 是局部主方向，β 為兩者夾角。
- M=⟨uuᵀ⟩ 為方向二階矩，e 是分析偏振的單位向量。

假設：
- 只描述二階取向，雙峰分布可能具有相同 S。
- 比較相同形狀與寬度定義的近似焦體積。

將兩個橫向寬度和一個軸向寬度相乘，實測尺度乘積約為理論估計的 42.5 倍。體素內混合會降低偏振對比。

## 核心理論推導

### 1. 用無頭尾方向定義序參量

```text
S=⟨(3 cos²β−1)/2⟩
```

平方使 u 和 −u 等價。各向同性時 cos²β 平均為 1/3，完全沿軸排列時為 1。 [1](<https://doi.org/10.1038/s41467-026-78323-0>)

成立條件：只描述二階取向，雙峰分布可能具有相同 S。

### 2. 分解二階矩

```text
λ∥=(1+2S)/3，λ⊥=(1−S)/3
```

由 S 定義得到沿軸分量。因 tr M=1，剩餘權重在兩個橫向維度平分。 [1](<https://doi.org/10.1038/s41467-026-78323-0>)

成立條件：分布繞 n 具有軸對稱性。

### 3. 將偏振投影連到觀測

```text
eᵀMe=(1−S)/3+S(e·n)²
```

寫 M=λ⊥I+Snnᵀ 再左右乘 e。S 與方向投影同時進入訊號，造成單通道退化。 [1](<https://doi.org/10.1038/s41467-026-78323-0>)

成立條件：示範理想軸向電偶極。磁偶極、截面及物鏡收光需使用原文校準。

### 4. 比較有序與傾斜的等效解

```text
S=0.85 ⇒ λ∥=0.90，β_eff=arccos√0.90
```

若把所有棒限制在同一圓錐面，可用 18.43° 代表相同二階矩。不同角度分布仍可給同一數字。 [1](<https://doi.org/10.1038/s41467-026-78323-0>)

成立條件：等效圓錐角只在單一傾角模型下等於實際傾角。

### 5. 估計空間平均的尺度

```text
V實/V理≈(0.50/0.14)²(1.0/0.30)
```

將兩個橫向寬度和一個軸向寬度相乘，實測尺度乘積約為理論估計的 42.5 倍。體素內混合會降低偏振對比。 [1](<https://doi.org/10.1038/s41467-026-78323-0>)

成立條件：比較相同形狀與寬度定義的近似焦體積。

## 證據與結果

研究以摻銪磷酸鑭奈米棒的電、磁偶極發射重建液晶和微流道內的取向。橫向與軸向解析度約 0.5 和 1 μm。 [1](<https://doi.org/10.1038/s41467-026-78323-0>)

證據閱讀範圍：full-text
限制：小於焦體積的方向變化會混入表觀無序。

在花狀結構的分析中，作者假定基板附近垂直錨定，據此估計序參量 S=0.85，再求各體素的取向。 [1](<https://doi.org/10.1038/s41467-026-78323-0>)

證據閱讀範圍：full-text
限制：單視角光譜仍有傾斜方向的鏡像歧義，作者另用界面條件選擇分支。

## 方法

- 用無頭尾方向定義序參量
- 將偏振投影連到觀測
- 估計空間平均的尺度

## 未解問題

- 若在同區增加第二個觀察角，哪些體素能同時確定 S 和傾角符號？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-026-78323-0>)
- 改變焦體積後，能否分離真實無序與未解析的指向梯度？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-026-78323-0>)

## 重現研究設計：從局部核算到原文檢驗 · 液晶取向

輸入：Zenodo 的參考偏振光譜、原始斷層資料及作者 Python 範例。

1. 下載本題的 check.py 與同目錄所列資料，使用 Python 3 執行。以下為延伸實作設計。
2. 先用參考棒校準不同躍遷的響應，保留背景估計。
3. 分別固定 S 和允許 S 空間變化，保存兩組傾角解。
4. 以實測點擴散函數卷積合成缺陷，再檢查反演的 S 偏差。
5. 改變基板錨定角，繪製鏡像分支選擇及擬合殘差。

基線：圖 1–6、補圖 4 與光學解析度討論。研究以摻銪磷酸鑭奈米棒的電、磁偶極發射重建液晶和微流道內的取向。橫向與軸向解析度約 0.5 和 1 μm。

診斷：
- 以實測點擴散函數卷積合成缺陷，再檢查反演的 S 偏差。
- 改變基板錨定角，繪製鏡像分支選擇及擬合殘差。

交付：
- 液晶取向的參數、單位與輸入版本表
- 圖 1–6、補圖 4 與光學解析度討論的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：依補圖 4 所用 S 及正文解析度換算方向矩和焦體積尺度比。等效單角採圓錐假設。 其餘研究流程尚待執行。
預期用途：依補圖 4 所用 S 及正文解析度換算方向矩和焦體積尺度比。等效單角採圓錐假設。 程式輸出 軸向二階矩 0.900，橫向各 0.050，等效單角 18.43°，解析尺度乘積比 42.52。

## 已執行的數值核對

依補圖 4 所用 S 及正文解析度換算方向矩和焦體積尺度比。等效單角採圓錐假設。 程式輸出 軸向二階矩 0.900，橫向各 0.050，等效單角 18.43°，解析尺度乘積比 42.52。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-001/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-001/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-026-78323-0>) 先看圖 1–6、補圖 4 與光學解析度討論，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13751601/>) 對照署名、方法與圖說。先用參考棒校準不同躍遷的響應，保留背景估計。
- [3](<https://doi.org/10.1038/s41467-021-22158-4>) 追溯主文的背景文獻「Measuring 3D orientation of nanocrystals via polarized luminescence of rare-earth dopants」。
- [4](<https://doi.org/10.1038/s41467-020-19064-6>) 追溯主文的背景文獻「Birefringent Fourier filtering for single molecule coordinate and height super-resolution imaging with dithering and orientation」。

## 參考文獻

[1] Lilian Magermans, Marcello Bonetti, Thierry Gacoin, Jongwook Kim. Orientation tomography of lanthanide-doped nanoprobes by polarization-resolved micro-spectroscopy. 2026. Nature Communications 原始研究. https://doi.org/10.1038/s41467-026-78323-0
DOI: 10.1038/s41467-026-78323-0
查核範圍：查讀期刊全文的研究設計、圖 1–6、補圖 4 與光學解析度討論與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。

[2] Lilian Magermans, Marcello Bonetti, Thierry Gacoin, Jongwook Kim. 作者與機構署名 · Orientation tomography of lanthanide-doped nanoprobes by polarization-resolved micro-spectroscopy. 2026. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC13751601/
DOI: 10.1038/s41467-026-78323-0
查核範圍：依 XML 作者標記對照機構編號。Lilian Magermans、Marcello Bonetti 等署名 École polytechnique、CNRS 與 IP Paris 的凝態物理實驗室。

[3] Jeongmo Kim, Reinaldo Chacón, Zijun Wang, Eric Larquet 等. Measuring 3D orientation of nanocrystals via polarized luminescence of rare-earth dopants. 2021. Nature Communications · 延伸文獻. https://doi.org/10.1038/s41467-021-22158-4
DOI: 10.1038/s41467-021-22158-4
查核範圍：由主文參考資料第 1 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Valentina Curcio, Luis A. Alemán-Castañeda, Thomas G. Brown, Sophie Brasselet 等. Birefringent Fourier filtering for single molecule coordinate and height super-resolution imaging with dithering and orientation. 2020. Nature Communications · 延伸文獻. https://doi.org/10.1038/s41467-020-19064-6
DOI: 10.1038/s41467-020-19064-6
查核範圍：由主文參考資料第 6 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[5] . 偏振光譜、斷層影像與參考資料. 頁面未標年份. 論文所列公開入口. https://doi.org/10.5281/zenodo.22638798
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。

[6] . 三維取向反演程式與範例. 頁面未標年份. 論文所列公開入口. https://doi.org/10.5281/zenodo.17804430
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。


---

# 北太平洋持續強降水變多，怎麼判斷冬季噴流的改變有多少來自事件頻率？

Tropical origins of the recent trends in Northern Hemisphere wintertime jet streams

學門：E03, M06, X04
機構：巴黎理工學院聯盟（IP Paris）／École polytechnique
關係：Gwendal Rivière 署名 LMD/IPSL，該聯合單位列 École polytechnique、IP Paris、CNRS、ENS–PSL 及 Sorbonne Université。

狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-06

## 研究問題

北太平洋持續強降水變多，怎麼判斷冬季噴流的改變有多少來自事件頻率？

圖 3 列出北太平洋兩期共 74 次事件，1979–2001 年有 20 次，2002–2024 年有 54 次。按所列計數直接相除為 2.70 倍，正文一處描述約 2.5 倍。先用同一門檻和事件定義比較次數，再把事件期間的風場異常與其餘日子分開平均。這樣可以估計噴流季平均改變中，有多少來自事件更常出現，有多少來自事件本身的環流更強。

## 前沿意義

熱帶降水、季內振盪與中緯度風暴會互相影響。時間先後和渦動通量能約束機制，但無法單靠合成圖分配外部強迫的因果份額。

## 先備理論

- 氣候再分析
- 事件合成
- 渦動動量輸送

## 形式系統

```text
ΔŪ=Δf(U_H,1−U_N,1)+f₂ΔU_H+(1−f₂)ΔU_N
```

- P 是區域降水，P_L 是低頻分量，H 表示事件所涵蓋的日子。
- f 為事件日比例，U_H 與 U_N 為事件和其餘日子的條件平均風速。

假設：
- 標準化基準、濾波端點及峰值規則須在兩期一致。
- 此為本院延伸分解，若改變替換順序，交互作用的歸屬也會改變。

先用舊期強度換入新期頻率，再更新兩種條件平均，可逐格繪製頻率與強度貢獻。

## 核心理論推導

### 1. 先固定事件母體

```text
z(t)=[P_L(t)−μ]/σ，z>1.5
```

保留週期大於十天的變化，找出符合門檻且高於前後兩日對照值的中心日，避免直接把連續強降水日數當次數。 [1](<https://doi.org/10.1038/s41467-026-74980-3>)

成立條件：標準化基準、濾波端點及峰值規則須在兩期一致。

### 2. 分清計數比和發生率比

```text
RR=(54/E₂)/(20/E₁)=2.70 E₁/E₂
```

E 是有效觀測冬季數。若兩段暴露相等，後期計數增加 170%。 [1](<https://doi.org/10.1038/s41467-026-74980-3>)

成立條件：等暴露是算例條件，圖 3 的 74 為事件總數。

### 3. 量化最簡單的計數不確定性

```text
SE[ln RR]≈√(1/54+1/20)
```

取對數後的兩個 Poisson 計數由一階誤差傳播得到相加的倒數變異。 [1](<https://doi.org/10.1038/s41467-026-74980-3>)

成立條件：這個示意近似假設獨立事件及固定暴露。季內群聚需整冬重抽樣。

### 4. 把冬季風場按事件分解

```text
Ū=f U_H+(1−f)U_N
```

把每一天歸入唯一類別。長事件影響天數多於短事件，所以 f 需由日資料計算。 [1](<https://doi.org/10.1038/s41467-026-74980-3>)

成立條件：重疊視窗先取聯集，每日等權。

### 5. 精確拆開兩期的平均差

```text
ΔŪ=Δf(U_H,1−U_N,1)+f₂ΔU_H+(1−f₂)ΔU_N
```

先用舊期強度換入新期頻率，再更新兩種條件平均，可逐格繪製頻率與強度貢獻。 [1](<https://doi.org/10.1038/s41467-026-74980-3>)

成立條件：此為本院延伸分解，若改變替換順序，交互作用的歸屬也會改變。

## 證據與結果

圖 3 列出北太平洋兩期共 74 次事件，1979–2001 年有 20 次，2002–2024 年有 54 次。按所列計數直接相除為 2.70 倍，正文一處描述約 2.5 倍。 [1](<https://doi.org/10.1038/s41467-026-74980-3>)

證據閱讀範圍：full-text
限制：這是圖示計數比。重算每冬發生率須核對資料邊界、完整冬季數與事件分群。

事件合成顯示北太平洋噴流向極側先增強，北大西洋噴流隨後加速。作者將此與熱帶太平洋降水及渦動活動相連。 [1](<https://doi.org/10.1038/s41467-026-74980-3>)

證據閱讀範圍：full-text
限制：同一冬季的事件可能相關，逐事件獨立抽樣容易低估誤差。

## 方法

- 先固定事件母體
- 量化最簡單的計數不確定性
- 精確拆開兩期的平均差

## 未解問題

- 若把 ENSO 強度及 MJO 相位分布標準化，兩期事件率比還剩多少？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-026-74980-3>)
- 改變事件視窗長度後，北大西洋風場增強仍能由上游渦動能通量預示嗎？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-026-74980-3>)

## 重現研究設計：從局部核算到原文檢驗 · 北太平洋冬季噴流

輸入：與主文同一區域、氣壓層及冬季月份的 ERA5 降水與風場，另取 Niño3.4 和 MJO 相位。

1. 下載本題的 check.py 與同目錄所列資料，使用 Python 3 執行。以下為延伸實作設計。
2. 依補圖 5 重建濾波與峰值日，逐年列出有效冬季和事件。
3. 先對照圖 3 的 20、54，再檢查不同門檻和起訖年。
4. 以無重複事件日遮罩分解噴流差，另做滯後風場與渦動能合成。
5. 按冬季整塊重抽樣，並在 ENSO 及 MJO 分層後比較頻率項。

基線：圖 2–5 與持續降水事件選取方法。圖 3 列出北太平洋兩期共 74 次事件，1979–2001 年有 20 次，2002–2024 年有 54 次。按所列計數直接相除為 2.70 倍，正文一處描述約 2.5 倍。

診斷：
- 以無重複事件日遮罩分解噴流差，另做滯後風場與渦動能合成。
- 按冬季整塊重抽樣，並在 ENSO 及 MJO 分層後比較頻率項。

交付：
- 北太平洋冬季噴流的參數、單位與輸入版本表
- 圖 2–5 與持續降水事件選取方法的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：依圖 3 計數重算倍數。區間另假設兩期等暴露及獨立 Poisson 計數，供敏感度教學。 其餘研究流程尚待執行。
預期用途：依圖 3 計數重算倍數。區間另假設兩期等暴露及獨立 Poisson 計數，供敏感度教學。 程式輸出 事件數比 2.70，增加 170%，獨立 Poisson 示意區間 1.62–4.51。

## 已執行的數值核對

依圖 3 計數重算倍數。區間另假設兩期等暴露及獨立 Poisson 計數，供敏感度教學。 程式輸出 事件數比 2.70，增加 170%，獨立 Poisson 示意區間 1.62–4.51。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-002/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-002/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-026-74980-3>) 先看圖 2–5 與持續降水事件選取方法，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13458359/>) 對照署名、方法與圖說。依補圖 5 重建濾波與峰值日，逐年列出有效冬季和事件。
- [3](<https://doi.org/10.1126/sciadv.abn3112>) 追溯主文的背景文獻「Climate models fail to capture strengthening wintertime North Atlantic jet and impacts on Europe」。
- [4](<https://doi.org/10.1038/s41586-024-07452-7>) 追溯主文的背景文獻「Possible shift in controls of the tropical Pacific surface warming pattern」。

## 參考文獻

[1] Gwendal Rivière, Sébastien Fromang, Sebastian Schemm. Tropical origins of the recent trends in Northern Hemisphere wintertime jet streams. 2026. Nature Communications 原始研究. https://doi.org/10.1038/s41467-026-74980-3
DOI: 10.1038/s41467-026-74980-3
查核範圍：查讀期刊全文的研究設計、圖 2–5 與持續降水事件選取方法與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。

[2] Gwendal Rivière, Sébastien Fromang, Sebastian Schemm. 作者與機構署名 · Tropical origins of the recent trends in Northern Hemisphere wintertime jet streams. 2026. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC13458359/
DOI: 10.1038/s41467-026-74980-3
查核範圍：依 XML 作者標記對照機構編號。Gwendal Rivière 署名 LMD/IPSL，該聯合單位列 École polytechnique、IP Paris、CNRS、ENS–PSL 及 Sorbonne Université。

[3] Russell Blackport, John C. Fyfe. Climate models fail to capture strengthening wintertime North Atlantic jet and impacts on Europe. 2022. Science Advances · 延伸文獻. https://doi.org/10.1126/sciadv.abn3112
DOI: 10.1126/sciadv.abn3112
查核範圍：由主文參考資料第 22 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Masahiro Watanabe, Sarah M. Kang, Matthew Collins, Yen-Ting Hwang 等. Possible shift in controls of the tropical Pacific surface warming pattern. 2024. Nature · 延伸文獻. https://doi.org/10.1038/s41586-024-07452-7
DOI: 10.1038/s41586-024-07452-7
查核範圍：由主文參考資料第 29 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[5] . Copernicus 氣候資料庫的 ERA5 再分析入口. 頁面未標年份. 論文所列公開入口. https://cds.climate.copernicus.eu/
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。


---

# 碳奈米管量子位元的 Ramsey 相干只維持 228 奈秒，多少可以歸因於能量弛豫？

The carbon nanotube gatemon qubit

學門：X05, P07, M06
機構：巴黎理工學院聯盟（IP Paris）／École polytechnique
關係：H. Riechert、S. Annabi 等列 École polytechnique、CNRS 與 IP Paris 的凝態物理實驗室。

狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-06

## 研究問題

碳奈米管量子位元的 Ramsey 相干只維持 228 奈秒，多少可以歸因於能量弛豫？

元件 B 在閘極 −4.2376 V 的弛豫時間為 191 ± 2 ns，Ramsey 相干時間為 228 ± 12 ns。用同一閘極偏壓下量到的能量弛豫時間推算相干上限，再將兩種衰減率相減。這個差量把其他相位擾動合併成有效尺度，後續才可用偏壓依賴與回波試驗辨認電荷雜訊。

## 前沿意義

一維弱連結讓頻率對閘極電壓敏感，同時也提供辨認電荷雜訊的可調控制量。頻率、弛豫與相干必須在同一工作點比較。

## 先備理論

- 超導量子電路
- 密度矩陣
- 誤差傳播

## 形式系統

```text
Tφ=1/Γφ，σφ≈σ_Γ/Γφ²
```

- T₁ 是激發態佔據衰減時間，T₂* 是 Ramsey 包絡時間。
- Γφ 為合併其他來源的有效相位衰減率，f_ij 為能級差除以普朗克常數。

假設：
- 弱驅動近似，忽略功率引起的頻移。
- 當差率接近零時，反演分布會偏斜，應改報界限。

同偏壓代入後約 566 ± 74 ns。光靠能量弛豫的相干上限是 382 ns，實際值更短。

## 核心理論推導

### 1. 用雙光子譜核對能級非等距

```text
2f_drive=f₀₂=f₀₁+f₁₂
```

圖 3a 的雙光子共振比 f₀₁ 低 71 MHz，因此 f₁₂−f₀₁ 為 −142 MHz。 [1](<https://doi.org/10.1038/s41467-025-62283-y>)

成立條件：弱驅動近似，忽略功率引起的頻移。

### 2. 從佔據衰減推相干衰減

```text
ρ₁₁(t)=ρ₁₁(0)e^(−t/T₁)，ρ₀₁(t)∝e^(−t/2T₁)
```

振幅阻尼通道使激發態振幅按存活機率平方根縮小，非對角元因此只承受一半的速率。 [1](<https://doi.org/10.1038/s41467-025-62283-y>)

成立條件：二能級、低溫且弛豫近似無記憶。

### 3. 加入額外相位散布

```text
1/T₂*=1/(2T₁)+Γφ
```

若兩個包絡獨立相乘且均近似指數，取對數後衰減率相加。 [1](<https://doi.org/10.1038/s41467-025-62283-y>)

成立條件：準靜態高斯雜訊可給非指數包絡，此時 Γφ 只具操作性意義。

### 4. 傳遞兩個擬合時間的誤差

```text
σ²_Γ≈(σ₂/T₂*²)²+[σ₁/(2T₁²)]²
```

對兩時間微分，平方後乘各自變異。若同時擬合，需另加交叉共變異項。 [1](<https://doi.org/10.1038/s41467-025-62283-y>)

成立條件：把圖示誤差當獨立的一階標準不確定度。

### 5. 反演有效相位時間

```text
Tφ=1/Γφ，σφ≈σ_Γ/Γφ²
```

同偏壓代入後約 566 ± 74 ns。光靠能量弛豫的相干上限是 382 ns，實際值更短。 [1](<https://doi.org/10.1038/s41467-025-62283-y>)

成立條件：當差率接近零時，反演分布會偏斜，應改報界限。

## 證據與結果

元件 B 在閘極 −4.2376 V 的弛豫時間為 191 ± 2 ns，Ramsey 相干時間為 228 ± 12 ns。 [1](<https://doi.org/10.1038/s41467-025-62283-y>)

證據閱讀範圍：full-text
限制：若雜訊在不同次量測之間緩慢漂移，等效退相干率會隨平均時間改變。

掃描閘極後作者觀察到相干時間與頻率相關，並將電荷雜訊列為限制。全掃描的弛豫和相干最大值分別約 942 和 233 ns。 [1](<https://doi.org/10.1038/s41467-025-62283-y>)

證據閱讀範圍：full-text
限制：兩個最佳值未必發生於同一偏壓，不能任意配對估計純退相干。

## 方法

- 用雙光子譜核對能級非等距
- 加入額外相位散布
- 反演有效相位時間

## 未解問題

- 頻率斜率接近零時，二階電荷耦合能否解釋剩餘 Ramsey 衰減？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-025-62283-y>)
- 在相同積分時間下加入回波，會消除多少偏壓依賴？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-025-62283-y>)

## 重現研究設計：從局部核算到原文檢驗 · 碳奈米管量子位元

輸入：Zenodo 15584225 的圖 3、4 時域資料、偏壓與原分析碼。

1. 下載本題的 check.py 與同目錄所列資料，使用 Python 3 執行。以下為延伸實作設計。
2. 按元件和偏壓配對 T₁ 與 Ramsey 曲線，核對時間單位。
3. 分別擬合指數、伸展指數及準靜態高斯包絡。
4. 保留重複量測順序，聯合重抽兩條曲線估計 Γφ 分布。
5. 將 Γφ 與局部頻率斜率 df/dV 比較，檢查低靈敏度區仍剩多少衰減。

基線：圖 2–4，特別是圖 3b、3d。元件 B 在閘極 −4.2376 V 的弛豫時間為 191 ± 2 ns，Ramsey 相干時間為 228 ± 12 ns。

診斷：
- 保留重複量測順序，聯合重抽兩條曲線估計 Γφ 分布。
- 將 Γφ 與局部頻率斜率 df/dV 比較，檢查低靈敏度區仍剩多少衰減。

交付：
- 碳奈米管量子位元的參數、單位與輸入版本表
- 圖 2–4，特別是圖 3b、3d的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：由圖 3 的同偏壓時間及雙光子頻差核算。誤差採獨立擬合與一階近似。 其餘研究流程尚待執行。
預期用途：由圖 3 的同偏壓時間及雙光子頻差核算。誤差採獨立擬合與一階近似。 程式輸出 有效純退相干時間 565.6 ± 74.4 ns，非簡諧性 -142 MHz。

## 已執行的數值核對

由圖 3 的同偏壓時間及雙光子頻差核算。誤差採獨立擬合與一階近似。 程式輸出 有效純退相干時間 565.6 ± 74.4 ns，非簡諧性 -142 MHz。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-003/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-003/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-025-62283-y>) 先看圖 2–4，特別是圖 3b、3d，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12325722/>) 對照署名、方法與圖說。按元件和偏壓配對 T₁ 與 Ramsey 曲線，核對時間單位。
- [3](<https://doi.org/10.1103/PhysRevLett.115.127001>) 追溯主文的背景文獻「Semiconductor-Nanowire-Based Superconducting Qubit」。
- [4](<https://doi.org/10.1038/s41565-018-0329-2>) 追溯主文的背景文獻「Coherent control of a hybrid superconducting circuit made with graphene-based van der Waals heterostructures」。

## 參考文獻

[1] H Riechert, S Annabi, A Peugeot, H Duprez 等. The carbon nanotube gatemon qubit. 2025. Nature Communications 原始研究. https://doi.org/10.1038/s41467-025-62283-y
DOI: 10.1038/s41467-025-62283-y
查核範圍：查讀期刊全文的研究設計、圖 2–4，特別是圖 3b、3d與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。

[2] H Riechert, S Annabi, A Peugeot, H Duprez 等. 作者與機構署名 · The carbon nanotube gatemon qubit. 2025. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC12325722/
DOI: 10.1038/s41467-025-62283-y
查核範圍：依 XML 作者標記對照機構編號。H. Riechert、S. Annabi 等列 École polytechnique、CNRS 與 IP Paris 的凝態物理實驗室。

[3] T. W. Larsen, K. D. Petersson, F. Kuemmeth, T. S. Jespersen 等. Semiconductor-Nanowire-Based Superconducting Qubit. 2015. Physical Review Letters · 延伸文獻. https://doi.org/10.1103/PhysRevLett.115.127001
DOI: 10.1103/PhysRevLett.115.127001
查核範圍：由主文參考資料第 4 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Joel I-Jan Wang, Daniel Rodan-Legrain, Landry Bretheau, Daniel L. Campbell 等. Coherent control of a hybrid superconducting circuit made with graphene-based van der Waals heterostructures. 2019. Nature Nanotechnology · 延伸文獻. https://doi.org/10.1038/s41565-018-0329-2
DOI: 10.1038/s41565-018-0329-2
查核範圍：由主文參考資料第 10 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[5] . 碳奈米管量子位元資料與重繪程式. 頁面未標年份. 論文所列公開入口. https://doi.org/10.5281/zenodo.15584225
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。


---

# 為何只在 750 kHz 設計的彈性波導，能在更寬頻帶維持八字形路徑？

Graded phononic metamaterials based on scalable microfabrication and design

學門：P03, P01, X01
機構：巴黎理工學院聯盟（IP Paris）／École polytechnique
關係：Vignesh Kannan 署名 École polytechnique、CNRS 與 IP Paris 的固體力學實驗室。

狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-06

## 研究問題

為何只在 750 kHz 設計的彈性波導，能在更寬頻帶維持八字形路徑？

作者以漸變矽樑晶格實作彈性波導。圖 2 的兩個模組化設計分別有 192×192 與 256×256 個單元。射線沿群速度前進。只要不同頻率下的等頻曲線保持相似形狀，它們的法向就可能近似一致。波長和到達時間可以改變，能量路徑仍可能相近。

## 前沿意義

把局部色散設計延伸到數萬個單元，需要控制模組交界反射、色散分支切換與有限波束擴散。中心線看似正確仍不足以確定導引效率。

## 先備理論

- Bloch色散
- 幾何光學
- 有限元素法

## 形式系統

```text
B_oct=log₂(800/250)，B_rel=(800−250)/525
```

- ω_b(k,θ) 是局部晶格第 b 支角頻率，θ 描述隨位置改變的單元幾何。
- k 是波向量，r 為波包中心，v_g 為群速度。

假設：
- 單元幾何在數個晶格間距內變化緩慢。
- 這裡使用可見導引的報告區間。若採功率衰減門檻，頻帶需重新界定。

頻寬為 550 kHz，約 1.68 倍頻程。以兩端算術中點 525 kHz 為分母，相對頻寬約 105%。

## 核心理論推導

### 1. 建立局部色散

```text
det[K(k,θ)−ω²M(k,θ)]=0
```

對凍結幾何的週期單元施加 Bloch 邊界，可把大區域的波動問題縮成局部本徵值表。 [1](<https://doi.org/10.1038/s41467-026-69888-x>)

成立條件：單元幾何在數個晶格間距內變化緩慢。

### 2. 從等頻曲線讀方向

```text
v_g=∇_kω_b，v_g·dk=0
```

沿等頻曲線移動時 dω=0，所以能量傳輸方向垂直於曲線切線。 [1](<https://doi.org/10.1038/s41467-026-69888-x>)

成立條件：局部單一可微分支、弱損耗。

### 3. 推導射線彎曲

```text
dr/dt=∂ω_b/∂k，dk/dt=−(∂ω_b/∂θ)∇θ
```

空間漸變使波向量沿路調整。靜態結構中代回全導數可得 dω/dt=0。 [1](<https://doi.org/10.1038/s41467-026-69888-x>)

成立條件：射線近似，忽略模式轉換及強反射。

### 4. 檢驗跨頻方向穩定性

```text
k₂(s)=a k₁(s) ⇒ ∂sk₂=a∂sk₁
```

若兩條等頻輪廓只相差正的比例常數，對應切線和法向方向一致。需沿整條路徑檢查近似程度。 [1](<https://doi.org/10.1038/s41467-026-69888-x>)

成立條件：各位置須能匹配同一傳播分支，幾何相似本身不保證相同耦入。

### 5. 量化寬頻的兩種尺度

```text
B_oct=log₂(800/250)，B_rel=(800−250)/525
```

頻寬為 550 kHz，約 1.68 倍頻程。以兩端算術中點 525 kHz 為分母，相對頻寬約 105%。 [1](<https://doi.org/10.1038/s41467-026-69888-x>)

成立條件：這裡使用可見導引的報告區間。若採功率衰減門檻，頻帶需重新界定。

## 證據與結果

作者以漸變矽樑晶格實作彈性波導。圖 2 的兩個模組化設計分別有 192×192 與 256×256 個單元。 [1](<https://doi.org/10.1038/s41467-026-69888-x>)

證據閱讀範圍：full-text
限制：模組拼接能擴大設計尺寸，實際傳輸損失仍需量測。

設計頻率為 750 kHz，實驗與模擬在約 250–800 kHz 都見導引。較高頻率出現不同響應。 [1](<https://doi.org/10.1038/s41467-026-69888-x>)

證據閱讀範圍：full-text
限制：作者以近似自相似的等頻輪廓提出解釋。頻帶內每個位置的相位和振幅仍可能不同。

## 方法

- 建立局部色散
- 推導射線彎曲
- 量化寬頻的兩種尺度

## 未解問題

- 等頻曲線法向偏差累積到多少會使八字交叉點的能量轉入另一支？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-026-69888-x>)
- 若最佳化目標同時限制到達時間展寬，原本的寬頻範圍會縮小多少？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-026-69888-x>)

## 重現研究設計：從局部核算到原文檢驗 · 漸變聲子晶格

輸入：ETH Zürich 典藏 10.3929/ethz-c-000785222 的設計程式與干涉位移場。

1. 下載本題的 check.py 與同目錄所列資料，使用 Python 3 執行。以下為延伸實作設計。
2. 掃描各模組單元的等頻輪廓，用連續本徵向量追蹤分支。
3. 從共同入射方向積分射線，再以完整有限元素場比對能量脊線。
4. 按頻率計算路徑內能量比例、洩漏及到達時間。
5. 把模組交界幾何小幅擾動，找出最先失去導引的頻率。

基線：圖 1–4 與補充資料第 5 節。作者以漸變矽樑晶格實作彈性波導。圖 2 的兩個模組化設計分別有 192×192 與 256×256 個單元。

診斷：
- 按頻率計算路徑內能量比例、洩漏及到達時間。
- 把模組交界幾何小幅擾動，找出最先失去導引的頻率。

交付：
- 漸變聲子晶格的參數、單位與輸入版本表
- 圖 1–4 與補充資料第 5 節的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：依圖 2 的模組規模與文中導引頻率上下限，核對單元數和兩種頻寬定義。 其餘研究流程尚待執行。
預期用途：依圖 2 的模組規模與文中導引頻率上下限，核對單元數和兩種頻寬定義。 程式輸出 兩設計分別有 36864、65536 個單元，頻寬 550 kHz，跨 1.678 倍頻程，以頻帶中點計相對寬度 104.76%。

## 已執行的數值核對

依圖 2 的模組規模與文中導引頻率上下限，核對單元數和兩種頻寬定義。 程式輸出 兩設計分別有 36864、65536 個單元，頻寬 550 kHz，跨 1.678 倍頻程，以頻帶中點計相對寬度 104.76%。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-004/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-004/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-026-69888-x>) 先看圖 1–4 與補充資料第 5 節，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13057018/>) 對照署名、方法與圖說。掃描各模組單元的等頻輪廓，用連續本徵向量追蹤分支。
- [3](<https://doi.org/10.1016/j.eml.2023.102091>) 追溯主文的背景文獻「Conformally graded metamaterials for elastic wave guidance」。
- [4](<https://doi.org/10.1016/j.jmps.2022.105049>) 追溯主文的背景文獻「Ray theory for elastic wave propagation in graded metamaterials」。

## 參考文獻

[1] Charles Dorn, Vignesh Kannan, Ute Drechsler, Dennis M. Kochmann. Graded phononic metamaterials based on scalable microfabrication and design. 2026. Nature Communications 原始研究. https://doi.org/10.1038/s41467-026-69888-x
DOI: 10.1038/s41467-026-69888-x
查核範圍：查讀期刊全文的研究設計、圖 1–4 與補充資料第 5 節與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。

[2] Charles Dorn, Vignesh Kannan, Ute Drechsler, Dennis M. Kochmann. 作者與機構署名 · Graded phononic metamaterials based on scalable microfabrication and design. 2026. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC13057018/
DOI: 10.1038/s41467-026-69888-x
查核範圍：依 XML 作者標記對照機構編號。Vignesh Kannan 署名 École polytechnique、CNRS 與 IP Paris 的固體力學實驗室。

[3] Charles Dorn, Dennis M. Kochmann. Conformally graded metamaterials for elastic wave guidance. 2023. Extreme Mechanics Letters · 延伸文獻. https://doi.org/10.1016/j.eml.2023.102091
DOI: 10.1016/j.eml.2023.102091
查核範圍：由主文參考資料第 18 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Charles Dorn, Dennis M. Kochmann. Ray theory for elastic wave propagation in graded metamaterials. 2022. Journal of the Mechanics and Physics of Solids · 延伸文獻. https://doi.org/10.1016/j.jmps.2022.105049
DOI: 10.1016/j.jmps.2022.105049
查核範圍：由主文參考資料第 26 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[5] . ETH Zürich 漸變晶格設計、實測與分析程式. 頁面未標年份. 論文所列公開入口. https://doi.org/10.3929/ethz-c-000785222
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。


---

# 泰坦南極雲頂四年下降百餘公里，能把這個速度解讀成冰晶沉降速度嗎？

Origin, evolution, and fate of Titan’s polar clouds

學門：E06, E03, C03
機構：巴黎理工學院聯盟（IP Paris）／École polytechnique
關係：Bruno de Batz de Trenquelléon、Sébastien Lebonnois 等列 LMD/IPSL，包含 École polytechnique、IP Paris 等合作單位。

狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-06

## 研究問題

泰坦南極雲頂四年下降百餘公里，能把這個速度解讀成冰晶沉降速度嗎？

作者的泰坦行星氣候模式在南極早期得到約 130–336 km 的高層雲，分為高處苯冰、中層混合冰和低處以氰化氫冰為主的區段。雲頂追蹤的是凝結或光學可見條件的邊界。當平流層上部升溫、下部繼續冷卻，不同高度的冰可以先後蒸發與生成，雲頂便會移動。追蹤同一顆粒還需垂直風與沉降資料。

## 前沿意義

卡西尼只在部分季節與緯度取樣。把同一機制投影到下一次北極成雲，能用新觀測檢驗跨半球對稱與微物理假設。

## 先備理論

- 相平衡
- 大氣環流
- 輻射傳輸

## 形式系統

```text
v_down,1=50×12/19，v_down,2=65×12/26 km/地球年
```

- p_i 為第 i 種氣體分壓，p_sat 為其冰面飽和蒸氣壓，L_i 為莫耳昇華熱。
- z_c 是選定凝結邊界，R 為氣體常數，w 是背景垂直風。

假設：
- 忽略成核障礙，實際雲需有足夠顆粒和光學厚度。
- 以報告月份作端點，這是幾何邊界的區間平均。

兩段約 31.6 和 30.0 km/地球年。數字接近，仍可能由不同冰層及環流條件造成。

## 核心理論推導

### 1. 定義凝結的熱力條件

```text
F_i(z,t)=ln[p_i/p_sat,i(T)]
```

在局部平衡近似下，F_i 過零是候選冰層邊界。不同物種有不同飽和曲線。 [1](<https://doi.org/10.1038/s41467-025-66955-7>)

成立條件：忽略成核障礙，實際雲需有足夠顆粒和光學厚度。

### 2. 比較冷卻與輸送

```text
∂tF_i=∂t ln p_i−L_i ∂tT/(RT²)
```

克勞修斯–克拉佩龍近似給出飽和蒸氣壓對溫度的靈敏度。降溫和氣體富集都能推高飽和比。 [1](<https://doi.org/10.1038/s41467-025-66955-7>)

成立條件：蒸氣近似理想氣體，局部 L_i 變化小。

### 3. 對凝結面做隱函數微分

```text
dz_c/dt=−(∂tF_i)/(∂zF_i)
```

沿 F_i=0 的邊界全微分為零。即便粒子沒有相同垂直速度，溫度場改變也會移動此邊界。 [1](<https://doi.org/10.1038/s41467-025-66955-7>)

成立條件：追蹤同一物種的連續根，垂直梯度非零。

### 4. 與粒子軌跡比較

```text
dz_particle/dt=w−v_settle
```

粒子的運動由垂直氣流和相對沉降決定。雲頂資料本身缺少分離兩者的資訊。 [1](<https://doi.org/10.1038/s41467-025-66955-7>)

成立條件：以向上為正，忽略隨機湍流擴散。

### 5. 分段重算雲頂變化

```text
v_down,1=50×12/19，v_down,2=65×12/26 km/地球年
```

兩段約 31.6 和 30.0 km/地球年。數字接近，仍可能由不同冰層及環流條件造成。 [1](<https://doi.org/10.1038/s41467-025-66955-7>)

成立條件：以報告月份作端點，這是幾何邊界的區間平均。

## 證據與結果

作者的泰坦行星氣候模式在南極早期得到約 130–336 km 的高層雲，分為高處苯冰、中層混合冰和低處以氰化氫冰為主的區段。 [1](<https://doi.org/10.1038/s41467-025-66955-7>)

證據閱讀範圍：full-text
限制：幾何分層源於模式。個別飛掠量測的輻射貢獻跨越一段高度。

模式雲頂從 2013 年 7 月的 275 km 降至 2015 年 2 月的 225 km，再到 2017 年 4 月的 160 km。作者預測北極新雲約在 2027 年底形成。 [1](<https://doi.org/10.1038/s41467-025-66955-7>)

證據閱讀範圍：full-text
限制：預測時點受極渦環流、化學豐度與溫度剖面影響，需待新觀測檢驗。

## 方法

- 定義凝結的熱力條件
- 對凝結面做隱函數微分
- 分段重算雲頂變化

## 未解問題

- 若不同波段得到的雲頂下降率有系統差異，能否分辨粒徑演變與凝結面移動？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-025-66955-7>)
- 將冬季冷層的模式高度偏差納入後，北極新雲的預測時點會改變多少？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-025-66955-7>)

## 重現研究設計：從局部核算到原文檢驗 · 泰坦極地雲

輸入：IPSL 的 Titan PCM 模擬場、公開模式程式和圖 2 對應卡西尼飛掠的時間及緯度。

1. 下載本題的 check.py 與同目錄所列資料，使用 Python 3 執行。以下為延伸實作設計。
2. 固定經度平均方式與太陽黃經，分物種讀取冰質量混合比。
3. 比較飽和面、冰含量門檻及 5 μm 光學厚度界定的雲頂。
4. 把模式剖面限制到各次飛掠的觀測幾何，對照可見緯度邊界。
5. 改變成核及溫度假設，列出預測北極成雲月份的變動。

基線：圖 1–2 及其分層、季節演化說明。作者的泰坦行星氣候模式在南極早期得到約 130–336 km 的高層雲，分為高處苯冰、中層混合冰和低處以氰化氫冰為主的區段。

診斷：
- 把模式剖面限制到各次飛掠的觀測幾何，對照可見緯度邊界。
- 改變成核及溫度假設，列出預測北極成雲月份的變動。

交付：
- 泰坦極地雲的參數、單位與輸入版本表
- 圖 1–2 及其分層、季節演化說明的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：從模式公開的分層界線及三個月份的雲頂高度，重算層厚與分段下降率。 其餘研究流程尚待執行。
預期用途：從模式公開的分層界線及三個月份的雲頂高度，重算層厚與分段下降率。 程式輸出 初期層厚 [21, 165, 20] km，兩段雲頂下降率 31.58、30.00 km/地球年。

## 已執行的數值核對

從模式公開的分層界線及三個月份的雲頂高度，重算層厚與分段下降率。 程式輸出 初期層厚 [21, 165, 20] km，兩段雲頂下降率 31.58、30.00 km/地球年。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-005/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-005/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-025-66955-7>) 先看圖 1–2 及其分層、季節演化說明，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12783715/>) 對照署名、方法與圖說。固定經度平均方式與太陽黃經，分物種讀取冰質量混合比。
- [3](<https://doi.org/10.1126/science.1128245>) 追溯主文的背景文獻「Evidence for a Polar Ethane Cloud on Titan」。
- [4](<https://doi.org/10.1029/2018GL081401>) 追溯主文的背景文獻「Seasonal Evolution of Titan's Stratosphere During the Cassini Mission」。

## 參考文獻

[1] Bruno de Batz de Trenquelléon, Pascal Rannou, Sébastien Lebonnois, Sandrine Vinatier. Origin, evolution, and fate of Titan’s polar clouds. 2025. Nature Communications 原始研究. https://doi.org/10.1038/s41467-025-66955-7
DOI: 10.1038/s41467-025-66955-7
查核範圍：查讀期刊全文的研究設計、圖 1–2 及其分層、季節演化說明與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。

[2] Bruno de Batz de Trenquelléon, Pascal Rannou, Sébastien Lebonnois, Sandrine Vinatier. 作者與機構署名 · Origin, evolution, and fate of Titan’s polar clouds. 2025. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC12783715/
DOI: 10.1038/s41467-025-66955-7
查核範圍：依 XML 作者標記對照機構編號。Bruno de Batz de Trenquelléon、Sébastien Lebonnois 等列 LMD/IPSL，包含 École polytechnique、IP Paris 等合作單位。

[3] C. A. Griffith, P. Penteado, P. Rannou, R. Brown 等. Evidence for a Polar Ethane Cloud on Titan. 2006. Science · 延伸文獻. https://doi.org/10.1126/science.1128245
DOI: 10.1126/science.1128245
查核範圍：由主文參考資料第 9 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] N. A. Teanby, M. Sylvestre, J. Sharkey, C. A. Nixon 等. Seasonal Evolution of Titan's Stratosphere During the Cassini Mission. 2019. Geophysical Research Letters · 延伸文獻. https://doi.org/10.1029/2018GL081401
DOI: 10.1029/2018GL081401
查核範圍：由主文參考資料第 21 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[5] . IPSL 的 Titan PCM 模擬場. 頁面未標年份. 論文所列公開入口. https://doi.org/10.14768/85b9e037-57a2-46b5-945b-23a02e32aca2
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。

[6] . Titan PCM 模型程式. 頁面未標年份. 論文所列公開入口. https://svn.lmd.jussieu.fr/Planeto/trunk/LMDZ.TITAN/
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。


---

# 光腔把鉺離子的衰減加快 95 倍，為什麼仍要實測核自旋讀出錯誤？

Cavity-enhanced optical readout and control of nuclear spin qubits

學門：X05, P03, M06
機構：慕尼黑工業大學（TUM）
關係：Alexander Ulanowski、Johannes Früh 等署名 TUM 物理系與慕尼黑量子科技中心。
機構 ni2026-083：Alexander Ulanowski、Johannes Früh 等署名 TUM 物理系與慕尼黑量子科技中心。 [1](<https://doi.org/10.1038/s41467-026-77060-8>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13526025/>)
狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-06

## 研究問題

光腔把鉺離子的衰減加快 95 倍，為什麼仍要實測核自旋讀出錯誤？

低溫晶體中的單個 ¹⁶⁷Er 離子與腔模耦合後，光學激發態壽命由體材料的 11.4 ms 縮至約 0.12 ms。壽命決定一次激發後的等待尺度。判斷核自旋要看亮態與暗態光子數分布重疊多少，還要計入製備不純、收光損失和讀出期間的翻轉。

## 前沿意義

同一量子記憶元件要能長時間儲存，也要能快速讀取。分辨光學壽命、核自旋相干時間及分類錯誤，才能決定下一步要改善哪個環節。

## 先備理論

- 光腔量子電動力學
- 光子計數
- 統計決策

## 形式系統

```text
F(h)=min{P(K≥h∣B),P(K<h∣D)}
```

- Γ₀ 與 Γc 為體材料與腔內總衰減率，τ 是指數壽命。
- K 是一輪偵測總數，B、D 分別代表核自旋投影 −7/2、−5/2 的亮、暗類別。

假設：
- 以單一有效指數描述激發態衰減。
- 兩類標記依製備程序指定，保留製備失誤對整體結果的影響。

門檻升高會減少假亮，卻增加漏亮。依正文較小成功率的定義，逐一比較整數 h 並於留出序列驗證。

## 核心理論推導

### 1. 由存活機率求速率比

```text
p(t)=exp(−Γt)，Γc/Γ₀=τ₀/τc=95
```

對 dp/dt=−Γp 積分，令 p=e⁻¹ 讀出 τ。兩個數字需用相同時間單位。 [1](<https://doi.org/10.1038/s41467-026-77060-8>)

成立條件：以單一有效指數描述激發態衰減。

### 2. 估算腔增加的通道

```text
β增=(Γc−Γ₀)/Γc=1−1/95
```

把原來所有通道的速率扣除，約 98.95% 歸於新增衰減。還要乘逃逸與收集效率才能估計可用訊號。 [1](<https://doi.org/10.1038/s41467-026-77060-8>)

成立條件：原通道速率維持不變，增量全歸腔耦合。

### 3. 把暗計數換成事件數

```text
λ=43.9 s⁻¹ × ΣⱼΔtⱼ
```

累加各次開窗時間才得到期望背景。平均一筆暗計數需累積開窗約 22.78 ms。 [1](<https://doi.org/10.1038/s41467-026-77060-8>)

成立條件：暗計數平穩，另有殘餘螢光時需額外建模。

### 4. 推導純背景誤判率

```text
P(K≥5∣D)=1−exp(−λ) Σᵢ₌₀⁴ λⁱ/i!
```

把零至四筆的 Poisson 機率由一扣除，可作為純儀器背景基準。若尾端過厚，可改用含自旋跳轉的隱藏狀態模型。 [1](<https://doi.org/10.1038/s41467-026-77060-8>)

成立條件：只在暗態沒有其他光源且計數獨立時成立。

### 5. 由兩張直方圖選門檻

```text
F(h)=min{P(K≥h∣B),P(K<h∣D)}
```

門檻升高會減少假亮，卻增加漏亮。依正文較小成功率的定義，逐一比較整數 h 並於留出序列驗證。 [1](<https://doi.org/10.1038/s41467-026-77060-8>)

成立條件：兩類標記依製備程序指定，保留製備失誤對整體結果的影響。

## 證據與結果

低溫晶體中的單個 ¹⁶⁷Er 離子與腔模耦合後，光學激發態壽命由體材料的 11.4 ms 縮至約 0.12 ms。 [1](<https://doi.org/10.1038/s41467-026-77060-8>)

證據閱讀範圍：full-text
限制：總衰減率比無法單獨決定偵測器收到多少保自旋光子。

每序列用 110 個激發脈衝，至少 5 筆計數判為亮態。作者報告讀出保真度約 91±2%，另用動態解耦使核自旋相干超過 0.2 s。 [1](<https://doi.org/10.1038/s41467-026-77060-8>)

證據閱讀範圍：full-text
限制：製備誤差未扣除。比較圖說與正文時須分列兩態成功率、平均值和較小值。

## 方法

- 由存活機率求速率比
- 把暗計數換成事件數
- 由兩張直方圖選門檻

## 未解問題

- 在固定總量測時間下，依即時計數提早停止可否提高較差類別的成功率？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-026-77060-8>)
- 若腔共振漂移與翻轉同時存在，加入獨立共振紀錄能否分離兩種誤差？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-026-77060-8>)

## 重現研究設計：從局部核算到原文檢驗 · 鉺核自旋讀出

輸入：mediaTUM 的衰減曲線與兩種製備序列計數，另需開窗時間與背景紀錄。

1. 下載本題的 check.py 與同目錄所列資料，使用 Python 3 執行。以下為延伸實作設計。
2. 先擬合含背景與儀器響應的衰減曲線，對照壽命。
3. 依製備標記建立兩張經驗分布，逐門檻輸出混淆矩陣。
4. 分開報告平均及較差類別成功率，按量測時段重抽樣。
5. 比較純 Poisson 和可翻轉兩態模型對留出長序列尾端的預測。

基線：圖 2–4 的壽命、計數分布及核自旋操控。低溫晶體中的單個 ¹⁶⁷Er 離子與腔模耦合後，光學激發態壽命由體材料的 11.4 ms 縮至約 0.12 ms。

診斷：
- 分開報告平均及較差類別成功率，按量測時段重抽樣。
- 比較純 Poisson 和可翻轉兩態模型對留出長序列尾端的預測。

交付：
- 鉺核自旋讀出的參數、單位與輸入版本表
- 圖 2–4 的壽命、計數分布及核自旋操控的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：以公開壽命及暗計數率換算速率比、條件式新增占比與一筆背景的平均開窗時間。未重擬讀出保真度。 其餘研究流程尚待執行。
預期用途：以公開壽命及暗計數率換算速率比、條件式新增占比與一筆背景的平均開窗時間。未重擬讀出保真度。 程式輸出 總衰減率比 95.0，假設其餘通道不變時新增占比 98.95%，平均一筆暗計數需開窗 22.78 ms。

## 已執行的數值核對

以公開壽命及暗計數率換算速率比、條件式新增占比與一筆背景的平均開窗時間。未重擬讀出保真度。 程式輸出 總衰減率比 95.0，假設其餘通道不變時新增占比 98.95%，平均一筆暗計數需開窗 22.78 ms。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-006/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-006/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-026-77060-8>) 先看圖 2–4 的壽命、計數分布及核自旋操控，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13526025/>) 對照署名、方法與圖說。先擬合含背景與儀器響應的衰減曲線，對照壽命。
- [3](<https://doi.org/10.1038/s41586-024-07252-z>) 追溯主文的背景文獻「Entanglement of nanophotonic quantum memory nodes in a telecom network」。
- [4](<https://doi.org/10.1126/sciadv.abj9786>) 追溯主文的背景文獻「Twenty-three–millisecond electron spin coherence of erbium ions in a natural-abundance crystal」。

## 參考文獻

[1] Alexander Ulanowski, Johannes Früh, Fabian Salamon, Adrian Holzäpfel 等. Cavity-enhanced optical readout and control of nuclear spin qubits. 2026. Nature Communications 原始研究. https://doi.org/10.1038/s41467-026-77060-8
DOI: 10.1038/s41467-026-77060-8
查核範圍：查讀期刊全文的研究設計、圖 2–4 的壽命、計數分布及核自旋操控與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。

[2] Alexander Ulanowski, Johannes Früh, Fabian Salamon, Adrian Holzäpfel 等. 作者與機構署名 · Cavity-enhanced optical readout and control of nuclear spin qubits. 2026. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC13526025/
DOI: 10.1038/s41467-026-77060-8
查核範圍：依 XML 作者標記對照機構編號。Alexander Ulanowski、Johannes Früh 等署名 TUM 物理系與慕尼黑量子科技中心。

[3] C. M. Knaut, A. Suleymanzade, Y.-C. Wei, D. R. Assumpcao 等. Entanglement of nanophotonic quantum memory nodes in a telecom network. 2024. Nature · 延伸文獻. https://doi.org/10.1038/s41586-024-07252-z
DOI: 10.1038/s41586-024-07252-z
查核範圍：由主文參考資料第 4 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Marianne Le Dantec, Miloš Rančić, Sen Lin, Eric Billaud 等. Twenty-three–millisecond electron spin coherence of erbium ions in a natural-abundance crystal. 2021. Science Advances · 延伸文獻. https://doi.org/10.1126/sciadv.abj9786
DOI: 10.1126/sciadv.abj9786
查核範圍：由主文參考資料第 42 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[5] . mediaTUM 鉺核自旋量測資料. 頁面未標年份. 論文所列公開入口. https://doi.org/10.14459/2026mp1851784
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。


---

# 氮化硼奈米管的相干時間延長三百倍，應該拿哪兩個時間相比？

Quantum sensing with spin defects in boron nitride nanotubes

學門：P07, X05, M06
機構：慕尼黑工業大學（TUM）
關係：Roberto Rizzato、Andrea Alberdi Hidalgo 等署名 TUM 自然科學學院化學系。
機構 ni2026-083：Roberto Rizzato、Andrea Alberdi Hidalgo 等署名 TUM 自然科學學院化學系。 [1](<https://doi.org/10.1038/s41467-025-67538-2>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12722255/>)
狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-06

## 研究問題

氮化硼奈米管的相干時間延長三百倍，應該拿哪兩個時間相比？

作者量測取向分散的氮化硼奈米管自旋缺陷群。CPMG 脈衝由 1 增到 1024 個，表列相干時間從 45 ns 增至 11871 ns。要先說明操控序列與分母。表 1 的 CPMG 首末時間比約 264。改用自旋鎖定的約 16 μs 和約 50 ns 的短時間尺度，才會得到約 320。

## 前沿意義

隨脈衝數成長的指數可約束環境雜訊，但高脈衝數資料的擬合限制可能改變斜率。保留逐列資料才能檢驗這項敏感度。

## 先備理論

- 自旋回波
- 雜訊頻譜
- 對數迴歸

## 形式系統

```text
χ≈KTτ²≈KT³/(4N²)，χ(T₂)=1 ⇒ T₂∝N^(2/3)
```

- δω 是隨時間漂移的角頻率，y 在每個理想 π 脈衝後變號。
- N 為脈衝數，T 是自由演化總時間，T₂ 是指定序列下包絡降至 e⁻¹ 的時間。

假設：
- 脈衝瞬時且旋轉準確，忽略有限寬度。
- 窄帶近似、慢浴且 K 固定，忽略脈衝誤差及其他鬆弛通道。

令 χ=−ln W。在濾波主要取樣 Lorentz 頻譜高頻尾端時，雜訊強度隨特徵頻率平方反比，故與 τ² 成正比。與 0.79 的落差提供比較其他頻譜的動機。

## 核心理論推導

### 1. 由切換函數消去靜態偏頻

```text
φ=∫₀ᵀ y(t)δω(t)dt
```

若偏頻常數且正負段等長，積分為零。快變雜訊仍會留下相位。 [1](<https://doi.org/10.1038/s41467-025-67538-2>)

成立條件：脈衝瞬時且旋轉準確，忽略有限寬度。

### 2. 連到可見對比

```text
W=⟨exp(iφ)⟩=exp(−Var φ/2)
```

對零均值高斯相位取特徵函數。Var φ 為頻率自相關乘兩個切換函數的雙重時間積分，因此改變間距會選取不同頻帶。 [1](<https://doi.org/10.1038/s41467-025-67538-2>)

成立條件：高斯假設需以高階統計或不同序列交叉檢驗。

### 3. 從包絡定義每列時間

```text
T=2Nτ，W≈exp[−(T/T₂)ᶜ]
```

首尾各等待 τ，中間間隔 2τ。對每個 N 掃描 τ，扣除基線並擬合對比。固定 c 可穩定稀疏尾端，也會限制 T₂ 的可調範圍。 [1](<https://doi.org/10.1038/s41467-025-67538-2>)

成立條件：伸展指數僅作經驗包絡，訊號已正規化。

### 4. 重擬成長指數

```text
x=ln N，z=ln(T₂/ns)，s=Σ(x−x̄)(z−z̄)/Σ(x−x̄)²
```

對 z=a+sx 最小化平方殘差並消去截距。對全部 11 列與前 8 列分別估計，觀察受限長時間資料的影響。 [1](<https://doi.org/10.1038/s41467-025-67538-2>)

成立條件：教學重擬各列等權，未使用相關誤差或原始曲線。

### 5. 檢驗慢雜訊近似

```text
χ≈KTτ²≈KT³/(4N²)，χ(T₂)=1 ⇒ T₂∝N^(2/3)
```

令 χ=−ln W。在濾波主要取樣 Lorentz 頻譜高頻尾端時，雜訊強度隨特徵頻率平方反比，故與 τ² 成正比。與 0.79 的落差提供比較其他頻譜的動機。 [1](<https://doi.org/10.1038/s41467-025-67538-2>)

成立條件：窄帶近似、慢浴且 K 固定，忽略脈衝誤差及其他鬆弛通道。

## 證據與結果

作者量測取向分散的氮化硼奈米管自旋缺陷群。CPMG 脈衝由 1 增到 1024 個，表列相干時間從 45 ns 增至 11871 ns。 [1](<https://doi.org/10.1038/s41467-025-67538-2>)

證據閱讀範圍：full-text
限制：群體訊號混合多種環境，單一缺陷的相干分布仍待量測。

作者報告冪律指數約 0.79。表末三列固定衰減伸展指數為 2.4，最後一列衰減擬合 R² 約 0.723。 [1](<https://doi.org/10.1038/s41467-025-67538-2>)

證據閱讀範圍：full-text
限制：衰減曲線的 R² 與跨列冪律擬合的 R² 衡量不同誤差。指數本身無法唯一識別雜訊浴。

## 方法

- 由切換函數消去靜態偏頻
- 從包絡定義每列時間
- 檢驗慢雜訊近似

## 未解問題

- 把有限脈衝寬度加入濾波函數後，指數與 2/3 的差距還有多大？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-025-67538-2>)
- 同一根奈米管上逐缺陷量測，能否用環境異質性解釋伸展指數？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-025-67538-2>)

## 重現研究設計：從局部核算到原文檢驗 · 奈米管相干時間

輸入：附表 1 擷取值及 Zenodo 中各脈衝數的時間掃描。

1. 下載本題的 check.py 與同目錄所列資料，使用 Python 3 執行。以下為延伸實作設計。
2. 重畫每列衰減，對照固定及自由 c，保存殘差。
3. 以每列 T₂ 的相對誤差近似對數誤差，與等權斜率比較。
4. 逐點刪除最高 N，檢查指數和信賴區間對擬合範圍的敏感度。
5. 分表報告 CPMG 與旋轉座標中的 T₁ρ，列出各自基準。

基線：圖 3、表 1 與自旋鎖定結果。作者量測取向分散的氮化硼奈米管自旋缺陷群。CPMG 脈衝由 1 增到 1024 個，表列相干時間從 45 ns 增至 11871 ns。

診斷：
- 逐點刪除最高 N，檢查指數和信賴區間對擬合範圍的敏感度。
- 分表報告 CPMG 與旋轉座標中的 T₁ρ，列出各自基準。

交付：
- 奈米管相干時間的參數、單位與輸入版本表
- 圖 3、表 1 與自旋鎖定結果的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：讀取原文表 1 的 11 列，實際重擬兩組等權對數斜率並核算時間比。未重擬原始回波。 其餘研究流程尚待執行。
預期用途：讀取原文表 1 的 11 列，實際重擬兩組等權對數斜率並核算時間比。未重擬原始回波。 程式輸出 全表對數斜率 0.7971，僅伸展指數自由擬合 8 列為 0.7838，首末時間比 263.80。

## 已執行的數值核對

讀取原文表 1 的 11 列，實際重擬兩組等權對數斜率並核算時間比。未重擬原始回波。 程式輸出 全表對數斜率 0.7971，僅伸展指數自由擬合 8 列為 0.7838，首末時間比 263.80。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-007/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-007/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-025-67538-2>) 先看圖 3、表 1 與自旋鎖定結果，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12722255/>) 對照署名、方法與圖說。重畫每列衰減，對照固定及自由 c，保存殘差。
- [3](<https://doi.org/10.1038/s41467-022-28169-z>) 追溯主文的背景文獻「Room-temperature optically detected magnetic resonance of single defects in hexagonal boron nitride」。
- [4](<https://doi.org/10.1038/s41563-024-01887-z>) 追溯主文的背景文獻「A quantum coherent spin in hexagonal boron nitride at ambient conditions」。

## 參考文獻

[1] Roberto Rizzato, Andrea Alberdi Hidalgo, Linyan Nie, Elena Blundo 等. Quantum sensing with spin defects in boron nitride nanotubes. 2025. Nature Communications 原始研究. https://doi.org/10.1038/s41467-025-67538-2
DOI: 10.1038/s41467-025-67538-2
查核範圍：查讀期刊全文的研究設計、圖 3、表 1 與自旋鎖定結果與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。

[2] Roberto Rizzato, Andrea Alberdi Hidalgo, Linyan Nie, Elena Blundo 等. 作者與機構署名 · Quantum sensing with spin defects in boron nitride nanotubes. 2025. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC12722255/
DOI: 10.1038/s41467-025-67538-2
查核範圍：依 XML 作者標記對照機構編號。Roberto Rizzato、Andrea Alberdi Hidalgo 等署名 TUM 自然科學學院化學系。

[3] Hannah L. Stern, Qiushi Gu, John Jarman, Simone Eizagirre Barker 等. Room-temperature optically detected magnetic resonance of single defects in hexagonal boron nitride. 2022. Nature Communications · 延伸文獻. https://doi.org/10.1038/s41467-022-28169-z
DOI: 10.1038/s41467-022-28169-z
查核範圍：由主文參考資料第 41 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Hannah L. Stern, Carmem M. Gilardoni, Qiushi Gu, Simone Eizagirre Barker 等. A quantum coherent spin in hexagonal boron nitride at ambient conditions. 2024. Nature Materials · 延伸文獻. https://doi.org/10.1038/s41563-024-01887-z
DOI: 10.1038/s41563-024-01887-z
查核範圍：由主文參考資料第 42 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[5] . 氮化硼奈米管自旋實驗 Source Data. 頁面未標年份. 論文所列公開入口. https://doi.org/10.5281/zenodo.17700056
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。


---

# 兩顆不同量子點完成傳態時，為什麼要把保真度和每秒成功次數一起讀？

Quantum teleportation with dissimilar quantum dots over a hybrid quantum network

學門：X05, P03, M06
機構：慕尼黑工業大學（TUM）
關係：Lukas Hanschke 署名 TUM 計算、資訊與科技學院。混合網路實驗由跨校團隊在羅馬進行。
機構 ni2026-083：Lukas Hanschke 署名 TUM 計算、資訊與科技學院。混合網路實驗由跨校團隊在羅馬進行。 [1](<https://doi.org/10.1038/s41467-025-65911-9>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12624018/>)
狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-06

## 研究問題

兩顆不同量子點完成傳態時，為什麼要把保真度和每秒成功次數一起讀？

研究連結不同量子點，通道包含約 270 m 自由空間及光纖。糾纏對相對 Φ⁺ 的保真度約 0.94±0.01，雙光子干涉可見度約 0.57±0.02。縮短符合時間窗能留下較難區分來源的光子對，卻會丟掉許多事件。兩個貝爾結果分支的品質、出現比例與接受率共同決定網路實際能傳多少有用狀態。

## 前沿意義

不同發射器的頻譜與時間波包不完全一致。把條件品質和吞吐量一起列出，才能比較改善光源與收窄時間窗的代價。

## 先備理論

- 偏振量子位元
- 雙光子干涉
- 條件機率

## 形式系統

```text
R接受=ε窗 R篩前，R篩前≈0.1/0.11 Hz
```

- r 是理想純輸入的 Bloch 向量，s 是依貝爾分支修正後的輸出向量。
- p 是接受事件中 Ψ⁻ 所占比例，R 是同一計數層級的事件率。

假設：
- 目標為純態，已套用正確的分支旋轉。
- 11% 和 0.1 Hz 採相同分母、積分時段及符合定義。

同一批候選事件若只改時間窗，反推原速率約 0.91 Hz。逐窗畫出速率與品質的曲線比只選最高保真度更有意義。

## 核心理論推導

### 1. 由密度矩陣得到品質

```text
F=Tr(ρ目標ρ輸出)=(1+r·s)/2
```

將 ρ=(I+r·σ)/2 代入並用 Tr(σᵢσⱼ)=2δᵢⱼ。三個正交軸的偏振統計即可估計內積。 [1](<https://doi.org/10.1038/s41467-025-65911-9>)

成立條件：目標為純態，已套用正確的分支旋轉。

### 2. 導出經典參照

```text
⟨F⟩=∫₀¹[x²+(1−x)²]dx=2/3
```

沿固定軸量測並重送該本徵態。均勻球面使投影機率 x 均勻，兩個結果的機率乘重疊度後相加。此策略達到單份未知純量子位元的經典最優值。 [1](<https://doi.org/10.1038/s41467-025-65911-9>)

成立條件：推導展示可達性。界線採均勻輸入、單份與公平取樣，有限測試集須另查。

### 3. 量出分支差距

```text
Δ±=(F±−2/3)/0.01
```

依 Ψ⁻、Ψ⁺ 次序約為 15.33 和 10.33 個報告誤差單位。兩者可能共享校準偏差。 [1](<https://doi.org/10.1038/s41467-025-65911-9>)

成立條件：以已取整的誤差作尺度，無法直接讀成精確尾端機率。

### 4. 合併已接受事件

```text
F接受=pF₋+(1−p)F₊
```

對分支使用全期望公式。若等權則為 0.795，實際合併需知道各分支事件數及各輸入權重。 [1](<https://doi.org/10.1038/s41467-025-65911-9>)

成立條件：兩個分支比較相同輸入分布，且已修正到同一目標。

### 5. 把時間選擇放回速率

```text
R接受=ε窗 R篩前，R篩前≈0.1/0.11 Hz
```

同一批候選事件若只改時間窗，反推原速率約 0.91 Hz。逐窗畫出速率與品質的曲線比只選最高保真度更有意義。 [1](<https://doi.org/10.1038/s41467-025-65911-9>)

成立條件：11% 和 0.1 Hz 採相同分母、積分時段及符合定義。

## 證據與結果

研究連結不同量子點，通道包含約 270 m 自由空間及光纖。糾纏對相對 Φ⁺ 的保真度約 0.94±0.01，雙光子干涉可見度約 0.57±0.02。 [1](<https://doi.org/10.1038/s41467-025-65911-9>)

證據閱讀範圍：full-text
限制：兩項量分別檢查資源態與光子不可區分性，無法直接相乘得到傳態保真度。

在全光纖基準實驗採 30 ps 符合窗時，Ψ⁻ 和 Ψ⁺ 分支保真度約 0.82±0.01 及 0.77±0.01，保留約 11% 事件，速率約 0.1 Hz。 [1](<https://doi.org/10.1038/s41467-025-65911-9>)

證據閱讀範圍：full-text
限制：分支數值以接受事件為條件，混合通道結果另見圖 4。比較經典界線時須匹配輸入抽樣與成功事件選擇。

## 方法

- 由密度矩陣得到品質
- 量出分支差距
- 把時間選擇放回速率

## 未解問題

- 若固定每秒接受次數，頻率鎖定與時間篩選何者更能改善最差輸入態？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-025-65911-9>)
- 不同輸入偏振的接受機率若不一致，允許相同棄權率的經典基準如何改變？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-025-65911-9>)

## 重現研究設計：從局部核算到原文檢驗 · 量子傳態

輸入：期刊與補充資料的偏振符合統計，逐事件時戳與原始分析碼若缺須向作者索取。

1. 下載本題的 check.py 與同目錄所列資料，使用 Python 3 執行。以下為延伸實作設計。
2. 按輸入、分析軸、貝爾結果分組，先核對 30 ps 接受數。
3. 逐分支進行正定密度矩陣重建，列出各輸入的保真度。
4. 用同一批時戳掃描時間窗，分開報告原始與扣背景結果。
5. 按量測區段重抽樣，檢查兩分支權重、接受率與校準漂移的共變。

基線：圖 2–4 的糾纏、干涉與條件傳態結果。研究連結不同量子點，通道包含約 270 m 自由空間及光纖。糾纏對相對 Φ⁺ 的保真度約 0.94±0.01，雙光子干涉可見度約 0.57±0.02。

診斷：
- 用同一批時戳掃描時間窗，分開報告原始與扣背景結果。
- 按量測區段重抽樣，檢查兩分支權重、接受率與校準漂移的共變。

交付：
- 量子傳態的參數、單位與輸入版本表
- 圖 2–4 的糾纏、干涉與條件傳態結果的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：換算公開保真度相對經典參照的差距及條件式篩前速率。等權平均僅為示例，未重建密度矩陣。 其餘研究流程尚待執行。
預期用途：換算公開保真度相對經典參照的差距及條件式篩前速率。等權平均僅為示例，未重建密度矩陣。 程式輸出 兩分支差距為 15.33、10.33 個報告誤差單位，等權示例 0.795，篩選前約 0.91 Hz。

## 已執行的數值核對

換算公開保真度相對經典參照的差距及條件式篩前速率。等權平均僅為示例，未重建密度矩陣。 程式輸出 兩分支差距為 15.33、10.33 個報告誤差單位，等權示例 0.795，篩選前約 0.91 Hz。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-008/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-008/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-025-65911-9>) 先看圖 2–4 的糾纏、干涉與條件傳態結果，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12624018/>) 對照署名、方法與圖說。按輸入、分析軸、貝爾結果分組，先核對 30 ps 接受數。
- [3](<https://doi.org/10.1038/ncomms3859>) 追溯主文的背景文獻「Quantum teleportation of laser-generated photons with an entangled-light-emitting diode」。
- [4](<https://doi.org/10.1126/sciadv.aau1255>) 追溯主文的背景文獻「All-photonic quantum teleportation using on-demand solid-state quantum emitters」。

## 參考文獻

[1] Alessandro Laneve, Giuseppe Ronco, Mattia Beccaceci, Paolo Barigelli 等. Quantum teleportation with dissimilar quantum dots over a hybrid quantum network. 2025. Nature Communications 原始研究. https://doi.org/10.1038/s41467-025-65911-9
DOI: 10.1038/s41467-025-65911-9
查核範圍：查讀期刊全文的研究設計、圖 2–4 的糾纏、干涉與條件傳態結果與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。

[2] Alessandro Laneve, Giuseppe Ronco, Mattia Beccaceci, Paolo Barigelli 等. 作者與機構署名 · Quantum teleportation with dissimilar quantum dots over a hybrid quantum network. 2025. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC12624018/
DOI: 10.1038/s41467-025-65911-9
查核範圍：依 XML 作者標記對照機構編號。Lukas Hanschke 署名 TUM 計算、資訊與科技學院。混合網路實驗由跨校團隊在羅馬進行。

[3] R. M. Stevenson, J. Nilsson, A. J. Bennett, J. Skiba-Szymanska 等. Quantum teleportation of laser-generated photons with an entangled-light-emitting diode. 2013. Nature Communications · 延伸文獻. https://doi.org/10.1038/ncomms3859
DOI: 10.1038/ncomms3859
查核範圍：由主文參考資料第 30 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Marcus Reindl, Daniel Huber, Christian Schimpf, Saimon F. Covre da Silva 等. All-photonic quantum teleportation using on-demand solid-state quantum emitters. 2018. Science Advances · 延伸文獻. https://doi.org/10.1126/sciadv.aau1255
DOI: 10.1126/sciadv.aau1255
查核範圍：由主文參考資料第 32 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。


---

# 海洋恢復變慢時，為什麼還是很難推算環流跨過臨界點的年份？

Uncertainties too large to predict tipping times of major Earth system components from historical data

學門：E04, M07, M06
機構：慕尼黑工業大學（TUM）
關係：Maya Ben-Yami、Andreas Morr 等署名 TUM 工程與設計學院地球系統模擬團隊。
機構 ni2026-083：Maya Ben-Yami、Andreas Morr 等署名 TUM 工程與設計學院地球系統模擬團隊。 [1](<https://doi.org/10.1126/sciadv.adl4841>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11296338/>)
狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-06

## 研究問題

海洋恢復變慢時，為什麼還是很難推算環流跨過臨界點的年份？

作者用合成系統和海表溫度代理指標測試臨界時間外推，發現補值、資料產品與代理定義會大幅改變結果。由短期波動推到日曆年份，需要知道觀測量追蹤哪個模態、外部驅動接下來如何變化，以及資料處理有沒有改變自相關。任一環節不確定，都可能放大成數十年甚至無有限解的差異。

## 前沿意義

大西洋經向翻轉環流的長期直接觀測很短。合成試驗能先把真值固定，再逐一分析模型、代理指標與歷史資料各自引入的偏差。

## 先備理論

- 隨機微分方程
- 時間序列
- 分岔理論

## 形式系統

```text
t*示例=2021+(2125−2021)/a
```

- x 是示範用單模態座標，λ>0 是距摺疊分岔的參數，σ 是白雜訊振幅。
- κ 為局部恢復率，Δ 為取樣間隔，t₀ 是最後觀測時刻。

假設：
- 採局部摺疊正規形示範，分析窗內 λ 緩變且擾動小。
- a 為本院設定的正倍率。推算只比較情境。

合成驅動從 1924 開始，到 2021 只看見約 48% 的設定時段。保持歷史完全相同，僅把未來速率乘 a，即可改變零點。

## 核心理論推導

### 1. 在穩定支線性化

```text
dx=(λ−x²)dt+σdW，x*=√λ，κ=2√λ
```

解漂移為零並對 x 微分。正根的導數為負，故偏離量 y=x−x* 近似按 −κy 回復。 [1](<https://doi.org/10.1126/sciadv.adl4841>)

成立條件：採局部摺疊正規形示範，分析窗內 λ 緩變且擾動小。

### 2. 推導兩個預警量

```text
Corr(yₜ,yₜ₊Δ)=e^(−κΔ)，Var(y)=σ²/(2κ)
```

線性方程的解含先前狀態乘指數衰減及獨立增量。對平方取期望並令變化為零得到穩態變異。 [1](<https://doi.org/10.1126/sciadv.adl4841>)

成立條件：局部平穩、白雜訊強度固定，無額外觀測誤差。

### 3. 把相關係數換回距離

```text
κ=−ln ρΔ/Δ，λ=κ²/4
```

在單一時間尺度下可逆推。若補值平滑提高相關，便可能錯判系統更靠近臨界點。 [1](<https://doi.org/10.1126/sciadv.adl4841>)

成立條件：ρΔ 在零與一之間，代理線性追蹤同一模態。

### 4. 將距離外推為日期

```text
λ(t)=λ₀−v(t−t₀)，t*=t₀+λ₀/v
```

要求未來下降速度 v 持續不變。對 v 微分得 −λ₀/v²，當估計速度接近零，微小誤差即可造成極大年份差。 [1](<https://doi.org/10.1126/sciadv.adl4841>)

成立條件：v>0，未來維持線性，分岔參數零點與實際隨機跳轉要分開。

### 5. 量化未觀測假設

```text
t*示例=2021+(2125−2021)/a
```

合成驅動從 1924 開始，到 2021 只看見約 48% 的設定時段。保持歷史完全相同，僅把未來速率乘 a，即可改變零點。 [1](<https://doi.org/10.1126/sciadv.adl4841>)

成立條件：a 為本院設定的正倍率。推算只比較情境。

## 證據與結果

作者用合成系統和海表溫度代理指標測試臨界時間外推，發現補值、資料產品與代理定義會大幅改變結果。 [1](<https://doi.org/10.1126/sciadv.adl4841>)

證據閱讀範圍：full-text
限制：不同代理可能混合環流之外的溫度變化。推算延後也不代表實際風險下降。

部分 HadCRUT5 集合試驗中，200 個成員約四分之一得不到有限臨界年份。合成例刻意設置 2125 年作對照真值。 [1](<https://doi.org/10.1126/sciadv.adl4841>)

證據閱讀範圍：full-text
限制：無有限估計是估計器與資料的結果，2125 僅屬合成驅動設定。

## 方法

- 在穩定支線性化
- 把相關係數換回距離
- 量化未觀測假設

## 未解問題

- 能否以空間共變辨識真正的慢模態，降低單一海溫指標的混雜？（編輯延伸提案）[1](<https://doi.org/10.1126/sciadv.adl4841>)
- 遇到沒有有限解的成員，如何校準未來數十年跨越風險的機率區間？（編輯延伸提案）[1](<https://doi.org/10.1126/sciadv.adl4841>)

## 重現研究設計：從局部核算到原文檢驗 · 海洋臨界時點

輸入：Zenodo 合成序列、作者程式、各版海溫代理及缺值遮罩。

1. 下載本題的 check.py 與同目錄所列資料，使用 Python 3 執行。以下為延伸實作設計。
2. 重建 1870–2021 月資料的合成試驗，先保留已知零點與原始無缺值序列。
3. 交叉改變觀測遮罩、補值法、移動窗及雜訊顏色。
4. 報告有限解的偏差、區間覆蓋率和無有限解比例，禁止只挑成功擬合。
5. 同一流程套到不同代理及集合成員，分開呈現歷史不確定與未來情境。

基線：圖 1–5 與合成 AMOC 試驗。作者用合成系統和海表溫度代理指標測試臨界時間外推，發現補值、資料產品與代理定義會大幅改變結果。

診斷：
- 報告有限解的偏差、區間覆蓋率和無有限解比例，禁止只挑成功擬合。
- 同一流程套到不同代理及集合成員，分開呈現歷史不確定與未來情境。

交付：
- 海洋臨界時點的參數、單位與輸入版本表
- 圖 1–5 與合成 AMOC 試驗的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：核算原文合成驅動的歷史覆蓋比例，另作三種未來斜率的教學外推。未估算真實環流崩潰日期。 其餘研究流程尚待執行。
預期用途：核算原文合成驅動的歷史覆蓋比例，另作三種未來斜率的教學外推。未估算真實環流崩潰日期。 程式輸出 已涵蓋驅動時段 48.26%，剩餘 104 年，後續斜率乘 0.8、1、1.2 的示例零點為 2151.0、2125.0、2107.7。

## 已執行的數值核對

核算原文合成驅動的歷史覆蓋比例，另作三種未來斜率的教學外推。未估算真實環流崩潰日期。 程式輸出 已涵蓋驅動時段 48.26%，剩餘 104 年，後續斜率乘 0.8、1、1.2 的示例零點為 2151.0、2125.0、2107.7。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-009/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-009/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1126/sciadv.adl4841>) 先看圖 1–5 與合成 AMOC 試驗，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11296338/>) 對照署名、方法與圖說。重建 1870–2021 月資料的合成試驗，先保留已知零點與原始無缺值序列。
- [3](<https://doi.org/10.1038/nature08227>) 追溯主文的背景文獻「Early-warning signals for critical transitions」。
- [4](<https://doi.org/10.1038/s41467-023-39810-w>) 追溯主文的背景文獻「Warning of a forthcoming collapse of the Atlantic meridional overturning circulation」。

## 參考文獻

[1] Maya Ben-Yami, Andreas Morr, Sebastian Bathiany, Niklas Boers. Uncertainties too large to predict tipping times of major Earth system components from historical data. 2024. Science Advances 原始研究. https://doi.org/10.1126/sciadv.adl4841
DOI: 10.1126/sciadv.adl4841
查核範圍：查讀期刊全文的研究設計、圖 1–5 與合成 AMOC 試驗與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。

[2] Maya Ben-Yami, Andreas Morr, Sebastian Bathiany, Niklas Boers. 作者與機構署名 · Uncertainties too large to predict tipping times of major Earth system components from historical data. 2024. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC11296338/
DOI: 10.1126/sciadv.adl4841
查核範圍：依 XML 作者標記對照機構編號。Maya Ben-Yami、Andreas Morr 等署名 TUM 工程與設計學院地球系統模擬團隊。

[3] Marten Scheffer, Jordi Bascompte, William A. Brock, Victor Brovkin 等. Early-warning signals for critical transitions. 2009. Nature · 延伸文獻. https://doi.org/10.1038/nature08227
DOI: 10.1038/nature08227
查核範圍：由主文參考資料第 7 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Peter Ditlevsen, Susanne Ditlevsen. Warning of a forthcoming collapse of the Atlantic meridional overturning circulation. 2023. Nature Communications · 延伸文獻. https://doi.org/10.1038/s41467-023-39810-w
DOI: 10.1038/s41467-023-39810-w
查核範圍：由主文參考資料第 14 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[5] . 合成序列與 AMOC 代理指標. 頁面未標年份. 論文所列公開入口. https://zenodo.org/records/12549739
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。

[6] . 臨界時點估計原始分析程式. 頁面未標年份. 論文所列公開入口. https://doi.org/10.5281/zenodo.12569006
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。


---

# 上游出現熱浪後，下游一週內也變熱的機率該怎麼讀？

Evidence for preferred propagating terrestrial heatwave pathways due to Rossby wave activity

學門：E03, M06, X04
機構：慕尼黑工業大學（TUM）
關係：Mingzhao Wang、Yu Huang 等署名 TUM 工程與設計學院地球系統模擬團隊。
機構 ni2026-083：Mingzhao Wang、Yu Huang 等署名 TUM 工程與設計學院地球系統模擬團隊。 [1](<https://doi.org/10.1038/s41467-025-60104-w>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12095606/>)
狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-06

## 研究問題

上游出現熱浪後，下游一週內也變熱的機率該怎麼讀？

作者從 ERA5 辨認亞洲、西歐和兩條北美路徑，再依 500 hPa 高壓軌跡分群。四路徑的傳播型比例介於 54.2% 與 64.8%。先分清兩個分母。表 1 算高壓軌跡屬於傳播型的比例，圖 5 則在給定上游事件和環流類型後，估計下游發生熱浪的機率。實際預報還得處理當下未知的軌跡類型。

## 前沿意義

研究將陸地極端高溫的先後次序連到 Rossby 波與中層高壓的移動。事後分群可用來找機制，轉成預報需要獨立的時間外驗證。

## 先備理論

- 極端事件
- 氣候網絡
- 條件機率

## 形式系統

```text
P(D∣U)=Σ꜀ q꜀ P(C=c∣U)
```

- U 是上游事件，D 是指定下游區域七日內的熱浪，C 是高壓軌跡類別。
- nᵢ 是第 i 路徑的記錄數，pᵢ 是該路徑傳播型比例。

假設：
- 沿用研究的季節基準。跨年與相鄰事件的合併規則要一致。
- 類別互斥且完整，部署時的氣候分布須重新校準。

若預報時不知道 C，須混合各類風險。要加入當下環流資訊時，兩項機率都要對同一資訊條件化。

## 核心理論推導

### 1. 定義可比較的事件

```text
Hᵢ(t)=1{T′ᵢ(t)>qᵢ,0.95}
```

在四至九月依當地溫度異常分位數標記高溫，再以連續超標超過三天的區段及其峰值時間描述事件。 [1](<https://doi.org/10.1038/s41467-025-60104-w>)

成立條件：沿用研究的季節基準。跨年與相鄰事件的合併規則要一致。

### 2. 把峰值順序寫成網絡

```text
Nᵢⱼ=Σₐᵦ 1{0<tⱼᵦ−tᵢₐ≤3 日}
```

這個簡化有向計數只看誰先到。另限制距離 400–2000 km，降低鄰近重疊與遠距遙相關的混合。 [1](<https://doi.org/10.1038/s41467-025-60104-w>)

成立條件：同日、重複配對及顯著性另按原文演算法處理，計數不保證因果。

### 3. 分辨兩種平均

```text
p路徑=Σpᵢ/4，p記錄=Σnᵢpᵢ/Σnᵢ
```

前者讓每條路徑等權，後者讓每筆路徑記錄等權。表列樣本數 104、140、128、134，兩者回答不同抽樣問題。 [1](<https://doi.org/10.1038/s41467-025-60104-w>)

成立條件：以取整後百分比換算，無法還原精確整數分類。

### 4. 轉向下游條件機率

```text
q꜀=N(D∩U∩{C=c})/N(U∩{C=c})
```

在每類上游案例中數七日內下游也符合定義者。分子需要下游事件資料，表 1 只有分類比例。 [1](<https://doi.org/10.1038/s41467-025-60104-w>)

成立條件：下游距離帶及有效觀測期間一致。

### 5. 未知類別時邊際化

```text
P(D∣U)=Σ꜀ q꜀ P(C=c∣U)
```

若預報時不知道 C，須混合各類風險。要加入當下環流資訊時，兩項機率都要對同一資訊條件化。 [1](<https://doi.org/10.1038/s41467-025-60104-w>)

成立條件：類別互斥且完整，部署時的氣候分布須重新校準。

## 證據與結果

作者從 ERA5 辨認亞洲、西歐和兩條北美路徑，再依 500 hPa 高壓軌跡分群。四路徑的傳播型比例介於 54.2% 與 64.8%。 [1](<https://doi.org/10.1038/s41467-025-60104-w>)

證據閱讀範圍：full-text
限制：路徑記錄可能共享天氣系統，四列相加不能保證每筆都是獨立事件。

圖 5 在傳播型條件下，約千公里下游七日內出現熱浪的機率，前三條路徑約六至七成，第二條北美路徑約八成。 [1](<https://doi.org/10.1038/s41467-025-60104-w>)

證據閱讀範圍：full-text
限制：這些是指定樣本、距離和環流條件下的回顧估計。十日軌跡包含事件之後的資訊。

## 方法

- 定義可比較的事件
- 分辨兩種平均
- 未知類別時邊際化

## 未解問題

- 只用事件起始前的環流資料，能保留多少下游機率的預測增益？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-025-60104-w>)
- 若以移動氣候分位數取代固定基準，路徑幾何與傳播型比例是否仍穩定？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-025-60104-w>)

## 重現研究設計：從局部核算到原文檢驗 · 熱浪傳播路徑

輸入：附表 1 擷取資料、ERA5 地表與 500 hPa 場及作者網絡程式。

1. 下載本題的 check.py 與同目錄所列資料，使用 Python 3 執行。以下為延伸實作設計。
2. 僅用訓練年定義分位數、路徑與軌跡群中心。
3. 逐路徑重算表 1，再按距離與類別重算圖 5。
4. 比較使用完整十日軌跡及只用發布時可得場的風險，按年份留出。
5. 以季節氣候機率為基準報告 Brier 分數與可靠度曲線，按天氣系統區塊重抽樣。

基線：圖 1–5、表 1 與事件網絡建構。作者從 ERA5 辨認亞洲、西歐和兩條北美路徑，再依 500 hPa 高壓軌跡分群。四路徑的傳播型比例介於 54.2% 與 64.8%。

診斷：
- 比較使用完整十日軌跡及只用發布時可得場的風險，按年份留出。
- 以季節氣候機率為基準報告 Brier 分數與可靠度曲線，按天氣系統區塊重抽樣。

交付：
- 熱浪傳播路徑的參數、單位與輸入版本表
- 圖 1–5、表 1 與事件網絡建構的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：以原文表 1 四列重算樣本總數及兩種傳播型平均。未重建網絡或圖 5 的條件機率。 其餘研究流程尚待執行。
預期用途：以原文表 1 四列重算樣本總數及兩種傳播型平均。未重建網絡或圖 5 的條件機率。 程式輸出 路徑樣本數合計 506，等權 59.875%，依樣本數加權約 59.653%。

## 已執行的數值核對

以原文表 1 四列重算樣本總數及兩種傳播型平均。未重建網絡或圖 5 的條件機率。 程式輸出 路徑樣本數合計 506，等權 59.875%，依樣本數加權約 59.653%。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-010/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-010/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-025-60104-w>) 先看圖 1–5、表 1 與事件網絡建構，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12095606/>) 對照署名、方法與圖說。僅用訓練年定義分位數、路徑與軌跡群中心。
- [3](<https://doi.org/10.1038/s41467-023-38906-7>) 追溯主文的背景文獻「Risks of synchronized low yields are underestimated in climate and crop model projections」。
- [4](<https://doi.org/10.1103/PhysRevLett.111.138501>) 追溯主文的背景文獻「Dominant Imprint of Rossby Waves in the Climate Network」。

## 參考文獻

[1] Mingzhao Wang, Yu Huang, Christian L E Franzke, Naiming Yuan 等. Evidence for preferred propagating terrestrial heatwave pathways due to Rossby wave activity. 2025. Nature Communications 原始研究. https://doi.org/10.1038/s41467-025-60104-w
DOI: 10.1038/s41467-025-60104-w
查核範圍：查讀期刊全文的研究設計、圖 1–5、表 1 與事件網絡建構與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。

[2] Mingzhao Wang, Yu Huang, Christian L E Franzke, Naiming Yuan 等. 作者與機構署名 · Evidence for preferred propagating terrestrial heatwave pathways due to Rossby wave activity. 2025. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC12095606/
DOI: 10.1038/s41467-025-60104-w
查核範圍：依 XML 作者標記對照機構編號。Mingzhao Wang、Yu Huang 等署名 TUM 工程與設計學院地球系統模擬團隊。

[3] Kai Kornhuber, Corey Lesk, Carl F. Schleussner, Jonas Jägermeyr 等. Risks of synchronized low yields are underestimated in climate and crop model projections. 2023. Nature Communications · 延伸文獻. https://doi.org/10.1038/s41467-023-38906-7
DOI: 10.1038/s41467-023-38906-7
查核範圍：由主文參考資料第 21 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Yang Wang, Avi Gozolchiani, Yosef Ashkenazy, Yehiel Berezin 等. Dominant Imprint of Rossby Waves in the Climate Network. 2013. Physical Review Letters · 延伸文獻. https://doi.org/10.1103/PhysRevLett.111.138501
DOI: 10.1103/PhysRevLett.111.138501
查核範圍：由主文參考資料第 37 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[5] . 熱浪網絡與軌跡追蹤 v1.0.0. 頁面未標年份. 論文所列公開入口. https://doi.org/10.5281/zenodo.15380297
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。


---

# 平均電場為零的壓縮真空，如何在金屬尖端留下高能電子平台？

Quantum light drives electrons strongly at metal needle tips

學門：P03, P05, C04
機構：慕尼黑大學（LMU）
關係：Peter Hommelhoff 署名 LMU 物理學院，研究由跨機構團隊合作。
機構 ni2026-105：Peter Hommelhoff 署名 LMU 物理學院，研究由跨機構團隊合作。 [1](<https://doi.org/10.1038/s41567-025-03087-1>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12695628/>)
狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-06

## 研究問題

平均電場為零的壓縮真空，如何在金屬尖端留下高能電子平台？

團隊以中心波長約 1600 nm 的亮壓縮真空驅動金屬尖端。整體能譜較平滑，依單發電子數分類後可分辨平台與截止。強場放射取決於瞬時場強的非線性函數。亮壓縮真空的強烈脈衝間漲落能讓少數事件貢獻許多高能電子。按每發電子數分組，能看見被總平均抹平的能譜結構。

## 前沿意義

以量子光統計控制強場電子，必須把光場分布、金屬尖端響應與事後挑選分開建模，才能判斷哪些光譜特徵確實反映入射量子態。

## 先備理論

- 量子光學
- 強場電子動力學
- 條件光譜

## 形式系統

```text
K₅%(17)/K₅%(3.2)=(17/3.2)^b
```

- E 是局部電場，E₀ 為示範正弦場峰值，ω 是角頻率。
- U 為平均脈衝能量，N 是每發電子數，K 為電子動能。

假設：
- 光偵測需依正常序處理真空背景。弱場冪律只用於直觀比較。
- 兩端採相同截止規則。指數端點只表示參數擾動，未含系統誤差。

以 nJ 代入同一冪律，前因子消去。分別代 b=0.45、0.65、0.85，可見跨能量範圍外推對指數的敏感性。

## 核心理論推導

### 1. 從零均值看漲落

```text
⟨E²⟩=Var(E)+⟨E⟩²
```

即使一階均值為零，二階矩仍可很大。弱場多光子極限中，n 階過程會取樣高階正常序光強矩，對強脈衝格外敏感。 [1](<https://doi.org/10.1038/s41567-025-03087-1>)

成立條件：光偵測需依正常序處理真空背景。弱場冪律只用於直觀比較。

### 2. 估算光子能量門檻

```text
ℏω=hc/λ，n₀=ceil(Φ/ℏω)
```

在 1600 nm 每光子約 0.775 eV。若示例逸出功為 5 eV，至少需七個光子的能量。 [1](<https://doi.org/10.1038/s41567-025-03087-1>)

成立條件：忽略表面勢壘降低與初態分布，無法據此確定強場機制。

### 3. 求經典振盪尺度

```text
Uₚ=e²E₀²/(4mω²)
```

積分 m dv/dt=−eE₀ cos ωt 得振盪速度，再平均動能。均勻場三步模型的回撞散射截止約為 10Uₚ，可作量級參照。 [1](<https://doi.org/10.1038/s41567-025-03087-1>)

成立條件：忽略場梯度、包絡與表面細節。10 的係數另需最佳化釋放與回撞相位。

### 4. 說明平台如何被平均

```text
S(K)=Σₙ P(N=n)n s(K∣n)
```

每發產生 n 個電子，若條件單電子譜 s 積分為一，總譜就要乘 n。各群截止位置不同，疊加後邊緣會變鈍。 [1](<https://doi.org/10.1038/s41567-025-03087-1>)

成立條件：收集效率一致或已校正，零電子事件貢獻為零。

### 5. 估算截止位移的敏感度

```text
K₅%(17)/K₅%(3.2)=(17/3.2)^b
```

以 nJ 代入同一冪律，前因子消去。分別代 b=0.45、0.65、0.85，可見跨能量範圍外推對指數的敏感性。 [1](<https://doi.org/10.1038/s41567-025-03087-1>)

成立條件：兩端採相同截止規則。指數端點只表示參數擾動，未含系統誤差。

## 證據與結果

團隊以中心波長約 1600 nm 的亮壓縮真空驅動金屬尖端。整體能譜較平滑，依單發電子數分類後可分辨平台與截止。 [1](<https://doi.org/10.1038/s41567-025-03087-1>)

證據閱讀範圍：full-text
限制：電子數同時受入射能量與發射效率影響，無法單獨還原每發光場。

採峰值 5% 的操作性截止定義時，作者得到截止能對平均脈衝能量的冪次約 0.65±0.2。 [1](<https://doi.org/10.1038/s41567-025-03087-1>)

證據閱讀範圍：full-text
限制：斜率依截止定義、可用動態範圍和尖端響應而變。它與單色均勻場的經典截止係數用途不同。

## 方法

- 從零均值看漲落
- 求經典振盪尺度
- 估算截止位移的敏感度

## 未解問題

- 若直接同步記錄逐發光能，按光能與按電子數條件化的截止位置差多少？（編輯延伸提案）[1](<https://doi.org/10.1038/s41567-025-03087-1>)
- 匹配完整強度分布的經典混合光能否解釋相同平台，還需要哪一種相位敏感觀測？（編輯延伸提案）[1](<https://doi.org/10.1038/s41567-025-03087-1>)

## 重現研究設計：從局部核算到原文檢驗 · 金屬尖端電子能譜

輸入：期刊 Source Data 的能譜和逐發統計。若缺逐發能量或計數校正，須向作者取得。

1. 下載本題的 check.py 與同目錄所列資料，使用 Python 3 執行。以下為延伸實作設計。
2. 依平均能量與單發電子數分箱，各箱同時保留發數與電子總數。
3. 重組無條件譜，檢查積分與原始總計數守恆。
4. 改變背景估法、截止百分比和最低計數，重擬指數。
5. 按整發而非逐電子重抽樣，對照相同平均能量下的相干光資料。

基線：圖 1–3 的逐發統計、條件能譜與截止能擬合。團隊以中心波長約 1600 nm 的亮壓縮真空驅動金屬尖端。整體能譜較平滑，依單發電子數分類後可分辨平台與截止。

診斷：
- 改變背景估法、截止百分比和最低計數，重擬指數。
- 按整發而非逐電子重抽樣，對照相同平均能量下的相干光資料。

交付：
- 金屬尖端電子能譜的參數、單位與輸入版本表
- 圖 1–3 的逐發統計、條件能譜與截止能擬合的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：由波長換算光子能量，用示例逸出功估門檻，並依公開擬合指數計算兩端截止能比。未重擬原始能譜。 其餘研究流程尚待執行。
預期用途：由波長換算光子能量，用示例逸出功估門檻，並依公開擬合指數計算兩端截止能比。未重擬原始能譜。 程式輸出 單光子 0.7749 eV，簡化門檻 7 個光子，5% 截止能比 2.961，指數端點對應 2.120–4.135。

## 已執行的數值核對

由波長換算光子能量，用示例逸出功估門檻，並依公開擬合指數計算兩端截止能比。未重擬原始能譜。 程式輸出 單光子 0.7749 eV，簡化門檻 7 個光子，5% 截止能比 2.961，指數端點對應 2.120–4.135。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-011/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-011/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41567-025-03087-1>) 先看圖 1–3 的逐發統計、條件能譜與截止能擬合，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12695628/>) 對照署名、方法與圖說。依平均能量與單發電子數分箱，各箱同時保留發數與電子總數。
- [3](<https://doi.org/10.1103/PhysRevLett.105.257601>) 追溯主文的背景文獻「Strong-Field Above-Threshold Photoemission from Sharp Metal Tips」。
- [4](<https://doi.org/10.1038/nature10196>) 追溯主文的背景文獻「Attosecond control of electrons emitted from a nanoscale metal tip」。

## 參考文獻

[1] Jonas Heimerl, Andrei Rasputnyi, Jonathan Pölloth, Stefan Meier 等. Quantum light drives electrons strongly at metal needle tips. 2025. Nature Physics 原始研究. https://doi.org/10.1038/s41567-025-03087-1
DOI: 10.1038/s41567-025-03087-1
查核範圍：查讀期刊全文的研究設計、圖 1–3 的逐發統計、條件能譜與截止能擬合與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。

[2] Jonas Heimerl, Andrei Rasputnyi, Jonathan Pölloth, Stefan Meier 等. 作者與機構署名 · Quantum light drives electrons strongly at metal needle tips. 2025. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC12695628/
DOI: 10.1038/s41567-025-03087-1
查核範圍：依 XML 作者標記對照機構編號。Peter Hommelhoff 署名 LMU 物理學院，研究由跨機構團隊合作。

[3] Markus Schenk, Michael Krüger, Peter Hommelhoff. Strong-Field Above-Threshold Photoemission from Sharp Metal Tips. 2010. Physical Review Letters · 延伸文獻. https://doi.org/10.1103/PhysRevLett.105.257601
DOI: 10.1103/PhysRevLett.105.257601
查核範圍：由主文參考資料第 5 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Michael Krüger, Markus Schenk, Peter Hommelhoff. Attosecond control of electrons emitted from a nanoscale metal tip. 2011. Nature · 延伸文獻. https://doi.org/10.1038/nature10196
DOI: 10.1038/nature10196
查核範圍：由主文參考資料第 7 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。


---

# 同一場曼德勒地震，淺層影像看見較慢破裂，怎麼能與深部超剪切傳播並存？

On predictability of slip, rupture geometry, and speed of the 2025 M7.8 Mandalay, Myanmar, earthquake

學門：E02, X01, P01
機構：慕尼黑大學（LMU）
關係：Thomas Ulrich、Mathilde Marchandon 等署名 LMU 地球與環境科學系。
機構 ni2026-105：Thomas Ulrich、Mathilde Marchandon 等署名 LMU 地球與環境科學系。 [1](<https://doi.org/10.1038/s41467-026-77203-x>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13669319/>)
狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-06

## 研究問題

同一場曼德勒地震，淺層影像看見較慢破裂，怎麼能與深部超剪切傳播並存？

2025 年緬甸地震沿實皆斷層破裂約 480 km，靜態測地反演對應矩震級 7.81。破裂前緣是一張隨深度和走向變化的到時面。地表攝影、近場強震和遠震反投影取樣的位置不同。讓深部前緣先行的動力模型，可以同時解釋多種時間尺度。

## 前沿意義

同時擬合最終滑移和傳播時序，比只用平均速度更能約束應力與斷層幾何。這也界定了由歷史滑移虧損推論破裂特徵的能力。

## 先備理論

- 彈性波
- 逆問題
- 斷層力學

## 形式系統

```text
t站−t起=T破裂+T波傳+δ取相
```

- μ 為剪切模數，Aᵢ 與 Dᵢ 為子斷層面積及滑移量。
- T(s,z) 是沿走向 s 和深度 z 的破裂到時，Vₛ 是局部剪力波速。

假設：
- 閉鎖與速率近似固定，未完全釋放及跨段應力轉移會改變估計。
- 乘積只做量級檢查，無法代替三維波場模擬。

將約 50 s 乘文中平均 4.9 km/s 可得 245 km 的對應尺度。識別實際路徑時，還要扣掉從輻射區到測站的傳播及取相延遲。

## 核心理論推導

### 1. 由歷史資料建先驗

```text
D虧≈cVΔt
```

長期相對速率 V 乘閉鎖比例 c，再對上次釋放後的時間積分，估計可累積的滑移尺度。 [1](<https://doi.org/10.1038/s41467-026-77203-x>)

成立條件：閉鎖與速率近似固定，未完全釋放及跨段應力轉移會改變估計。

### 2. 將滑移換成震矩

```text
M₀≈Σᵢ μᵢ Aᵢ Dᵢ
```

在近似同向走滑的離散斷層上加總。調整滑移位置但保持加權總和，仍可得到相同震矩。 [1](<https://doi.org/10.1038/s41467-026-77203-x>)

成立條件：標量近似。走向或機制差異大時應先合成矩張量。

### 3. 由震級反算量級

```text
log₁₀[M₀/(N·m)]=1.5 Mw+9.1
```

Mw 表示矩震級。代入 7.81 得約 6.53×10²⁰ N·m，可核對滑移積分的單位。 [1](<https://doi.org/10.1038/s41467-026-77203-x>)

成立條件：採 SI 常數 9.1，震級已取整。

### 4. 定義局部超剪切

```text
vᵣ=1/‖∇斷層 T‖，vᵣ/Vₛ>1
```

沿等到時線法向，距離增量除以到時增量即速度。若只看地表沿線斜率，缺少深度梯度，兩種速度未必相同。 [1](<https://doi.org/10.1038/s41467-026-77203-x>)

成立條件：前緣局部光滑且只有一支。再起裂或多前緣交會處須另處理。

### 5. 分解測站到時

```text
t站−t起=T破裂+T波傳+δ取相
```

將約 50 s 乘文中平均 4.9 km/s 可得 245 km 的對應尺度。識別實際路徑時，還要扣掉從輻射區到測站的傳播及取相延遲。 [1](<https://doi.org/10.1038/s41467-026-77203-x>)

成立條件：乘積只做量級檢查，無法代替三維波場模擬。

## 證據與結果

2025 年緬甸地震沿實皆斷層破裂約 480 km，靜態測地反演對應矩震級 7.81。 [1](<https://doi.org/10.1038/s41467-026-77203-x>)

證據閱讀範圍：full-text
限制：相同總震矩可由多個滑移分布產生。靜態位移本身不決定破裂速度。

偏好的模型早期雙向傳播，之後南段深部可超過局部剪力波速，淺層仍較慢。作者並比較 NPW 約 50 s 的強震脈衝與地表影像。 [1](<https://doi.org/10.1038/s41467-026-77203-x>)

證據閱讀範圍：full-text
限制：模型同時符合多類觀測仍可能有替代解。研究不提供發震日期的預測。

## 方法

- 由歷史資料建先驗
- 由震級反算量級
- 分解測站到時

## 未解問題

- 若允許淺層低速帶厚度改變，深部超剪切區域的長度還有多大不確定性？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-026-77203-x>)
- 哪些測站方位最能區分連續快前緣與多段先後再起裂？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-026-77203-x>)

## 重現研究設計：從局部核算到原文檢驗 · 曼德勒地震破裂速度

輸入：Zenodo 中的測地、波形與模型資料，SlipSolve 反演及 SeisSol 動力模擬環境。

1. 下載本題的 check.py 與同目錄所列資料，使用 Python 3 執行。以下為延伸實作設計。
2. 依原文幾何反演滑移並積分震矩，記錄平滑懲罰和測地殘差。
3. 由模擬輸出擷取各深度首破裂時間，計算前緣梯度和局部剪力波速比。
4. 將波場投影到影像、強震及遠震各自可觀測的量，逐類比較到時。
5. 留出 NPW 或地表影像，檢查不同初始應力模型的外部預測，並做網格收斂測試。

基線：圖 1–4 的測地反演、動力模擬與到時比較。2025 年緬甸地震沿實皆斷層破裂約 480 km，靜態測地反演對應矩震級 7.81。

診斷：
- 將波場投影到影像、強震及遠震各自可觀測的量，逐類比較到時。
- 留出 NPW 或地表影像，檢查不同初始應力模型的外部預測，並做網格收斂測試。

交付：
- 曼德勒地震破裂速度的參數、單位與輸入版本表
- 圖 1–4 的測地反演、動力模擬與到時比較的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：由原文震級換算震矩，按文中向北及南段速度估算距離與時間，並檢查 NPW 對應尺度。未執行反演或動力模擬。 其餘研究流程尚待執行。
預期用途：由原文震級換算震矩，按文中向北及南段速度估算距離與時間，並檢查 NPW 對應尺度。未執行反演或動力模擬。 程式輸出 靜態震矩約 6.531e+20 N m，向北尺度 50 km，快速段約 25 s，NPW 時間乘速度對應 245 km。

## 已執行的數值核對

由原文震級換算震矩，按文中向北及南段速度估算距離與時間，並檢查 NPW 對應尺度。未執行反演或動力模擬。 程式輸出 靜態震矩約 6.531e+20 N m，向北尺度 50 km，快速段約 25 s，NPW 時間乘速度對應 245 km。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-012/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-012/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-026-77203-x>) 先看圖 1–4 的測地反演、動力模擬與到時比較，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13669319/>) 對照署名、方法與圖說。依原文幾何反演滑移並積分震矩，記錄平滑懲罰和測地殘差。
- [3](<https://doi.org/10.1126/science.adz2101>) 追溯主文的背景文獻「Supershear rupture sustained through a thick fault zone in the 2025 M w 7.8 Mandalay earthquake」。
- [4](<https://doi.org/10.1785/0320250025>) 追溯主文的背景文獻「Supershear Rupture Along the Sagaing Fault Seismic Gap: The 2025 Myanmar Earthquake」。

## 參考文獻

[1] Thomas Ulrich, Xiaoyu Zou, Mathilde Marchandon, Nico Schliwa 等. On predictability of slip, rupture geometry, and speed of the 2025 M7.8 Mandalay, Myanmar, earthquake. 2026. Nature Communications 原始研究. https://doi.org/10.1038/s41467-026-77203-x
DOI: 10.1038/s41467-026-77203-x
查核範圍：查讀期刊全文的研究設計、圖 1–4 的測地反演、動力模擬與到時比較與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。

[2] Thomas Ulrich, Xiaoyu Zou, Mathilde Marchandon, Nico Schliwa 等. 作者與機構署名 · On predictability of slip, rupture geometry, and speed of the 2025 M7.8 Mandalay, Myanmar, earthquake. 2026. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC13669319/
DOI: 10.1038/s41467-026-77203-x
查核範圍：依 XML 作者標記對照機構編號。Thomas Ulrich、Mathilde Marchandon 等署名 LMU 地球與環境科學系。

[3] Shengji Wei, Xin Wang, Chenglong Li, Hongyu Zeng 等. Supershear rupture sustained through a thick fault zone in the 2025 M w 7.8 Mandalay earthquake. 2025. Science · 延伸文獻. https://doi.org/10.1126/science.adz2101
DOI: 10.1126/science.adz2101
查核範圍：由主文參考資料第 17 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Felipe Vera, Angela Carrillo-Ponce, Silvia Crosetto, Ehsan Kosari 等. Supershear Rupture Along the Sagaing Fault Seismic Gap: The 2025 Myanmar Earthquake. 2025. The Seismic Record · 延伸文獻. https://doi.org/10.1785/0320250025
DOI: 10.1785/0320250025
查核範圍：由主文參考資料第 19 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[5] . 曼德勒地震位移、模型與製圖資料. 頁面未標年份. 論文所列公開入口. https://doi.org/10.5281/zenodo.17065018
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。

[6] . SlipSolve 測地反演. 頁面未標年份. 論文所列公開入口. https://github.com/ZeyuJin/geodetic_inversion
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。


---

# 同一個二硫化鉬角落，為什麼換一個效率分母，最佳激發波段就反轉？

Spatially resolved photocatalytic active sites and quantum efficiency in a 2D semiconductor

學門：C03, P07, C04
機構：慕尼黑大學（LMU）
關係：Olivier Henrotte、Seryio Saris 等署名 LMU 物理學院慕尼黑奈米研究所。
機構 ni2026-105：Olivier Henrotte、Seryio Saris 等署名 LMU 物理學院慕尼黑奈米研究所。 [1](<https://doi.org/10.1038/s41467-025-62284-x>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12297338/>)
狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-06

## 研究問題

同一個二硫化鉬角落，為什麼換一個效率分母，最佳激發波段就反轉？

單層 MoS₂ 的角落、邊緣及基面呈現不同光催化活性。作者在激發位置與反應讀出分離約 80 μm 時仍觀察到響應。外量子效率按入射光子計算，內量子效率只計被吸收的光子。C 共振吸收較多，能讓每個入射光子的平均產出較高。改按已吸收光子比較，A 共振的轉換效率反而較高。

## 前沿意義

將空間解析反應訊號與局部吸收分開，可以區分集光優勢與吸收之後的輸運、分離和界面轉移。不同優化目標會選出不同材料位置或波段。

## 先備理論

- 半導體光譜
- 光電化學
- 光子通量

## 形式系統

```text
EQE꜀/EQEₐ=(α꜀/αₐ)(IQE꜀/IQEₐ)>1
```

- P 為樣品處光功率，λ 為波長，α 是實際吸收分率。
- Jₑ 表示每秒可歸因於反應的電子當量，η收 為訊號收集效率。

假設：
- 窄頻照明，採用樣品位置校準功率及一致面積。
- 比較同一位置與穩定線性響應區，無飽和或照明歷史差異。

即使 IQEₐ/IQE꜀ 約 1.82，只要吸收比超過它，C 仍可在每入射光子產出上領先。

## 核心理論推導

### 1. 把功率轉為光子通量

```text
Φ入=Pλ/(hc)
```

以每秒能量除以單光子能量。兩個波長即使功率相同，光子通量也不同。 [1](<https://doi.org/10.1038/s41467-025-62284-x>)

成立條件：窄頻照明，採用樣品位置校準功率及一致面積。

### 2. 估算有效反應速率

```text
Jₑ=abs(I光−I暗)/(eη收)
```

先扣背景，再把庫侖每秒換為電子每秒。若改報產物分子數，還要除以每分子涉及的電子數並考慮副反應。 [1](<https://doi.org/10.1038/s41467-025-62284-x>)

成立條件：示範線性電流讀出，實際探針幾何與收集校正依原文。

### 3. 比較兩種效率

```text
EQE=Jₑ/Φ入，IQE=Jₑ/(αΦ入)=EQE/α
```

在相同反應速率及計數口徑下，分母只差吸收分率。若已知兩效率，可逆推出研究使用的有效吸收。 [1](<https://doi.org/10.1038/s41467-025-62284-x>)

成立條件：α 是吸收分率而非光密度，反射、透射與基板干涉要分別處理。

### 4. 逆推角落的吸收差

```text
αA=0.13/1.04，αC=0.21/0.57
```

百分號上下消去，得到約 12.5% 與 36.8%。後者接近前者三倍，足以改變外效率排序。 [1](<https://doi.org/10.1038/s41467-025-62284-x>)

成立條件：兩個效率數值已取整。逆推是內部一致性檢查。

### 5. 寫出排序翻轉條件

```text
EQE꜀/EQEₐ=(α꜀/αₐ)(IQE꜀/IQEₐ)>1
```

即使 IQEₐ/IQE꜀ 約 1.82，只要吸收比超過它，C 仍可在每入射光子產出上領先。 [1](<https://doi.org/10.1038/s41467-025-62284-x>)

成立條件：比較同一位置與穩定線性響應區，無飽和或照明歷史差異。

## 證據與結果

單層 MoS₂ 的角落、邊緣及基面呈現不同光催化活性。作者在激發位置與反應讀出分離約 80 μm 時仍觀察到響應。 [1](<https://doi.org/10.1038/s41467-025-62284-x>)

證據閱讀範圍：full-text
限制：這段距離涉及電荷輸運與量測幾何，不能直接當成單一激子的擴散長度。

角落在 A、C 共振的外量子效率分別約 0.13%、0.21%，內量子效率約 1.04%、0.57%，排序顛倒。 [1](<https://doi.org/10.1038/s41467-025-62284-x>)

證據閱讀範圍：full-text
限制：這是特定位置與校正條件下的數字，整片材料平均須按照明與吸收重新加權。

## 方法

- 把功率轉為光子通量
- 比較兩種效率
- 寫出排序翻轉條件

## 未解問題

- 若在相同吸收光子通量下比較，角落相對基面的優勢還剩多少？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-025-62284-x>)
- 時間解析的延遲與偏壓依賴能否區分長距離響應的不同輸運途徑？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-025-62284-x>)

## 重現研究設計：從局部核算到原文檢驗 · 二硫化鉬局部效率

輸入：Zenodo 的局部光譜、光電化學地圖、校正與模擬資料。

1. 下載本題的 check.py 與同目錄所列資料，使用 Python 3 執行。以下為延伸實作設計。
2. 配準角落、邊緣與基面，固定遮罩後提取光譜。
3. 逐波長扣背景並校正通量與收集率，獨立計算吸收分率。
4. 同時傳播共享電流及吸收校正的誤差，報告排序翻轉的穩健性。
5. 改變激發與探針間距，對照光斑尾端、載流子輸運與探針擴散模型。

基線：圖 2–4 的空間圖、光譜與量子效率。單層 MoS₂ 的角落、邊緣及基面呈現不同光催化活性。作者在激發位置與反應讀出分離約 80 μm 時仍觀察到響應。

診斷：
- 同時傳播共享電流及吸收校正的誤差，報告排序翻轉的穩健性。
- 改變激發與探針間距，對照光斑尾端、載流子輸運與探針擴散模型。

交付：
- 二硫化鉬局部效率的參數、單位與輸入版本表
- 圖 2–4 的空間圖、光譜與量子效率的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：由公開角落效率逆推吸收分率並核算兩種效率比。未獨立量出吸收或重建空間地圖。 其餘研究流程尚待執行。
預期用途：由公開角落效率逆推吸收分率並核算兩種效率比。未獨立量出吸收或重建空間地圖。 程式輸出 推回 A、C 吸收率 12.50%、36.84%，外效率 C/A=1.615，內效率 A/C=1.825。

## 已執行的數值核對

由公開角落效率逆推吸收分率並核算兩種效率比。未獨立量出吸收或重建空間地圖。 程式輸出 推回 A、C 吸收率 12.50%、36.84%，外效率 C/A=1.615，內效率 A/C=1.825。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-013/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-013/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-025-62284-x>) 先看圖 2–4 的空間圖、光譜與量子效率，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12297338/>) 對照署名、方法與圖說。配準角落、邊緣與基面，固定遮罩後提取光譜。
- [3](<https://doi.org/10.1126/sciadv.abj4452>) 追溯主文的背景文獻「Single-molecule photocatalytic dynamics at individual defects in two-dimensional layered materials」。
- [4](<https://doi.org/10.1103/PhysRevLett.111.216805>) 追溯主文的背景文獻「Optical Spectrum of MoS 2 : Many-Body Effects and Diversity of Exciton States」。

## 參考文獻

[1] Olivier Henrotte, Seryio Saris, Franz Gröbmeyer, Christoph G Gruber 等. Spatially resolved photocatalytic active sites and quantum efficiency in a 2D semiconductor. 2025. Nature Communications 原始研究. https://doi.org/10.1038/s41467-025-62284-x
DOI: 10.1038/s41467-025-62284-x
查核範圍：查讀期刊全文的研究設計、圖 2–4 的空間圖、光譜與量子效率與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。

[2] Olivier Henrotte, Seryio Saris, Franz Gröbmeyer, Christoph G Gruber 等. 作者與機構署名 · Spatially resolved photocatalytic active sites and quantum efficiency in a 2D semiconductor. 2025. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC12297338/
DOI: 10.1038/s41467-025-62284-x
查核範圍：依 XML 作者標記對照機構編號。Olivier Henrotte、Seryio Saris 等署名 LMU 物理學院慕尼黑奈米研究所。

[3] Teng-Xiang Huang, Bin Dong, Seth L. Filbrun, Aisha Ahmad Okmi 等. Single-molecule photocatalytic dynamics at individual defects in two-dimensional layered materials. 2021. Science Advances · 延伸文獻. https://doi.org/10.1126/sciadv.abj4452
DOI: 10.1126/sciadv.abj4452
查核範圍：由主文參考資料第 27 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Diana Y. Qiu, Felipe H. da Jornada, Steven G. Louie. Optical Spectrum of MoS 2 : Many-Body Effects and Diversity of Exciton States. 2013. Physical Review Letters · 延伸文獻. https://doi.org/10.1103/PhysRevLett.111.216805
DOI: 10.1103/PhysRevLett.111.216805
查核範圍：由主文參考資料第 42 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[5] . 光譜、光電化學量測與模擬資料. 頁面未標年份. 論文所列公開入口. https://doi.org/10.5281/zenodo.15806414
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。


---

# 熔岩表面保存的細灰，能代表噴口真正排出的粒徑分布嗎？

Sustained ash emission during lava effusion is a hidden volcanic hazard of silicic eruptions

學門：E01, P01, C03
機構：慕尼黑大學（LMU）
關係：Fabian B. Wadsworth 署名 LMU 地球與環境科學系。
機構 ni2026-105：Fabian B. Wadsworth 署名 LMU 地球與環境科學系。 [1](<https://doi.org/10.1038/s41467-026-76464-w>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13547391/>)
狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-06

## 研究問題

熔岩表面保存的細灰，能代表噴口真正排出的粒徑分布嗎？

冰島西元 877 年左右的流紋岩灰層表面顆粒平均約 0.5 μm，內部可見接近 100 μm 的顆粒，顯示採樣深度很重要。沉積前要先經過輸運，到達熱表面後還得黏得住。粒徑、碰撞速度和玻璃黏度共同篩選保留下來的顆粒，因此表面極細的灰層可以與較粗的噴出物並存。

## 前沿意義

熔岩持續流出時的細灰排放容易在地質紀錄中低估。若能量化保存機率，才有機會從沉積紀錄追溯排放持續時間與粒徑範圍。

## 先備理論

- 粒徑統計
- 流變學
- 顆粒碰撞

## 形式系統

```text
n存(d)∝n源(d)∫p到(d,u)f(d,u)du
```

- d=2r 是粒徑，ρ 是含孔隙的粒子密度，u 為碰撞速度。
- μ 是玻璃黏度，μc 是經驗臨界黏度，f 是預測附著分率。

假設：
- 孔隙氣體質量忽略，球形等效粒徑，所有粒徑沿用相同孔隙率。
- 一次沉積且無後續侵蝕。若改用體積分布，還須按 d³ 加權後歸一化。

來源顆數分布乘到達和附著的聯合權重。缺少到達速度分布時，相同細灰層可能來自不同噴出粒徑。

## 核心理論推導

### 1. 由孔隙率估算碰撞質量

```text
ρ=2300(1−0.67)=759 kg/m³，m=πρd³/6
```

以實質玻璃密度乘實體占比，再乘球體體積。直徑放大十倍，質量放大千倍。 [1](<https://doi.org/10.1038/s41467-026-76464-w>)

成立條件：孔隙氣體質量忽略，球形等效粒徑，所有粒徑沿用相同孔隙率。

### 2. 寫出經驗臨界尺度

```text
μc=ξ(mu²)ʷ，ξ=5×10⁻¹²，w=−1.78
```

依原文明列的半徑與速度式採 mu²，並使用 SI 單位。若換成動能 mu²/2，前因子也必須改成 ξ2ʷ。 [1](<https://doi.org/10.1038/s41467-026-76464-w>)

成立條件：ξ 帶有使 μc 為 Pa·s 的單位，不能任意改用微米代入。

### 3. 由比值推導附著趨勢

```text
f=exp(−μ/μc)，ln(−ln f)=ln(μ/μc)
```

固定 μ 時，速度增加使 μc 因負冪而下降，附著分率隨之下降。這是一條連續曲線。 [1](<https://doi.org/10.1038/s41467-026-76464-w>)

成立條件：以 900 °C 對應的 7.1×10⁸ Pa·s 作定溫比較。

### 4. 求等附著線斜率

```text
f、μ、ρ 固定 ⇒ d³u² 固定 ⇒ u∝d^(−3/2)
```

直徑放大十倍，維持相同附著分率所需速度約降到原來的 1/31.6。粒徑相關孔隙率會改變此斜率。 [1](<https://doi.org/10.1038/s41467-026-76464-w>)

成立條件：比較相同材料且 w 非零，碰撞角度效應併入有效速度。

### 5. 寫出沉積觀測的選擇效應

```text
n存(d)∝n源(d)∫p到(d,u)f(d,u)du
```

來源顆數分布乘到達和附著的聯合權重。缺少到達速度分布時，相同細灰層可能來自不同噴出粒徑。 [1](<https://doi.org/10.1038/s41467-026-76464-w>)

成立條件：一次沉積且無後續侵蝕。若改用體積分布，還須按 d³ 加權後歸一化。

## 證據與結果

冰島西元 877 年左右的流紋岩灰層表面顆粒平均約 0.5 μm，內部可見接近 100 μm 的顆粒，顯示採樣深度很重要。 [1](<https://doi.org/10.1038/s41467-026-76464-w>)

證據閱讀範圍：full-text
限制：表面與截面量測具有不同截切及解析偏差。跨火山樣本的體積分率也不能直接與顆數平均相比。

文章以溫度控制的玻璃黏度與碰撞尺度估算附著分率，說明較大顆粒在較低碰撞速度下才容易保留。 [1](<https://doi.org/10.1038/s41467-026-76464-w>)

證據閱讀範圍：full-text
限制：碰撞模型只描述到達後的附著。排放通量還受輸運、再懸浮與保存歷史影響。

## 方法

- 由孔隙率估算碰撞質量
- 由比值推導附著趨勢
- 寫出沉積觀測的選擇效應

## 未解問題

- 若粒徑與孔隙率相關，能否由不同深度的粗粒尾端反推冷卻史？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-026-76464-w>)
- 哪些獨立輸運觀測最能縮小來源粒徑與附著偏差之間的多解範圍？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-026-76464-w>)

## 重現研究設計：從局部核算到原文檢驗 · 火山灰保存偏差

輸入：Zenodo 的粒徑資料、顯微影像、採樣位置及原文黏度參數。

1. 下載本題的 check.py 與同目錄所列資料，使用 Python 3 執行。以下為延伸實作設計。
2. 分開處理表面與截面，統一等效直徑定義並標示最小可見粒徑。
3. 在直徑與速度網格重算附著分率，畫固定分率等值線。
4. 改變溫度、孔隙率與到達速度分布，分別輸出顆數及體積加權結果。
5. 留出一處樣本，比較含附著篩選和僅輸運模型對粗粒尾端的預測。

基線：圖 3–5 的粒徑比較及碰撞附著模型。冰島西元 877 年左右的流紋岩灰層表面顆粒平均約 0.5 μm，內部可見接近 100 μm 的顆粒，顯示採樣深度很重要。

診斷：
- 改變溫度、孔隙率與到達速度分布，分別輸出顆數及體積加權結果。
- 留出一處樣本，比較含附著篩選和僅輸運模型對粗粒尾端的預測。

交付：
- 火山灰保存偏差的參數、單位與輸入版本表
- 圖 3–5 的粒徑比較及碰撞附著模型的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：依公開參數在直徑 μm 與速度 m/s 的三個示例點 (1,100)、(10,5)、(100,0.2) 計算附著分率。未反演真實排放分布。 其餘研究流程尚待執行。
預期用途：依公開參數在直徑 μm 與速度 m/s 的三個示例點 (1,100)、(10,5)、(100,0.2) 計算附著分率。未反演真實排放分布。 程式輸出 粒子密度 759 kg/m³，三組直徑與速度的附著分率 0.4855、0.02492、0.0001988。

## 已執行的數值核對

依公開參數在直徑 μm 與速度 m/s 的三個示例點 (1,100)、(10,5)、(100,0.2) 計算附著分率。未反演真實排放分布。 程式輸出 粒子密度 759 kg/m³，三組直徑與速度的附著分率 0.4855、0.02492、0.0001988。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-014/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-014/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-026-76464-w>) 先看圖 3–5 的粒徑比較及碰撞附著模型，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13547391/>) 對照署名、方法與圖說。分開處理表面與截面，統一等效直徑定義並標示最小可見粒徑。
- [3](<https://doi.org/10.1016/j.jvolgeores.2013.06.005>) 追溯主文的背景文獻「Shallow vent architecture during hybrid explosive–effusive activity at Cordón Caulle (Chile, 2011–12): Evidence from direct observations and pyroclast textures」。
- [4](<https://doi.org/10.1002/2015GL064624>) 追溯主文的背景文獻「High effusion rates of the Cordón Caulle 2011–2012 eruption (Southern Andes) and their relation with the quasi‐harmonic tremor」。

## 參考文獻

[1] Jingwei Zhang, Hugh Tuffen, Fabian B. Wadsworth, Jamie I. Farquharson 等. Sustained ash emission during lava effusion is a hidden volcanic hazard of silicic eruptions. 2026. Nature Communications 原始研究. https://doi.org/10.1038/s41467-026-76464-w
DOI: 10.1038/s41467-026-76464-w
查核範圍：查讀期刊全文的研究設計、圖 3–5 的粒徑比較及碰撞附著模型與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。

[2] Jingwei Zhang, Hugh Tuffen, Fabian B. Wadsworth, Jamie I. Farquharson 等. 作者與機構署名 · Sustained ash emission during lava effusion is a hidden volcanic hazard of silicic eruptions. 2026. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC13547391/
DOI: 10.1038/s41467-026-76464-w
查核範圍：依 XML 作者標記對照機構編號。Fabian B. Wadsworth 署名 LMU 地球與環境科學系。

[3] C. Ian Schipper, Jonathan M. Castro, Hugh Tuffen, Mike R. James 等. Shallow vent architecture during hybrid explosive–effusive activity at Cordón Caulle (Chile, 2011–12): Evidence from direct observations and pyroclast textures. 2013. Journal of Volcanology and Geothermal Research · 延伸文獻. https://doi.org/10.1016/j.jvolgeores.2013.06.005
DOI: 10.1016/j.jvolgeores.2013.06.005
查核範圍：由主文參考資料第 3 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] D. Bertin, L. E. Lara, D. Basualto, Á. Amigo 等. High effusion rates of the Cordón Caulle 2011–2012 eruption (Southern Andes) and their relation with the quasi‐harmonic tremor. 2015. Geophysical Research Letters · 延伸文獻. https://doi.org/10.1002/2015GL064624
DOI: 10.1002/2015GL064624
查核範圍：由主文參考資料第 6 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[5] . 火山灰附著層資料. 頁面未標年份. 論文所列公開入口. https://doi.org/10.5281/zenodo.18173806
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。


---

# 全球碳收支修訂後，為何表中各欄相加與公布殘差差了 0.08 GtC/年？

Emerging climate impact on carbon sinks in a consolidated carbon budget

學門：X04, E04, M06
機構：慕尼黑大學（LMU）
關係：Clemens Schwingshackl、Julia Pongratz 等署名 LMU 地理學系。
機構 ni2026-105：Clemens Schwingshackl、Julia Pongratz 等署名 LMU 地理學系。 [1](<https://doi.org/10.1038/s41586-025-09802-5>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12727495/>)
狀態：已查讀期刊全文並執行局部數值核對。完整研究列為後續實作。
查核：2026-12-06

## 研究問題

全球碳收支修訂後，為何表中各欄相加與公布殘差差了 0.08 GtC/年？

修訂把表列陸地碳匯從 3.2 調到 2.7，海洋碳匯從 2.9 調到 3.1，單位皆為 GtC/年。各欄在出版時分別取整，殘差則可用更高精度的原值計算。還要注意陸地碳匯與扣除土地利用排放後的淨陸匯定義不同。這兩項檢查能避免把顯示精度或重複扣帳誤判成遺失碳。

## 前沿意義

整合不同觀測與模型後，收支更接近平衡，但陸海分配及氣候影響仍需獨立約束。會計恆等式本身無法識別哪個機制改變。

## 先備理論

- 全球碳循環
- 質量守恆
- 誤差傳播

## 形式系統

```text
Var(B)=cᵀΣc，c=(1,1,−1,−1,−1)ᵀ
```

- F 是化石來源排放，L 是土地利用排放，A 是大氣碳增量。
- S、O 分別是原表陸地及海洋吸收項，正值代表移出大氣。所有項皆為年均碳質量通量。

假設：
- 系統邊界、期間與碳質量單位一致。S 與總初級生產力是不同量。
- Σ 必須描述同一期間年均估計的聯合誤差。取整上界不能代替標準差。

依 F、L、S、O、A 排列共變矩陣 Σ，線性組合的變異含交叉項。共享模型或觀測使只加邊際變異可能高估或低估誤差。

## 核心理論推導

### 1. 固定符號並寫出守恆

```text
B=F+L−S−O−A
```

把排入大氣的兩項放正號，再扣除兩個吸收項及留在大氣的增量。B>0 表示所列來源大於去向。 [1](<https://doi.org/10.1038/s41586-025-09802-5>)

成立條件：系統邊界、期間與碳質量單位一致。S 與總初級生產力是不同量。

### 2. 換成淨陸匯記帳

```text
N=S−L，B=F−N−O−A
```

代入後 L 已包含在 N。若繼續把 L 加到排放端，就會重複計入。新版顯示值給 N=2.7−1.2=1.5。 [1](<https://doi.org/10.1038/s41586-025-09802-5>)

成立條件：採原文土地利用歸類，其他資料產品若邊界不同須先調整。

### 3. 用兩版基本欄重算

```text
B舊=9.7+1.1−3.2−2.9−5.2，B新=9.7+1.2−2.7−3.1−5.2
```

分別得 −0.5 與 −0.1。舊版印刷殘差 −0.4 同樣有取整差。海洋相對表列陸地吸收多約 3.1/2.7−1≈15%，若改用淨陸匯，比例會完全不同。 [1](<https://doi.org/10.1038/s41586-025-09802-5>)

成立條件：只用表 1 已顯示的中心值，未重算年度時間序列。

### 4. 界定取整可能造成的差距

```text
abs(δB)≤Σᵢabs(δxᵢ)≤5×0.05=0.25
```

各基本欄顯示至小數一位。最不利方向下的合計誤差上界足以容納 0.08。淨陸匯兩欄的上界為 0.10。 [1](<https://doi.org/10.1038/s41586-025-09802-5>)

成立條件：假定四捨五入。若連比較用的已印殘差也取整，還要加該欄半個末位。

### 5. 區分取整與科學不確定度

```text
Var(B)=cᵀΣc，c=(1,1,−1,−1,−1)ᵀ
```

依 F、L、S、O、A 排列共變矩陣 Σ，線性組合的變異含交叉項。共享模型或觀測使只加邊際變異可能高估或低估誤差。 [1](<https://doi.org/10.1038/s41586-025-09802-5>)

成立條件：Σ 必須描述同一期間年均估計的聯合誤差。取整上界不能代替標準差。

## 證據與結果

修訂把表列陸地碳匯從 3.2 調到 2.7，海洋碳匯從 2.9 調到 3.1，單位皆為 GtC/年。 [1](<https://doi.org/10.1038/s41586-025-09802-5>)

證據閱讀範圍：full-text
限制：改動來自同一時段的預算修訂，不能當作兩個年代之間的實測趨勢。

修訂版列出淨陸匯 1.4，收支殘差 −0.02±1.3 GtC/年。以已取整的基本欄重算則得 1.5 與 −0.1。 [1](<https://doi.org/10.1038/s41586-025-09802-5>)

證據閱讀範圍：full-text
限制：取整足以容許這個差距。確認每一位小數仍須取得未取整資料，接近零的中心值也未消除不確定度。

## 方法

- 固定符號並寫出守恆
- 用兩版基本欄重算
- 區分取整與科學不確定度

## 未解問題

- 哪些獨立大氣或海洋觀測最能排除陸海誤差互相抵銷的情況？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-025-09802-5>)
- 若顯式追蹤陸地向海洋的橫向碳輸送，氣候造成的陸海吸收變化如何重分配？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-025-09802-5>)

## 重現研究設計：從局部核算到原文檢驗 · 全球碳收支

輸入：附表 1 兩版中心值、Zenodo 原文年度分量及氣候效應比較資料。

1. 下載本題的 check.py 與同目錄所列資料，使用 Python 3 執行。以下為延伸實作設計。
2. 先核對年界、碳與二氧化碳質量換算、土地利用項符號。
3. 以未取整年度值先算各年殘差再取十年均值，比較先平均後相減。
4. 重抽時讓共享驅動的分量成對變動，時間上採區塊抽樣，與獨立誤差假設比較。
5. 將收支修訂與氣候反事實模擬分開報告，檢查不同陸海分配是否同樣接近閉合。

基線：表 1 的 2014–2023 年均收支及圖 2 的氣候效應比較。修訂把表列陸地碳匯從 3.2 調到 2.7，海洋碳匯從 2.9 調到 3.1，單位皆為 GtC/年。

診斷：
- 重抽時讓共享驅動的分量成對變動，時間上採區塊抽樣，與獨立誤差假設比較。
- 將收支修訂與氣候反事實模擬分開報告，檢查不同陸海分配是否同樣接近閉合。

交付：
- 全球碳收支的參數、單位與輸入版本表
- 表 1 的 2014–2023 年均收支及圖 2 的氣候效應比較的結果對照與敏感度分析

計算資源：附檔僅需 Python 3 標準函式庫。延伸實作另依所列資料與求解方法準備環境。
範圍：以原文表 1 兩版已取整中心值重算淨陸匯、收支殘差並與印刷值比較。未重跑全球碳循環模型。 其餘研究流程尚待執行。
預期用途：以原文表 1 兩版已取整中心值重算淨陸匯、收支殘差並與印刷值比較。未重跑全球碳循環模型。 程式輸出 GCB2024 淨陸匯 2.1、殘差 -0.5（原表 -0.4），This study 淨陸匯 1.5、殘差 -0.1（原表 -0.02），單位 GtC/年。

## 已執行的數值核對

以原文表 1 兩版已取整中心值重算淨陸匯、收支殘差並與印刷值比較。未重跑全球碳循環模型。 程式輸出 GCB2024 淨陸匯 2.1、殘差 -0.5（原表 -0.4），This study 淨陸匯 1.5、殘差 -0.1（原表 -0.02），單位 GtC/年。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-015/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-015/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41586-025-09802-5>) 先看表 1 的 2014–2023 年均收支及圖 2 的氣候效應比較，找出直接量測、模型輸出和假設的分界。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12727495/>) 對照署名、方法與圖說。先核對年界、碳與二氧化碳質量換算、土地利用項符號。
- [3](<https://doi.org/10.1126/science.aau5153>) 追溯主文的背景文獻「The oceanic sink for anthropogenic CO 2 from 1994 to 2007」。
- [4](<https://doi.org/10.1038/s41467-024-51126-x>) 追溯主文的背景文獻「A consistent budgeting of terrestrial carbon fluxes」。

## 參考文獻

[1] Pierre Friedlingstein, Corinne Le Quéré, Michael O’Sullivan, Judith Hauck 等. Emerging climate impact on carbon sinks in a consolidated carbon budget. 2026. Nature 原始研究. https://doi.org/10.1038/s41586-025-09802-5
DOI: 10.1038/s41586-025-09802-5
查核範圍：查讀期刊全文的研究設計、表 1 的 2014–2023 年均收支及圖 2 的氣候效應比較與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。

[2] Pierre Friedlingstein, Corinne Le Quéré, Michael O’Sullivan, Judith Hauck 等. 作者與機構署名 · Emerging climate impact on carbon sinks in a consolidated carbon budget. 2026. PubMed Central 典藏的同篇期刊全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC12727495/
DOI: 10.1038/s41586-025-09802-5
查核範圍：依 XML 作者標記對照機構編號。Clemens Schwingshackl、Julia Pongratz 等署名 LMU 地理學系。

[3] Nicolas Gruber, Dominic Clement, Brendan R. Carter, Richard A. Feely 等. The oceanic sink for anthropogenic CO 2 from 1994 to 2007. 2019. Science · 延伸文獻. https://doi.org/10.1126/science.aau5153
DOI: 10.1126/science.aau5153
查核範圍：由主文參考資料第 4 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[4] Lea Dorgeist, Clemens Schwingshackl, Selma Bultan, Julia Pongratz. A consistent budgeting of terrestrial carbon fluxes. 2024. Nature Communications · 延伸文獻. https://doi.org/10.1038/s41467-024-51126-x
DOI: 10.1038/s41467-024-51126-x
查核範圍：由主文參考資料第 17 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。

[5] . 修訂全球碳收支的原文資料. 頁面未標年份. 論文所列公開入口. https://zenodo.org/records/16367993
DOI: 未提供
查核範圍：依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。


---

# 聽見一顆聲子消失以前，能問幾次奇偶性？

Quantum jumps of sound

學門：X05, P05, X06
機構：史丹佛大學
關係：Makihara 等署名史丹佛，利用超導量子位元追蹤機械模式。
機構 ni2026-021：Makihara 等署名史丹佛，利用超導量子位元追蹤機械模式。 [1](<https://doi.org/10.1126/science.aeh7535>) [2](<https://news.stanford.edu/stories/2026/09/first-real-time-quantum-jump-sound>)
狀態：已核算聲子奇偶等待時間、兩種壽命的循環數及指數近似。
查核：2026-12-06

## 研究問題

為何 175 輪和 54 輪都合理？

機械共振器每多一顆聲子，就會讓遠離共振的量子位元多積一段相位。把相位映到二值讀出，可逐次追蹤奇偶翻轉。孤立壽命和連續讀取下的壽命給出兩個很不同的觀察窗口。

## 前沿意義

反覆詢問本身會改變躍遷率。若把兩種壽命混用，會高估可取得的獨立證據，也會把漏讀的短暫佔據當成從未發生。

## 先備理論

- 色散哈密頓量
- Ramsey 干涉
- 指數等待時間

## 形式系統

```text
P奇=(1−⟨cos(2χnt)⟩)/2
```

- 2χ 是相鄰聲子數的角頻率差，n 是佔據數。
- t 是自由進動時間。

假設：
- 已扣零聲子相位。
- 理想脈衝，有限對比須另校正。

將每顆聲子的相位增量設成 π，偶數與奇數投影到不同讀出。

## 核心理論推導

### 1. 相位記帳

```text
H/ℏ=χnσz
```

兩個量子位元本徵值相反，所以相對相位每秒增加 2χn。 [4](<https://arxiv.org/pdf/2610.10714>)

成立條件：在旋轉框架忽略交換激發。

### 2. 投影

```text
P奇(n)=sin²(χnt)
```

第二個旋轉把相位差轉回兩能階人口。 [4](<https://arxiv.org/pdf/2610.10714>)

成立條件：零相位映到偶數通道。

### 3. 設定等待時間

```text
tπ=1/(2×328 kHz)≈1.524 μs
```

此時 n 與 n+2 完全同像，須靠低佔據先驗才能辨識單聲子。 [4](<https://arxiv.org/pdf/2610.10714>)

成立條件：色散位移對 n 線性。

### 4. 計入讀取與重設

```text
N₀=2100/12=175
```

完整循環比自由進動長，用孤立壽命得到理想循環數。 [4](<https://arxiv.org/pdf/2610.10714>)

成立條件：取約 12 μs 固定間距。

### 5. 加入量測作用

```text
N讀=649/12≈54.1，p離開=1−exp(−12/649)
```

連讀的有效時間只容納約五十四輪。每輪的條件衰減機率約 1.83%。 [4](<https://arxiv.org/pdf/2610.10714>)

成立條件：單指數近似，未計回跳和誤讀。

## 證據與結果

相鄰峰相差 328 kHz，孤立模式壽命約 2.1 ms。 [1](<https://doi.org/10.1126/science.aeh7535>) [4](<https://arxiv.org/pdf/2610.10714>)

證據閱讀範圍：full-text
限制：單次相位讀出會受量子位元退相干影響。

重複量測時有效壽命約 649 μs，作者展示個別軌跡。 [4](<https://arxiv.org/pdf/2610.10714>)

證據閱讀範圍：full-text
限制：奇偶軌跡不能單獨排除兩顆同時變化。

## 方法

- 色散頻譜
- Ramsey 奇偶量測
- 連續躍遷軌跡

## 未解問題

- 改變查詢間距，能否由總衰減率對查詢頻率的截距分離本徵損失？（編輯延伸提案）[4](<https://arxiv.org/pdf/2610.10714>) [3](<https://doi.org/10.5281/zenodo.20944616>)
- 加入 n=2 的隱馬可夫態後，留出軌跡對短停留事件的預測如何改變？（編輯延伸提案）[4](<https://arxiv.org/pdf/2610.10714>)

## 重現研究設計：分離漏讀與量測回作用

輸入：作者資料中的奇偶序列與獨立校正

1. 依時間分割序列
2. 用校正固定讀錯矩陣
3. 比較二態和三態前向似然
4. 按軌跡重抽等待時間

基線：固定壽命二態模型

診斷：
- 單輪異常比例
- 留出對數似然

交付：
- 停留分布
- 混淆矩陣

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。
範圍：已核算表 S1 與圖 S6 尺度，尚未重估軌跡。
預期用途：比較讀取間隔下可辨的最短停留。

## 已執行的數值核對

已核算聲子奇偶等待時間、兩種壽命的循環數及指數近似。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-016/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-016/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1126/science.aeh7535>) 讀量子躍遷的軌跡、態製備及非破壞程度。
- [2](<https://news.stanford.edu/stories/2026/09/first-real-time-quantum-jump-sound>) 核對史丹佛團隊與聲學共振器。
- [3](<https://doi.org/10.5281/zenodo.20944616>) 查原始軌跡、處理程式與實驗參數。
- [4](<https://arxiv.org/pdf/2610.10714>) 對照表 S1、圖四與圖 S6 的頻移、讀取週期和有效壽命。

## 參考文獻

[1] Takuma Makihara, Erik Szakiel 等. Quantum jumps of sound. 2026. Science 期刊論文. https://doi.org/10.1126/science.aeh7535
DOI: 10.1126/science.aeh7535
查核範圍：讀量子躍遷的軌跡、態製備及非破壞程度。

[2] Stanford University. Researchers observe first real-time quantum jump in sound. 2026. 機構研究介紹. https://news.stanford.edu/stories/2026/09/first-real-time-quantum-jump-sound
DOI: 未提供
查核範圍：核對史丹佛團隊與聲學共振器。

[3] Makihara, Takuma 等. Data and Code for "Quantum Jumps of Sound". 2026. 作者公開資料紀錄. https://doi.org/10.5281/zenodo.20944616
DOI: 10.5281/zenodo.20944616
查核範圍：查原始軌跡、處理程式與實驗參數。

[4] Takuma Makihara, Erik Szakiel 等. Quantum jumps of sound. 2026. 作者稿含補充材料. https://arxiv.org/pdf/2610.10714
DOI: 未提供
查核範圍：對照表 S1、圖四與圖 S6 的頻移、讀取週期和有效壽命。


---

# 氧端吸收在數飛秒內衰減，能否唯一辨認電荷遷移？

Attosecond response of molecules to impulsive ionization

學門：C04, P03, P05
機構：史丹佛大學
關係：Driver 等列 Stanford PULSE、SLAC 與史丹佛應用物理等合作單位。
機構 ni2026-021：Driver 等列 Stanford PULSE、SLAC 與史丹佛應用物理等合作單位。 [1](<https://doi.org/10.1038/s41567-026-03360-x>) [2](<https://news.stanford.edu/stories/2026/08/movie-first-steps-chemical-reaction>)
狀態：已核算圖四經驗衰減項的半衰時間與五飛秒殘餘幅度。
查核：2026-12-06

## 研究問題

6.8 fs 能直接當作電子相干壽命嗎？

對氨基苯酚突然失去價電子後，留下多個離子態的相干疊加。以氧核層躍遷追蹤局域空穴，再把雙陽離子與核運動放回模型，才能理解積分光譜的消退。

## 前沿意義

同一條衰減線可由相位散失、人口移轉或譜峰移出積分窗產生。關鍵是找到可區分這三者的觀測量。

## 先備理論

- 密度矩陣
- 時間卷積
- 吸收截面

## 形式系統

```text
S窗(t)=∫窗 [R∗σ](E,t) dE
```

- R 是時間響應，σ 是瞬時吸收。
- τ 是經驗包絡常數。

假設：
- 線性探測。
- 以下將儀器展寬和經驗包絡分開。

積分丟掉峰形資訊，τ 通常欠缺唯一的微觀對應。

## 核心理論推導

### 1. 建立離子波包

```text
ρᵢⱼ(t)=ρᵢⱼ(0)exp[−i(Eᵢ−Eⱼ)t/ℏ]
```

突發游離容許不同能量的分量累積相對相位。 [4](<https://escholarship.org/content/qt9042s753/qt9042s753.pdf>)

成立條件：先凍結核並忽略衰減。

### 2. 投影到氧

```text
hO=Tr(ρĥO)
```

氧端空穴算符的非對角元決定哪些拍頻可見。 [4](<https://escholarship.org/content/qt9042s753/qt9042s753.pdf>)

成立條件：選定一致的局域投影。

### 3. 限制能窗

```text
S=∫₅₂₃⁵²⁹ σ(E,t)dE
```

峰位平移 δE 時，一階變化為兩端譜高之差乘 δE，人口固定也會變。 [4](<https://escholarship.org/content/qt9042s753/qt9042s753.pdf>)

成立條件：能量單位 eV，峰形平滑。

### 4. 加入雙電荷通道

```text
σ=w₁σ₁+w₂σ₂
```

不同電荷態可在相同能區貢獻訊號。 [4](<https://escholarship.org/content/qt9042s753/qt9042s753.pdf>)

成立條件：電荷扇區間無可觀測干涉。

### 5. 讀出後段時間尺度

```text
A(t)/A(0)=exp(−t/6.8 fs)
```

圖四的經驗包絡在 4.71 fs 減半，於 5 fs 餘約 48%。 [4](<https://escholarship.org/content/qt9042s753/qt9042s753.pdf>)

成立條件：只演算包絡，未卷積或加入背景，時間零點取模型原點。

## 證據與結果

計算的氧端空穴變化與氧邊下方吸收有相似結構。 [4](<https://escholarship.org/content/qt9042s753/qt9042s753.pdf>)

證據閱讀範圍：full-text
限制：映射依躍遷矩陣元和能窗而變。

作者以第三至第九個延遲點替 ADC 計算估計 6.8 fs 的衰減尺度。 [4](<https://escholarship.org/content/qt9042s753/qt9042s753.pdf>)

證據閱讀範圍：full-text
限制：不同機制可產生近似指數衰減。

## 方法

- 時間解析吸收
- 多電子波包模擬
- 經驗包絡擬合

## 未解問題

- 平移能窗邊界後，衰減常數是否跟著邊界譜高差改變？（編輯延伸提案）[4](<https://escholarship.org/content/qt9042s753/qt9042s753.pdf>) [3](<https://doi.org/10.6084/m9.figshare.31847485>)
- 同步擬合單、雙陽離子貢獻，純退相干模型能否預測未參與擬合的能量區？（編輯延伸提案）[4](<https://escholarship.org/content/qt9042s753/qt9042s753.pdf>)

## 重現研究設計：測試衰減對能窗的依賴

輸入：公開外積、範例程式與圖四理論軌跡

1. 重建延遲光譜
2. 改變上下界並保存積分
3. 固定脈衝響應比較峰移與幅減模型
4. 留出連續能區驗證

基線：固定原窗的單指數包絡

診斷：
- 邊界殘差符號
- τ 與峰位相關

交付：
- 掃窗曲線
- 參數共變異表

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。
範圍：只核算原文包絡的半衰與振幅，未重新擬合量測。
預期用途：辨識哪些能窗能分開峰移與人口變化。

## 已執行的數值核對

已核算圖四經驗衰減項的半衰時間與五飛秒殘餘幅度。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-017/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-017/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41567-026-03360-x>) 對照局域吸收與離子態計算。
- [2](<https://news.stanford.edu/stories/2026/08/movie-first-steps-chemical-reaction>) 核對 PULSE 與合作分工。
- [3](<https://doi.org/10.6084/m9.figshare.31847485>) 提供量測外積與範例程式，核對可重建的處理層次。
- [4](<https://escholarship.org/content/qt9042s753/qt9042s753.pdf>) 讀圖二的 523–529 eV 窗與圖四後段延遲擬合。

## 參考文獻

[1] Taran Driver, Zhaoheng Guo 等. Attosecond response of molecules to impulsive ionization. 2026. Nature Physics 期刊論文. https://doi.org/10.1038/s41567-026-03360-x
DOI: 10.1038/s41567-026-03360-x
查核範圍：對照局域吸收與離子態計算。

[2] Stanford University. Researchers make movie of the first steps in a chemical reaction. 2026. 機構研究介紹. https://news.stanford.edu/stories/2026/08/movie-first-steps-chemical-reaction
DOI: 未提供
查核範圍：核對 PULSE 與合作分工。

[3] Taran Driver 等. trXAS Measurement Outer Products and Example Computer Code. 2026. 作者公開資料紀錄. https://doi.org/10.6084/m9.figshare.31847485
DOI: 10.6084/m9.figshare.31847485
查核範圍：提供量測外積與範例程式，核對可重建的處理層次。

[4] Taran Driver, Zhaoheng Guo 等. Attosecond response of molecules to impulsive ionization. 2026. 機構典藏全文. https://escholarship.org/content/qt9042s753/qt9042s753.pdf
DOI: 10.1038/s41567-026-03360-x
查核範圍：讀圖二的 523–529 eV 窗與圖四後段延遲擬合。


---

# 衛星抓到九成甲烷排放，為何仍要追問分母？

Evaluating space-based methane detection through a one-year blind test

學門：E03, X04, M06
機構：史丹佛大學
關係：Reuland 等的史丹佛團隊設計亞利桑那單盲試驗，分開計量排放與團隊判讀。
機構 ni2026-021：Reuland 等的史丹佛團隊設計亞利桑那單盲試驗，分開計量排放與團隊判讀。 [1](<https://doi.org/10.1038/s41586-026-11115-0>) [2](<https://news.stanford.edu/stories/2026/10/satellites-methane-emissions-test>)
狀態：已從圖二工作表重算 GHGSat，另算假設盛行率 1% 的情境。
查核：2026-12-06

## 研究問題

92% 的靈敏度能保證九成警報都是真的嗎？

十二顆衛星面對同一類受控排放，卻不一定拍到影像或能穿過雲層。圖二將真值、判讀與缺測並列，足以重新計算條件靈敏度和整體可判讀比例。

## 前沿意義

把無影像當成陰性會混合取樣和演算法誤差。反過來，僅看可判讀影像也可能高估全年監測能力。

## 先備理論

- 條件機率
- 缺測機制
- 遙測反演

## 形式系統

```text
P(+報∣真排)=P(可判∣真排)×TPR可判
```

- TP、FN 是真排放的命中和漏報。
- TN、FP 是空白對照的正確排除和誤報。

假設：
- 未判讀不會報陽。
- 同一事件可能供多隊分析。

可判率也要以真排放為分母，只有整體可判率時不能直接相乘。

## 核心理論推導

### 1. 固定比較單位

```text
N=47+8+4+1+42+5=107
```

圖二 GHGSat 列有四種判讀結果、42 次雲遮與 5 次未排拍或無影像。 [4](<https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-11115-0/MediaObjects/41586_2026_11115_MOESM5_ESM.xlsx>)

成立條件：只算此隊此衛星。

### 2. 量出覆蓋

```text
C=(47+8+4+1)/107=56.07%
```

可判讀六十筆，含對照。 [4](<https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-11115-0/MediaObjects/41586_2026_11115_MOESM5_ESM.xlsx>)

成立條件：其餘篩選欄為零。

### 3. 條件靈敏度

```text
TPR=47/(47+4)=92.16%
```

只看可判讀且真的排放者。 [4](<https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-11115-0/MediaObjects/41586_2026_11115_MOESM5_ESM.xlsx>) [5](<https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-11115-0/MediaObjects/41586_2026_11115_MOESM1_ESM.pdf>)

成立條件：以計量真值分類。

### 4. 條件誤報率

```text
FPR=1/(8+1)=11.11%
```

空白分母僅九筆，少一次誤報就會歸零。 [4](<https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-11115-0/MediaObjects/41586_2026_11115_MOESM5_ESM.xlsx>)

成立條件：排除缺測。

### 5. 換到低盛行率場景

```text
PPV=πTPR/[πTPR+(1−π)FPR]
```

若可判樣本僅 1% 有排放，陽性預測值約 7.7%。 [1](<https://doi.org/10.1038/s41586-026-11115-0>) [4](<https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-11115-0/MediaObjects/41586_2026_11115_MOESM5_ESM.xlsx>)

成立條件：教學外推，假設兩條件率可搬移。

## 證據與結果

試驗含 481 次排放和 265 次空白。 [1](<https://doi.org/10.1038/s41586-026-11115-0>)

證據閱讀範圍：abstract
限制：已大致知道源位置，無法直接推廣到全球盲搜。

GHGSat 列可判 60/107，命中 47/51。 [4](<https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-11115-0/MediaObjects/41586_2026_11115_MOESM5_ESM.xlsx>)

證據閱讀範圍：full-text
限制：兩比率的分母不同，缺測中的真值須另接事件表。

## 方法

- 單盲驗證
- 混淆矩陣
- 缺測分層

## 未解問題

- 用共同過境事件配對後，專用衛星的優勢還有多少？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-026-11115-0>) [4](<https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-11115-0/MediaObjects/41586_2026_11115_MOESM5_ESM.xlsx>)
- 依季節與雲量加權，全年被觀察到的排放質量有多少？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-026-11115-0>) [4](<https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-11115-0/MediaObjects/41586_2026_11115_MOESM5_ESM.xlsx>)

## 重現研究設計：重建雲遮前後的靈敏度

輸入：圖二工作表與揭盲事件表

1. 按事件連接真值
2. 保留未判原因
3. 分雲量估條件率
4. 依過境日整群重抽

基線：完整案例比率

診斷：
- 真值接合率
- 各層空白數

交付：
- 分層矩陣
- 覆蓋曲線

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。 本題已實際讀取期刊圖二試算表。執行 python3 check.py 檔案路徑 可核對原列，省略路徑則以內附數字離線計算。
範圍：已從圖二工作表重算 GHGSat，另算假設盛行率 1% 的情境。未重跑影像反演。
預期用途：報出條件和全年兩種估計的差距。

## 已執行的數值核對

已從圖二工作表重算 GHGSat，另算假設盛行率 1% 的情境。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-018/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-018/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41586-026-11115-0>) 讀摘要的樣本設計與定位條件，逐格數據取圖二附表。
- [2](<https://news.stanford.edu/stories/2026/10/satellites-methane-emissions-test>) 核對盲測場域與參與團隊。
- [3](<https://doi.org/10.25740/qh001qt3946>) 查已揭盲的釋放事件與條件，供逐事件分析。
- [4](<https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-11115-0/MediaObjects/41586_2026_11115_MOESM5_ESM.xlsx>) 實讀首張工作表 GHGSat 列，保留未取得影像與雲遮欄。
- [5](<https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-11115-0/MediaObjects/41586_2026_11115_MOESM1_ESM.pdf>) 查儀器組別與試驗定義。

## 參考文獻

[1] Frances E. Reuland, Taylor Adams 等. Evaluating space-based methane detection through a one-year blind test. 2026. Nature 期刊論文. https://doi.org/10.1038/s41586-026-11115-0
DOI: 10.1038/s41586-026-11115-0
查核範圍：讀摘要的樣本設計與定位條件，逐格數據取圖二附表。

[2] Stanford University. Satellites detect methane emissions in large-scale test. 2026. 機構研究介紹. https://news.stanford.edu/stories/2026/10/satellites-methane-emissions-test
DOI: 未提供
查核範圍：核對盲測場域與參與團隊。

[3] Reuland, Frances 等. Large-Scale Controlled Methane Releases for Satellite-Based Detection and Emission Quantification of Point-Sources. 2026. 作者公開資料紀錄. https://doi.org/10.25740/qh001qt3946
DOI: 10.25740/qh001qt3946
查核範圍：查已揭盲的釋放事件與條件，供逐事件分析。

[4] Frances E. Reuland, Taylor Adams 等. Source Data Fig. 2 — team and satellite outcomes. 2026. 期刊原圖資料. https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-11115-0/MediaObjects/41586_2026_11115_MOESM5_ESM.xlsx
DOI: 未提供
查核範圍：實讀首張工作表 GHGSat 列，保留未取得影像與雲遮欄。

[5] Frances E. Reuland, Taylor Adams 等. Supplementary information — satellite blind test. 2026. 期刊補充材料. https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-11115-0/MediaObjects/41586_2026_11115_MOESM1_ESM.pdf
DOI: 未提供
查核範圍：查儀器組別與試驗定義。


---

# 最熱的岩石行星為何可能比稍冷的鄰居更有大氣？

An Evolving Cosmic Shoreline and Sandbar Bounding the Rocky Airless Valley

學門：E06, E05, M07
機構：史丹佛大學
關係：Nguyen 與 Schaefer 等在史丹佛研究行星內部與大氣的耦合演化。
機構 ni2026-021：Nguyen 與 Schaefer 等在史丹佛研究行星內部與大氣的耦合演化。 [1](<https://doi.org/10.3847/2041-8213/ae9743>) [2](<https://sustainability.stanford.edu/news/why-some-planets-have-theory-defying-atmospheres/>)
狀態：已積分作者稿式一至四的比例歷史，採五十億年比較窗。
查核：2026-12-06

## 研究問題

如何讓強照射行星保有可見氣體？

岩漿可把揮發物留在內部，並持續補給表面。稍冷行星凝固時若大量釋氣，恰逢強烈高能輻照，就可能先耗盡庫存。更冷處逃逸變弱，形成兩道邊界。

## 前沿意義

今日照度相同的行星可以有不同的高能曝曬史。把凝固時刻與恆星飽和期放在同一時間軸上，比單比逃逸速度更有判別力。

## 先備理論

- 質量守恆
- 冪律積分
- 行星熱演化

## 形式系統

```text
d(A+M)/dt=−L
```

- A、M 是大氣與內部揮發物質量，L 是逃逸率。
- f 是 XUV 對總輻射比，s 是飽和期。

假設：
- 封閉兩庫，忽略外來補給。
- 下列積分只比較比例歷史。

相同總損失可對應不同可見大氣量。

## 核心理論推導

### 1. 消去內部交換

```text
Ȧ=Q−L，Ṁ=−Q
```

淨釋氣 Q 改變暴露在外的比例，相加後相消。 [1](<https://doi.org/10.3847/2041-8213/ae9743>) [3](<https://arxiv.org/html/2608.23912v1>)

成立條件：固體與熔體合併為內庫。

### 2. 記錄曝曬史

```text
f=f₀ min[1,(t/s)^β]
```

飽和期後比例下降，M 與 G 星代表值同為 β=−1.23。 [3](<https://arxiv.org/html/2608.23912v1>)

成立條件：t>0，依作者代表星型。

### 3. 無因次積分

```text
J(T)=∫f dt/f₀=s[1+((T/s)^(1+β)−1)/(1+β)]
```

在 s 分段，後段換元 t/s。 [3](<https://arxiv.org/html/2608.23912v1>)

成立條件：T≥s 且 β≠−1。

### 4. 對照星型

```text
J_M(5)/J_G(5)≈6.55
```

代入 1 與 0.1 Gyr，得到高能比例累積的差距。 [3](<https://arxiv.org/html/2608.23912v1>)

成立條件：5 Gyr 是比較窗，未乘總光度。

### 5. 接回逃逸

```text
L≈ηπR³F_XUV/(GMₚ)
```

以截獲功率乘效率 η，除以單位質量束縛能。大氣供應不足時這個估算會失準。 [1](<https://doi.org/10.3847/2041-8213/ae9743>) [3](<https://arxiv.org/html/2608.23912v1>)

成立條件：教學能量限制式，固定半徑且忽略潮汐位勢修正。

## 證據與結果

耦合模型預測熱端補氣與冷端低逃逸之間有稀薄大氣帶。 [1](<https://doi.org/10.3847/2041-8213/ae9743>) [3](<https://arxiv.org/html/2608.23912v1>)

證據閱讀範圍：full-text
限制：邊界受初始庫存與熱史影響。

作者對 M、G 型代理星採相同飽和比例 0.001，飽和時間相差十倍。 [3](<https://arxiv.org/html/2608.23912v1>)

證據閱讀範圍：full-text
限制：這組參數未涵蓋星型內散布。

## 方法

- 恆星演化軌跡
- 揮發物收支
- 逃逸尺度分析

## 未解問題

- 用同齡行星系同時約束兩個邊界，能否分離初始庫存與潮汐加熱？（編輯延伸提案）[1](<https://doi.org/10.3847/2041-8213/ae9743>) [3](<https://arxiv.org/html/2608.23912v1>)
- 若凝固晚於高能飽和期，邊界對溶解度定律的依賴會減弱嗎？（編輯延伸提案）[1](<https://doi.org/10.3847/2041-8213/ae9743>) [3](<https://arxiv.org/html/2608.23912v1>)

## 重現研究設計：比較凝固和曝曬排序

輸入：作者恆星參數、光度軌跡與溶解度定律

1. 重算分段積分
2. 插入光度軌跡
3. 掃描凝固時刻
4. 追蹤內外庫與逃逸

基線：固定總光度的積分

診斷：
- 收支閉合
- 縮半時間步

交付：
- 曝曬曲線
- 末態壓力圖

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。
範圍：已積分作者稿式一至四的比例歷史，採五十億年比較窗。未重跑行星演化。
預期用途：量化固定光度近似在不同星型的偏差。

## 已執行的數值核對

已積分作者稿式一至四的比例歷史，採五十億年比較窗。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-019/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-019/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.3847/2041-8213/ae9743>) 讀兩道邊界及潮汐維持熔融的條件。
- [2](<https://sustainability.stanford.edu/news/why-some-planets-have-theory-defying-atmospheres/>) 核對團隊及岩漿海解釋。
- [3](<https://arxiv.org/html/2608.23912v1>) 查式一至四的飽和比、持續時間與衰減指數。
- [4](<https://doi.org/10.3847/1538-4357/aa6e80>) 對照單一經驗邊界的觀測動機。

## 參考文獻

[1] Barron K. Nguyen, Laura K. Schaefer 等. An Evolving Cosmic Shoreline and Sandbar Bounding the Rocky Airless Valley. 2026. The Astrophysical Journal Letters 期刊論文. https://doi.org/10.3847/2041-8213/ae9743
DOI: 10.3847/2041-8213/ae9743
查核範圍：讀兩道邊界及潮汐維持熔融的條件。

[2] Stanford University. Why some planets have theory-defying atmospheres - Stanford Doerr School of Sustainability. 2026. 機構研究介紹. https://sustainability.stanford.edu/news/why-some-planets-have-theory-defying-atmospheres/
DOI: 未提供
查核範圍：核對團隊及岩漿海解釋。

[3] Barron K. Nguyen, Laura K. Schaefer 等. An Evolving Cosmic Shoreline and Sandbar Bounding the Rocky Airless Valley. 2026. 作者稿. https://arxiv.org/html/2608.23912v1
DOI: 未提供
查核範圍：查式一至四的飽和比、持續時間與衰減指數。

[4] Kevin J. Zahnle, David C. Catling. The Cosmic Shoreline: The Evidence that Escape Determines which Planets Have Atmospheres, and What This May Mean for Proxima Centauri B. 2017. ApJ 前期研究. https://doi.org/10.3847/1538-4357/aa6e80
DOI: 10.3847/1538-4357/aa6e80
查核範圍：對照單一經驗邊界的觀測動機。


---

# 事件總數比背景多，為何暗物質的最佳擬合仍是零？

Dark Matter Search Results from 4.2 Tonne-Years of Exposure of the LUX-ZEPLIN (LZ) Experiment

學門：P08, E05, M06
機構：史丹佛大學
關係：LZ 合作團隊含史丹佛 KIPAC 與 SLAC，期刊作者名單列多機構共同成果。
機構 ni2026-021：LZ 合作團隊含史丹佛 KIPAC 與 SLAC，期刊作者名單列多機構共同成果。 [1](<https://doi.org/10.1103/4dyc-z8zf>) [2](<https://www6.slac.stanford.edu/news/2024-08-28-lz-experiment-sets-new-record-search-dark-matter>)
狀態：已核算表一總量差距及近似標準化殘差。
查核：2026-12-06

## 研究問題

總數偏高就應得到正訊號嗎？

液氙每筆交互作用提供光與電荷訊息。若多出的事件落在背景占優勢的位置，總數略高仍可與零訊號相容。讀表一時要先把新資料與合併曝光分開。

## 前沿意義

極弱訊號受背景形狀及校正不確定性限制。只用事件總量會抹去最能區分兩種反沖的資訊。

## 先備理論

- 卜瓦松過程
- 概似比
- 核反沖

## 形式系統

```text
ℓ=−(s+b)+Σᵢ ln[s f(xᵢ)+b g(xᵢ)]
```

- s、b 為預期訊號、背景數，f、g 為正規化形狀。
- x 為事件觀測向量。

假設：
- 示意單組資料。
- 實際需多組分與外部約束。

每筆事件的作用由局部密度比決定。

## 核心理論推導

### 1. 只看總數

```text
N=1220，b₀=1210±91
```

表一的預期值對應 3.3 噸年新資料。 [3](<https://arxiv.org/abs/2410.17036>)

成立條件：使用擬合前預期。

### 2. 估算偏離

```text
z≈(N−b₀)/√(b₀+91²)≈0.103
```

把計數與獨立背景預估的變異相加，十筆差距很小。 [3](<https://arxiv.org/abs/2410.17036>)

成立條件：高計數常態近似，僅作量級診斷。

### 3. 保留形狀

```text
λ(x)=sf(x)+bg(x)
```

把各小格獨立計數的概似相乘，再令格寬趨零，得到延伸概似。 [3](<https://arxiv.org/abs/2410.17036>)

成立條件：事件獨立，各密度積分為一。

### 4. 檢查邊界斜率

```text
∂ℓ/∂s(0)=−1+Σ f(xᵢ)/(bg(xᵢ))
```

若斜率非正，固定背景下的凹函數在 s≥0 的最大值就在零。 [3](<https://arxiv.org/abs/2410.17036>)

成立條件：樣本處 g>0。

### 5. 剖除干擾參數

```text
qσ=−2 ln[L(σ,θ̂σ)/L(σ̂,θ̂)]
```

逐質量把截面 σ 映成訊號數，再重新最佳化背景 θ。 [1](<https://doi.org/10.1103/4dyc-z8zf>) [3](<https://arxiv.org/abs/2410.17036>)

成立條件：正式區間還需校準抽樣分布並施加檢驗力限制。

## 證據與結果

新資料表一最佳擬合總期望為 1203，觀察 1220。 [3](<https://arxiv.org/abs/2410.17036>)

證據閱讀範圍：full-text
限制：受約束擬合不必等於觀察總數。

作者稿合併 4.2 噸年，自旋無關上限最低約 2.1×10⁻⁴⁸ cm²，出現在 36 GeV/c²。 [3](<https://arxiv.org/abs/2410.17036>)

證據閱讀範圍：full-text
限制：90% 信賴上限依暗暈與散射假設，無法由表一直接算出。

## 方法

- 液氙雙訊號
- 延伸概似
- 限制曲線

## 未解問題

- 把六組合併成一組後，中位預期上限損失多少？（編輯延伸提案）[1](<https://doi.org/10.1103/4dyc-z8zf>) [3](<https://arxiv.org/abs/2410.17036>)
- 背景尾端的形狀擾動會使哪些質量的區間覆蓋率偏低？（編輯延伸提案）[1](<https://doi.org/10.1103/4dyc-z8zf>) [3](<https://arxiv.org/abs/2410.17036>)

## 重現研究設計：量化事件形狀的資訊增益

輸入：表一與各類事件模板，若無完整模板須標模擬

1. 固定質量
2. 產生分組模擬
3. 比較合併和分組概似
4. 以多次抽樣檢查覆蓋

基線：單箱計數模型

診斷：
- 邊界解比例
- 覆蓋率

交付：
- 上限分布
- 模板敏感度表

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。
範圍：已核算表一總量差距及近似標準化殘差。未重建合作團隊的信賴區間。
預期用途：分開曝光增加和分類資訊的貢獻。

## 已執行的數值核對

已核算表一總量差距及近似標準化殘差。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-020/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-020/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1103/4dyc-z8zf>) 讀合併曝光的質量依賴上限。
- [2](<https://www6.slac.stanford.edu/news/2024-08-28-lz-experiment-sets-new-record-search-dark-matter>) 核對 SLAC 參與及首次公布時間，數字依論文。
- [3](<https://arxiv.org/abs/2410.17036>) 核對表一 WS2024 背景與圖五合併限制。
- [4](<https://doi.org/10.1103/PhysRevLett.131.041002>) 確認合併樣本含早期資料，避免當成獨立實驗。

## 參考文獻

[1] J. Aalbers, D. S. Akerib 等. Dark Matter Search Results from 4.2 Tonne-Years of Exposure of the LUX-ZEPLIN (LZ) Experiment. 2025. Physical Review Letters 期刊論文. https://doi.org/10.1103/4dyc-z8zf
DOI: 10.1103/4dyc-z8zf
查核範圍：讀合併曝光的質量依賴上限。

[2] SLAC. LZ experiment sets new record in search for dark matter. 2024. 機構研究介紹. https://www6.slac.stanford.edu/news/2024-08-28-lz-experiment-sets-new-record-search-dark-matter
DOI: 未提供
查核範圍：核對 SLAC 參與及首次公布時間，數字依論文。

[3] J. Aalbers, D. S. Akerib 等. Dark Matter Search Results from 4.2 Tonne-Years of Exposure of the LUX-ZEPLIN (LZ) Experiment. 2024. 合作團隊作者稿. https://arxiv.org/abs/2410.17036
DOI: 10.48550/arXiv.2410.17036
查核範圍：核對表一 WS2024 背景與圖五合併限制。

[4] J. Aalbers 等. First Dark Matter Search Results from the LUX-ZEPLIN (LZ) Experiment. 2023. PRL 早期曝光. https://doi.org/10.1103/PhysRevLett.131.041002
DOI: 10.1103/PhysRevLett.131.041002
查核範圍：確認合併樣本含早期資料，避免當成獨立實驗。


---

# 電池沒有短路，內部仍可能長滿枝晶嗎？

Dendrite initiation and deflection in biaxially stressed solid electrolytes

學門：C05, P01, C03
機構：史丹佛大學
關係：Cui 等署名史丹佛機械工程與 SLAC–Stanford Battery Center 等單位。
機構 ni2026-021：Cui 等署名史丹佛機械工程與 SLAC–Stanford Battery Center 等單位。 [1](<https://doi.org/10.1038/s41586-026-10734-x>) [2](<https://www6.slac.stanford.edu/news/2026-08-28-giving-solid-state-batteries-squeeze-keeps-them-short-circuiting>)
狀態：已按補充圖 S21 核算理想通電時間與初段電量。
查核：2026-12-06

## 研究問題

無短路如何與大量枝晶並存？

雙軸壓縮改變裂隙容易張開的方向。石榴石電解質內可以出現大量橫向枝晶而未形成跨厚度導通，讓研究者有機會追蹤長循環後內部沉積的位置。

## 前沿意義

若以短路時間代替成核時間，會把方向改變誤判為成核減少。分別觀察起點、取向與連通性可檢驗這兩種解釋。

## 先備理論

- 應力張量
- 線彈性斷裂
- 電流積分

## 形式系統

```text
σₙ=nᵀσn=−p sin²θ
```

- p 為正的面內壓力，θ 是裂面法向 n 與厚度軸夾角。
- 張力為正。

假設：
- 均勻等雙軸平面應力。
- 忽略殘應力和局部孔隙集中。

法向沿厚度的裂面受到最少閉合力，對應沿面內展開。

## 核心理論推導

### 1. 建立方向座標

```text
σ=diag(−p,−p,0)
```

把厚度設為 z，兩個橫向主應力相同。 [1](<https://doi.org/10.1038/s41586-026-10734-x>) [4](<https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-10734-x/MediaObjects/41586_2026_10734_MOESM1_ESM.pdf>)

成立條件：教學理想化，省略堆疊壓力。

### 2. 投影閉合力

```text
σₙ=−p(1−n_z²)
```

垂直裂面承受完整閉合力，水平裂面在此模型下不受面內壓力閉合。 [1](<https://doi.org/10.1038/s41586-026-10734-x>) [4](<https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-10734-x/MediaObjects/41586_2026_10734_MOESM1_ESM.pdf>)

成立條件：n 是單位向量。

### 3. 估張開驅動

```text
KⅠ≈Y max(0,P+σₙ)√(πa)
```

內壓 P 與法向牽引相加。等長裂縫 a 在不同方向可跨過不同成長門檻。 [1](<https://doi.org/10.1038/s41586-026-10734-x>) [4](<https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-10734-x/MediaObjects/41586_2026_10734_MOESM1_ESM.pdf>)

成立條件：同幾何因子 Y，忽略剪切。

### 4. 對齊電量尺度

```text
Δt=3600q/j
```

圖 S21 末階半循環 q=1 mAh/cm²、j=100 mA/cm²，理想通電 36 秒。 [4](<https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-10734-x/MediaObjects/41586_2026_10734_MOESM1_ESM.pdf>)

成立條件：恆流，扣除休止。

### 5. 重算初段累積量

```text
Q=3×100×2×0.05=30 mAh/cm²
```

三段各百個完整循環，來回都計入絕對通量。 [4](<https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-10734-x/MediaObjects/41586_2026_10734_MOESM1_ESM.pdf>)

成立條件：只算 S21a 最初三段，淨轉移另計。

## 證據與結果

作者在受壓樣本觀察枝晶轉向，極端循環後在晶界交點和孔隙看到孤立沉積。 [1](<https://doi.org/10.1038/s41586-026-10734-x>)

證據閱讀範圍：abstract
限制：材料與載荷特定，不能外推所有電解質。

圖 S16 展示 130 MPa 樣本傾斜枝晶，S21 記錄 330 MPa 樣本分階循環。 [4](<https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-10734-x/MediaObjects/41586_2026_10734_MOESM1_ESM.pdf>)

證據閱讀範圍：full-text
限制：兩圖條件不完全相同，不能單憑兩點擬合臨界壓力。

## 方法

- 雙軸應力投影
- 截面顯微分析
- 電量積分

## 未解問題

- 控制累積電量後，連通率和起點密度何者對應力最敏感？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-026-10734-x>) [4](<https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-10734-x/MediaObjects/41586_2026_10734_MOESM1_ESM.pdf>)
- 三維連通分析會把多少看似孤立的沉積重新判為表面延伸？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-026-10734-x>) [4](<https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-10734-x/MediaObjects/41586_2026_10734_MOESM1_ESM.pdf>)

## 重現研究設計：比較方向與連通性

輸入：補充截面、循環曲線及有條件取得的三維分割

1. 積分絕對電流
2. 按電量配對影像
3. 盲標起點和角度
4. 對照三維連通

基線：按循環次數直接比較

診斷：
- 標註一致率
- 切面方向敏感度

交付：
- 角度分布
- 連通率對電量圖

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。
範圍：已按補充圖 S21 核算理想通電時間與初段電量。未重新分割顯微影像。
預期用途：把傳播方向與成核數目的效應拆開。

## 已執行的數值核對

已按補充圖 S21 核算理想通電時間與初段電量。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-021/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-021/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41586-026-10734-x>) 讀摘要的內部起點證據及材料範圍，數據依補充圖。
- [2](<https://www6.slac.stanford.edu/news/2026-08-28-giving-solid-state-batteries-squeeze-keeps-them-short-circuiting>) 核對史丹佛合作與受壓方向。
- [3](<https://doi.org/10.5281/zenodo.20373114>) 查作者封存的圖表資料及可用檔案。
- [4](<https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-10734-x/MediaObjects/41586_2026_10734_MOESM1_ESM.pdf>) 實讀圖 S16 的傾斜截面和 S21 的階梯循環圖說。

## 參考文獻

[1] Teng Cui, Sunny Wang 等. Dendrite initiation and deflection in biaxially stressed solid electrolytes. 2026. Nature 期刊論文. https://doi.org/10.1038/s41586-026-10734-x
DOI: 10.1038/s41586-026-10734-x
查核範圍：讀摘要的內部起點證據及材料範圍，數據依補充圖。

[2] SLAC. Giving solid-state batteries a squeeze keeps them from short-circuiting. 2026. 機構研究介紹. https://www6.slac.stanford.edu/news/2026-08-28-giving-solid-state-batteries-squeeze-keeps-them-short-circuiting
DOI: 未提供
查核範圍：核對史丹佛合作與受壓方向。

[3] Cui, Teng 等. Dendrite initiation and deflection in biaxially stressed solid electrolytes. 2026. 作者公開資料紀錄. https://doi.org/10.5281/zenodo.20373114
DOI: 10.5281/zenodo.20373114
查核範圍：查作者封存的圖表資料及可用檔案。

[4] Teng Cui, Sunny Wang 等. Supplementary information — biaxially stressed solid electrolytes. 2026. 期刊補充材料. https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-10734-x/MediaObjects/41586_2026_10734_MOESM1_ESM.pdf
DOI: 未提供
查核範圍：實讀圖 S16 的傾斜截面和 S21 的階梯循環圖說。


---

# 把激子分給兩個分量，轉變溫度為何約減半？

Two-component exciton condensates in an electron–hole bilayer

學門：P07, P05, P04
機構：加州大學柏克萊分校
關係：Qi 等署名柏克萊物理系與勞倫斯柏克萊國家實驗室。
機構 ni2026-025：Qi 等署名柏克萊物理系與勞倫斯柏克萊國家實驗室。 [1](<https://doi.org/10.1038/s41586-026-10636-y>) [2](<https://physics.berkeley.edu/news/scientists-reveal-hidden-structure-quantum-fluid>)
狀態：已用作者稿式一重算單、雙分量溫標。
查核：2026-12-06

## 研究問題

轉變溫度減半就能證明兩分量嗎？

電子與電洞分居兩層，配對後仍有不同自旋與谷組合。光學偏振隨磁場的相變配合密度掃描，支持兩分量凝聚。低密度相界提供一個可計算的交叉檢查。

## 前沿意義

激子可在相位失序後繼續束縛。比較單分量與雙分量的相位剛度，能把配對能與集體相干分開。

## 先備理論

- 二維相位場
- 渦旋解縛
- 量子統計

## 形式系統

```text
kBT≈1.3ℏ²n/(gm)
```

- n 為總面密度，m 為激子質量。
- g 是等佔據分量數。

假設：
- 低密度近似。
- 忽略分量間鎖相對剛度的修正。

數值係數取作者引用的稀薄氣體估計，無法只靠量綱固定。

## 核心理論推導

### 1. 算相位梯度成本

```text
E/A=ℏ²nₛ(∇φ)²/(2m)
```

由超流速度 ℏ∇φ/m 代入動能，得剛度尺度。 [3](<https://arxiv.org/pdf/2603.15443>)

成立條件：緩變相位，nₛ 為單分量超流密度。

### 2. 引入渦旋條件

```text
kBT=πℏ²nₛ(T⁻)/(2m)
```

BKT 普適跳躍用轉變前的重整化剛度。 [3](<https://arxiv.org/pdf/2603.15443>)

成立條件：單一獨立相位自由度。

### 3. 換成可量密度

```text
kBT₁≈1.3ℏ²n/m
```

作者採用的稀薄氣體係數已包含總密度與超流密度差異。 [3](<https://arxiv.org/pdf/2603.15443>)

成立條件：此為近似輸入。

### 4. 分配粒子

```text
n₁=n₂=n/2 ⇒ T₂≈T₁/2
```

兩個等質量分量各有一半相位剛度尺度。 [3](<https://arxiv.org/pdf/2603.15443>)

成立條件：等佔據且轉變近似同步。

### 5. 測試外推

```text
n=5×10¹⁵ m⁻² ⇒ T₁≈5.75 K，T₂≈2.87 K
```

以自由電子質量代入，雙分量估值仍超過實測相界頂端約 1.8 K。 [3](<https://arxiv.org/pdf/2603.15443>)

成立條件：此密度已超出圖四低密度吻合區，刻意用作外推檢查。

## 證據與結果

作者稿圖四的雙分量斜率在低於約 0.2×10¹² cm⁻² 時吻合較好。 [3](<https://arxiv.org/pdf/2603.15443>)

證據閱讀範圍：full-text
限制：斜率也受質量不確定性影響。

升高密度後相界轉為次線性，靠近莫特區最高約 1.8 K。 [3](<https://arxiv.org/pdf/2603.15443>)

證據閱讀範圍：full-text
限制：失去相干不必伴隨配對瓦解。

## 方法

- 磁圓二色性
- 雙層載子調控
- 相界尺度擬合

## 未解問題

- 獨立量測有效質量後，低密度斜率能多強地排除單分量？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-026-10636-y>) [3](<https://arxiv.org/pdf/2603.15443>)
- 輕微打破兩分量等佔據，偏振導數會出現兩個可分辨的溫度轉折嗎？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-026-10636-y>) [3](<https://arxiv.org/pdf/2603.15443>)

## 重現研究設計：重建稀薄端相界

輸入：圖四溫度掃描與密度校正

1. 擷取各密度偏振曲線
2. 以分段回歸求轉折
3. 限稀薄端比較兩斜率
4. 逐步提高截斷密度

基線：單分量固定斜率

診斷：
- 擬合窗漂移
- 有效質量敏感度

交付：
- 相界疊圖
- 斜率區間

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。
範圍：已用作者稿式一重算單、雙分量溫標。未重抽相界。
預期用途：找出等分近似何時開始高估。

## 已執行的數值核對

已用作者稿式一重算單、雙分量溫標。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-022/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-022/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41586-026-10636-y>) 讀低場相、高場極化及相界判據。
- [2](<https://physics.berkeley.edu/news/scientists-reveal-hidden-structure-quantum-fluid>) 核對柏克萊光學團隊。
- [3](<https://arxiv.org/pdf/2603.15443>) 查式一和圖四的質量、密度及兩條尺度。
- [4](<https://newscenter.lbl.gov/2026/08/04/scientists-reveal-hidden-structure-of-a-quantum-fluid/>) 交叉確認雙層結構和實驗分工。

## 參考文獻

[1] Ruishi Qi, Qize Li 等. Two-component exciton condensates in an electron–hole bilayer. 2026. Nature 期刊論文. https://doi.org/10.1038/s41586-026-10636-y
DOI: 10.1038/s41586-026-10636-y
查核範圍：讀低場相、高場極化及相界判據。

[2] UC Berkeley. Scientists Reveal Hidden Structure of a Quantum Fluid. 2026. 機構研究介紹. https://physics.berkeley.edu/news/scientists-reveal-hidden-structure-quantum-fluid
DOI: 未提供
查核範圍：核對柏克萊光學團隊。

[3] Ruishi Qi, Qize Li 等. Observation of two-component exciton condensates in an excitonic insulator. 2026. 作者稿，篇名與期刊稍異. https://arxiv.org/pdf/2603.15443
DOI: 未提供
查核範圍：查式一和圖四的質量、密度及兩條尺度。

[4] Lawrence Berkeley National Laboratory. Scientists Reveal Hidden Structure of a Quantum Fluid. 2026. 共同機構報導. https://newscenter.lbl.gov/2026/08/04/scientists-reveal-hidden-structure-of-a-quantum-fluid/
DOI: 未提供
查核範圍：交叉確認雙層結構和實驗分工。


---

# 只亮數週的 AT 2024wpp，能量帳如何超過 10⁵¹ erg？

The Most Luminous Known Fast Blue Optical Transient AT 2024wpp: Unprecedented Evolution and Properties in the Ultraviolet to the Near-infrared

學門：E05, P04, M06
機構：加州大學柏克萊分校
關係：LeBaron、Margutti 等列柏克萊天文系及暫現源研究中心。
機構 ni2026-025：LeBaron、Margutti 等列柏克萊天文系及暫現源研究中心。 [1](<https://doi.org/10.3847/2041-8213/ae2910>) [2](<https://news.berkeley.edu/2025/12/16/whats-powering-these-mysterious-bright-blue-cosmic-flashes-astronomers-find-a-clue/>)
狀態：已重算作者稿表一能量差、占比與平均光度。
查核：2026-12-06

## 研究問題

把表一兩個分量相加就精確等於引擎能量嗎？

亮度峰值無法代替輻射總能。作者把紫外到近紅外的熱連續譜與軟 X 光分列，在共同時間窗估計能量。讀表一會遇到一個值得保留的小差額。

## 前沿意義

用不同測光組合、時間插值與吸收修正，可能改變推定的能量來源。先核對定義和積分，再討論中心引擎。

## 先備理論

- 黑體輻射
- 光度距離
- 數值積分

## 形式系統

```text
E=∫₂⁴⁵(L熱+L軟X)dt
```

- L 為源端光度，標示端點以日計。
- E 以 erg 計，積分須換秒。

假設：
- 採各向同性等效光度。
- 兩分量能帶及吸收修正要一致。

這是指定時間窗的輻射帳，機械動能和未觀測輻射另計。

## 核心理論推導

### 1. 反演光球

```text
L熱=4πR²σT⁴
```

多色測光給色溫 T 與有效半徑 R，溫度誤差以四次方進入。 [3](<https://arxiv.org/html/2509.00951v1>)

成立條件：球對稱黑體近似。

### 2. 固定時鐘

```text
dt源=dt觀/(1+z)
```

時間膨脹必須在積分前處理，已校正的時標勿重除。 [3](<https://arxiv.org/html/2509.00951v1>)

成立條件：採單一源紅移 z。

### 3. 對齊頻段

```text
L引擎=L軟X+L_UVOIR
```

圖八以 0.3–10 keV 軟 X 光加熱連續譜定義觀測代理。 [3](<https://arxiv.org/html/2509.00951v1>)

成立條件：不能再加包含同一能帶的寬頻 X 光。

### 4. 檢查表列差額

```text
1.11+0.028=1.138，1.15−1.138=0.012
```

以 10⁵¹ erg 計，Swift 單獨黑體與軟 X 光相加略低於表列引擎值。 [3](<https://arxiv.org/html/2509.00951v1>)

成立條件：只比較刊列中心值，尚未確定差額來源。

### 5. 求窗平均

```text
⟨L⟩=1.15×10⁵¹/(43×86400)≈3.10×10⁴⁴ erg/s
```

短時窗內仍有極高平均光度，給能源模型一項積分限制。 [3](<https://arxiv.org/html/2509.00951v1>)

成立條件：取表一 2 至 45 日。

## 證據與結果

作者稿表一軟 X 光約 2.8×10⁴⁹ erg，約占表列引擎總量 2.43%。 [3](<https://arxiv.org/html/2509.00951v1>)

證據閱讀範圍：full-text
限制：不可據此排除被吸收再處理的高能輻射。

表列引擎能量約 1.15×10⁵¹ erg，已超過十的五十一次方。 [3](<https://arxiv.org/html/2509.00951v1>)

證據閱讀範圍：full-text
限制：各列共用測光，差額顯著性不能用獨立誤差假設判斷。

## 方法

- 多波段測光
- 黑體擬合
- 能量積分

## 未解問題

- 固定同一組時間節點後，Swift 單獨擬合與完整測光能解釋多少差額？（編輯延伸提案）[1](<https://doi.org/10.3847/2041-8213/ae2910>) [3](<https://arxiv.org/html/2509.00951v1>)
- 容許非球形光球時，總能下限對視角多敏感？（編輯延伸提案）[1](<https://doi.org/10.3847/2041-8213/ae2910>) [3](<https://arxiv.org/html/2509.00951v1>)

## 重現研究設計：稽核表一積分

輸入：圖五和圖八測光、紅移及消光

1. 標準化源端時標
2. 分別擬合兩種黑體曲線
3. 同網格積分
4. 共同抽樣消光和距離

基線：表列中心值直接相加

診斷：
- 能帶重疊
- 時間空隙插值偏差

交付：
- 累積能量曲線
- 差額分解

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。
範圍：已重算作者稿表一能量差、占比與平均光度。差額原因待以原測光查證。
預期用途：列出差額能否由光度定義或積分網格解釋。

## 已執行的數值核對

已重算作者稿表一能量差、占比與平均光度。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-023/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-023/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.3847/2041-8213/ae2910>) 讀快速衰減、黑體半徑與能源限制。
- [2](<https://news.berkeley.edu/2025/12/16/whats-powering-these-mysterious-bright-blue-cosmic-flashes-astronomers-find-a-clue/>) 核對柏克萊團隊與多波段合作。
- [3](<https://arxiv.org/html/2509.00951v1>) 讀圖五、圖八與表一，保留 Swift-only 標籤。
- [4](<https://doi.org/10.3847/2041-8213/ae0b4d>) 查高能和射電觀測，避免重算相同光子。

## 參考文獻

[1] Natalie LeBaron, Raffaella Margutti 等. The Most Luminous Known Fast Blue Optical Transient AT 2024wpp: Unprecedented Evolution and Properties in the Ultraviolet to the Near-infrared. 2026. The Astrophysical Journal Letters 期刊論文. https://doi.org/10.3847/2041-8213/ae2910
DOI: 10.3847/2041-8213/ae2910
查核範圍：讀快速衰減、黑體半徑與能源限制。

[2] UC Berkeley. What's powering these mysterious, bright blue cosmic flashes? Astronomers find a clue. - Berkeley News. 2025. 機構研究介紹. https://news.berkeley.edu/2025/12/16/whats-powering-these-mysterious-bright-blue-cosmic-flashes-astronomers-find-a-clue/
DOI: 未提供
查核範圍：核對柏克萊團隊與多波段合作。

[3] Natalie LeBaron, Raffaella Margutti 等. The Most Luminous Known Fast Blue Optical Transient AT 2024wpp: Unprecedented Evolution and Properties in the Ultraviolet to the Near-infrared. 2025. 作者稿第一版. https://arxiv.org/html/2509.00951v1
DOI: 未提供
查核範圍：讀圖五、圖八與表一，保留 Swift-only 標籤。

[4] Nayana A. J., Raffaella Margutti 等. The Most Luminous Known Fast Blue Optical Transient AT 2024wpp: Unprecedented Evolution and Properties in the X-Rays and Radio. 2025. ApJL 配套論文. https://doi.org/10.3847/2041-8213/ae0b4d
DOI: 10.3847/2041-8213/ae0b4d
查核範圍：查高能和射電觀測，避免重算相同光子。


---

# 一個金屬中心能產生接近二的 Hill 斜率嗎？

Multigas adsorption with single-site cooperativity in a metal–organic framework

學門：C03, C05, P04
機構：加州大學柏克萊分校
關係：Carsch 等的跨機構研究包含柏克萊化學團隊與勞倫斯柏克萊國家實驗室。
機構 ni2026-025：Carsch 等的跨機構研究包含柏克萊化學團隊與勞倫斯柏克萊國家實驗室。 [1](<https://doi.org/10.1126/science.ady2607>) [2](<https://chemistry.berkeley.edu/news/breakthrough-material-captures-industrial-gases-twice-efficiently>)
狀態：已由論文擬合值推算條件式單佔比例及雙佔容量對應的中心密度。
查核：2026-12-06

## 研究問題

Hill 係數 1.8 表示一個位點裝 1.8 顆嗎？

CoMe-MFU-4l 的強位點等溫線有陡峭轉折。把一個中心分成空、單佔、雙佔三態，就能問第二次結合是否受第一次促進，並預測單佔中間態在轉折處應有多少。

## 前沿意義

經驗 Hill 曲線和逐次結合模型都能擬合資料。要區分機制，可另測中間態占比，讓光譜提供獨立限制。

## 先備理論

- 巨正則系綜
- 平衡常數
- 對數導數

## 形式系統

```text
Z=1+K₁a+K₁K₂a²
```

- a 為無因次活度，K₁、K₂ 為含簡併度的逐次平衡常數。
- θ 為平均佔據除以二。

假設：
- 單一均質強位點。
- 先扣弱吸附背景，忽略跨位點交互作用。

中間項權重愈小，轉折愈接近空與雙佔之間的切換。

## 核心理論推導

### 1. 求平均佔據

```text
2θ=∂lnZ/∂ln a
```

微分會把每個權重乘上分子數，再以 Z 正規化。 [3](<https://perssongroup.lbl.gov/papers/carsch-et-al-2025-science.pdf>) [5](<https://www.montana.edu/stadiegroup/documents/OOTSI.pdf>)

成立條件：最多兩顆。

### 2. 定位半滿點

```text
θ=1/2 ⇒ K₁K₂a²=1
```

平均一顆要求空態與雙佔等機率，單佔機率仍未知。 [3](<https://perssongroup.lbl.gov/papers/carsch-et-al-2025-science.pdf>) [5](<https://www.montana.edu/stadiegroup/documents/OOTSI.pdf>)

成立條件：三態模型。

### 3. 轉成變異

```text
∂(2θ)/∂ln a=Var(N)
```

第二次微分給粒子數漲落，空與雙佔交替會增大漲落。 [3](<https://perssongroup.lbl.gov/papers/carsch-et-al-2025-science.pdf>) [5](<https://www.montana.edu/stadiegroup/documents/OOTSI.pdf>)

成立條件：固定溫度與結合常數。

### 4. 求局部斜率

```text
nH=∂ln[θ/(1−θ)]/∂ln a=2Var(N)=2(1−p₁)
```

在半滿點，只有空與雙佔對偏離均值一顆的平方有貢獻。 [3](<https://perssongroup.lbl.gov/papers/carsch-et-al-2025-science.pdf>) [5](<https://www.montana.edu/stadiegroup/documents/OOTSI.pdf>)

成立條件：p₁ 為單佔機率。

### 5. 反推可檢驗數字

```text
p₁≈1−1.8/2=0.10
```

若全域擬合斜率可近似局部斜率，半滿時單佔約一成，可用獨立光譜檢查。 [3](<https://perssongroup.lbl.gov/papers/carsch-et-al-2025-science.pdf>)

成立條件：編者推論，非實測物種比例。

## 證據與結果

作者報告強位點 Hill 係數 1.8，飽和量 5.70 mmol/g。 [3](<https://perssongroup.lbl.gov/papers/carsch-et-al-2025-science.pdf>)

證據閱讀範圍：full-text
限制：經驗斜率並非粒子數。

逐次結合模型也能解釋等溫線，作者另以光譜支持反應次序。 [3](<https://perssongroup.lbl.gov/papers/carsch-et-al-2025-science.pdf>)

證據閱讀範圍：full-text
限制：多種位點混合會改變局部斜率與物種比例的關係。

## 方法

- 配分函數
- 等溫線比較
- 光譜物種判別

## 未解問題

- 以光譜獨立估算的單佔占比，與斜率推論相容嗎？（編輯延伸提案）[1](<https://doi.org/10.1126/science.ady2607>) [3](<https://perssongroup.lbl.gov/papers/carsch-et-al-2025-science.pdf>)
- 允許結合能分布後，逐次模型對留出溫度的預測是否仍較佳？（編輯延伸提案）[1](<https://doi.org/10.1126/science.ady2607>) [3](<https://perssongroup.lbl.gov/papers/carsch-et-al-2025-science.pdf>)

## 重現研究設計：用等溫線預測物種比例

輸入：圖二資料點和圖 S9 擬合參數

1. 擷取強位點曲線
2. 聯合擬合弱背景
3. 求半滿局部斜率
4. 以光譜分量交叉檢查

基線：Hill 經驗式

診斷：
- 背景敏感度
- 溫度留出誤差

交付：
- 物種比例曲線
- 斜率區間

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。
範圍：已由論文擬合值推算條件式單佔比例及雙佔容量對應的中心密度。未重擬光譜。
預期用途：找出不同機制預測分歧最大的佔據區。

## 已執行的數值核對

已由論文擬合值推算條件式單佔比例及雙佔容量對應的中心密度。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-024/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-024/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1126/science.ady2607>) 讀可逆協同作用與不同氣體的對照。
- [2](<https://chemistry.berkeley.edu/news/breakthrough-material-captures-industrial-gases-twice-efficiently>) 核對柏克萊化學團隊與材料名稱。
- [3](<https://perssongroup.lbl.gov/papers/carsch-et-al-2025-science.pdf>) 讀圖二、等溫線擬合段及圖四的自由能解釋。
- [4](<https://www.nist.gov/publications/multigas-adsorption-single-site-cooperativity-metal-organic-framework>) 核對作者、化學證據與出版資訊。
- [5](<https://www.montana.edu/stadiegroup/documents/OOTSI.pdf>) 查第三節統計力學、圖 S9 和表 S3 的替代擬合。

## 參考文獻

[1] Kurtis M. Carsch, Henry Z. H. Jiang 等. Multigas adsorption with single-site cooperativity in a metal–organic framework. 2025. Science 期刊論文. https://doi.org/10.1126/science.ady2607
DOI: 10.1126/science.ady2607
查核範圍：讀可逆協同作用與不同氣體的對照。

[2] UC Berkeley. Breakthrough material captures industrial gases twice as efficiently. 2025. 機構研究介紹. https://chemistry.berkeley.edu/news/breakthrough-material-captures-industrial-gases-twice-efficiently
DOI: 未提供
查核範圍：核對柏克萊化學團隊與材料名稱。

[3] Kurtis M. Carsch, Henry Z. H. Jiang 等. Multigas adsorption with single-site cooperativity in a metal–organic framework. 2025. 研究團隊典藏全文. https://perssongroup.lbl.gov/papers/carsch-et-al-2025-science.pdf
DOI: 10.1126/science.ady2607
查核範圍：讀圖二、等溫線擬合段及圖四的自由能解釋。

[4] NIST. Multigas adsorption with single-site cooperativity in a metal–organic framework. 2025. 合作機構書目與摘要. https://www.nist.gov/publications/multigas-adsorption-single-site-cooperativity-metal-organic-framework
DOI: 未提供
查核範圍：核對作者、化學證據與出版資訊。

[5] Kurtis M. Carsch, Henry Z. H. Jiang 等. Supplementary materials — single-site cooperativity. 2025. 補充材料. https://www.montana.edu/stadiegroup/documents/OOTSI.pdf
DOI: 未提供
查核範圍：查第三節統計力學、圖 S9 和表 S3 的替代擬合。


---

# 沙漠夜間吸入二氧化碳，隔天還留得住嗎？

Thermally driven CO2 adsorption/desorption and its effect on soil respiration

學門：E03, X04, C03
機構：加州大學柏克萊分校
關係：Abramova 等署名柏克萊環境科學、政策與管理系，整合莫哈維沙漠監測與礦物資料。
機構 ni2026-025：Abramova 等署名柏克萊環境科學、政策與管理系，整合莫哈維沙漠監測與礦物資料。 [1](<https://doi.org/10.1126/sciadv.aed9979>) [2](<https://vcresearch.berkeley.edu/news/uc-berkeley-scientists-find-carbon-cycle-hiding-desert-minerals>)
狀態：已核算圖三容量的碳質量換算及兩種材料的量級比。
查核：2026-12-06

## 研究問題

夜間負通量能當成長期碳匯嗎？

乾土冷卻時礦物表面可暫存二氧化碳，升溫後再釋出。把各深度的吸附庫存變化與上下邊界通量同時記帳，便能檢查夜間負通量是否需要額外的生物吸收。

## 前沿意義

溫度和濃度波動隨深度延遲，造成同溫異通量的迴圈。漏掉暫存項會讓生物呼吸的溫度敏感度出現偏差。

## 先備理論

- 控制體積
- 吸附等溫線
- 有限差分

## 形式系統

```text
F頂−F底=B−d(S+G)/dt
```

- 兩通量均以上向為正，B 是層內淨產生。
- S、G 是每平方米吸附與氣相庫存。

假設：
- 忽略側向輸送和溶解庫。
- 聚焦乾土。

當吸附增加快於生物產生與底部輸入，表面通量可轉負。

## 核心理論推導

### 1. 離散深度

```text
S=ΣρᵢΔzᵢ q(Tᵢ,pᵢ)
```

乾土體積密度乘厚度給面積上的乾質量，再乘單位質量吸附量。 [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13600216/>)

成立條件：各層以代表溫壓近似。

### 2. 分開驅動

```text
dq/dt=q_T Ṫ+q_p ṗ
```

降溫造成的吸附可被氣相分壓下降抵消。 [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13600216/>)

成立條件：局部接近平衡，含水率近固定。

### 3. 轉換容量

```text
1 μmol/g=1 mmol/kg≈12.011 mg C/kg
```

圖三跨約 70°C 的變化量換成碳質量，不能用 CO₂ 全分子量計碳。 [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13600216/>)

成立條件：僅為實驗溫跨容量。

### 4. 恢復方向

```text
F吸附貢獻≈−(S下一時−S此時)/3600
```

圖五為比較而翻轉吸附符號，庫存增加對向上通量是負貢獻。 [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13600216/>)

成立條件：每小時差分，以秒計。

### 5. 跨日閉合

```text
∫日(F頂−F底−B)dt=−Δ(S+G)
```

若日末氣相和表面庫存回到起點，暫存對全天積分相消。 [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13600216/>)

成立條件：相同起訖庫存須實測。

## 證據與結果

圖三約 0.2 kPa 下，莫哈維土樣約 1.2 μmol/g，蒙脫石可達約 6 μmol/g。 [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13600216/>)

證據閱讀範圍：full-text
限制：礦物組成、脫氣與含水狀態影響外推。

文中乾熱月份的吸附與通量散度比較報告 R²=0.78。 [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13600216/>)

證據閱讀範圍：full-text
限制：相關仍容許氣相儲存和生物項，雨後未納入該解釋。

## 方法

- 分層碳收支
- 等溫吸附
- 時序通量比較

## 未解問題

- 加入氣相庫存後，圖五的日內殘差還與升降溫方向相關嗎？（編輯延伸提案）[1](<https://doi.org/10.1126/sciadv.aed9979>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13600216/>)
- 以土壤濕度分層，乾季擬合在哪個含水範圍失去預測力？（編輯延伸提案）[1](<https://doi.org/10.1126/sciadv.aed9979>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13600216/>)

## 重現研究設計：重建零至二十五厘米的逐時收支

輸入：野外序列與等溫線

1. 對齊時區和深度
2. 內插溫壓及吸附量
3. 逐時差分並核對符號
4. 留出完整月份比較

基線：只用生物溫度響應

診斷：
- 跨日閉合誤差
- 降雨後殘差

交付：
- 逐時通量帳
- 日內遲滯圖

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。
範圍：已核算圖三容量的碳質量換算及兩種材料的量級比。未重建逐時通量或 R²。
預期用途：分辨日內暫存與跨日淨交換。

## 已執行的數值核對

已核算圖三容量的碳質量換算及兩種材料的量級比。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-025/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-025/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1126/sciadv.aed9979>) 讀乾熱月份的通量比較及雨後限制。
- [2](<https://vcresearch.berkeley.edu/news/uc-berkeley-scientists-find-carbon-cycle-hiding-desert-minerals>) 核對研究團隊、沙漠場址與研究問題。
- [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13600216/>) 查圖三容量、圖五符號及補圖 S16 所述擬合。
- [4](<https://www.hydroshare.org/resource/d01662d827f34170a5fd3589e468d06b/>) 依原文資料聲明追溯 2017–2019 年氣象和土壤感測序列。
- [5](<https://doi.org/10.5281/zenodo.19226405>) 依原文文獻 28 追溯吸附等溫線與表面積。

## 參考文獻

[1] Anna Abramova, Jennifer Mills 等. Thermally driven CO2 adsorption/desorption and its effect on soil respiration. 2026. Science Advances 期刊論文. https://doi.org/10.1126/sciadv.aed9979
DOI: 10.1126/sciadv.aed9979
查核範圍：讀乾熱月份的通量比較及雨後限制。

[2] UC Berkeley. UC Berkeley Scientists Find a Carbon Cycle Hiding in Desert Minerals. 2026. 機構研究介紹. https://vcresearch.berkeley.edu/news/uc-berkeley-scientists-find-carbon-cycle-hiding-desert-minerals
DOI: 未提供
查核範圍：核對研究團隊、沙漠場址與研究問題。

[3] Anna Abramova, Jennifer Mills 等. Thermally driven CO2 adsorption/desorption and its effect on soil respiration. 2026. PMC 開放全文. https://pmc.ncbi.nlm.nih.gov/articles/PMC13600216/
DOI: 10.1126/sciadv.aed9979
查核範圍：查圖三容量、圖五符號及補圖 S16 所述擬合。

[4] G. E. Maurer 等. MojaveCarbon Climosequence. 2019. HydroShare 野外資料. https://www.hydroshare.org/resource/d01662d827f34170a5fd3589e468d06b/
DOI: 未提供
查核範圍：依原文資料聲明追溯 2017–2019 年氣象和土壤感測序列。

[5] A. Abramova 等. Gas Adsorption Isotherms and BET Surface Area Data for the Mojave Desert Soils and Clays Minerals. 2026. Zenodo 實驗資料. https://doi.org/10.5281/zenodo.19226405
DOI: 10.5281/zenodo.19226405
查核範圍：依原文文獻 28 追溯吸附等溫線與表面積。


---

# 3I/ATLAS 的 0.1 瓦上限，在哪些條件下成立？

Breakthrough Listen Observations of 3I/ATLAS with the Green Bank Telescope at 1–12 GHz

學門：E05, X06, M06
機構：加州大學柏克萊分校
關係：柏克萊 Breakthrough Listen 團隊公開 Green Bank 觀測報告及各頻段資料。
機構 ni2026-025：柏克萊 Breakthrough Listen 團隊公開 Green Bank 觀測報告及各頻段資料。 [1](<https://doi.org/10.3847/2515-5172/ae3083>) [2](<https://seti.berkeley.edu/atlas/>)
狀態：已按式一與二核算理想效率下的功率範圍。
查核：2026-12-06

## 研究問題

能把 0.1 W 套到所有頻帶嗎？

望遠鏡對著星際天體和鄰近天空交替觀測，在 1–12 GHz 搜尋窄線。沒有留下可靠候選後，要把地球收到的最小積分通量換成天體距離上的等效各向同性功率。

## 前沿意義

同一個數字容易掩蓋接收頻段、積分時間與訊號型態。用原文兩端的系統等效流量密度計算，可看出摘要量級的適用範圍。

## 先備理論

- 輻射計方程
- 頻譜密度
- 反平方定律

## 形式系統

```text
P等效=4πd²·10⁻²⁶·q S系 √[Δν/(nτ)]/β
```

- d 是距離，q 是訊雜比門檻，S系 單位 Jy。
- Δν 是頻道寬，n 是偏振數，τ 是秒數，β 是效率。

假設：
- 未解析且持續的窄線。
- 噪聲獨立，略去頻帶邊緣差異。

換算後的瓦數是方向上通量的等效表達，並非直接量到源端總功率。

## 核心理論推導

### 1. 求頻道雜訊

```text
σ=S系/√(nτΔν)
```

獨立時間和偏振樣本的平均降低熱雜訊。 [3](<https://seti.berkeley.edu/atlas/Breakthrough_Listen_Observations_of_3I_Atlas_with_the_GBT.pdf>)

成立條件：白雜訊近似。

### 2. 轉成線積分

```text
F線=qσΔν/β
```

未解析線被整個頻道平均，須乘回頻道寬。 [3](<https://seti.berkeley.edu/atlas/Breakthrough_Listen_Observations_of_3I_Atlas_with_the_GBT.pdf>)

成立條件：β 包含頻率漂移損失。

### 3. 消去假設線寬

```text
S線=F線/δν線，P=4πd²S線δν線×10⁻²⁶
```

只要線未解析，換成積分功率後假設線寬相消。 [3](<https://seti.berkeley.edu/atlas/Breakthrough_Listen_Observations_of_3I_Atlas_with_the_GBT.pdf>)

成立條件：1 Jy=10⁻²⁶ W m⁻² Hz⁻¹。

### 4. 代入原文

```text
q=16，n=2，τ=300 s，Δν=2.8 Hz
```

每次指向單獨計時，不能把鄰近天區的時間也算進目標積分。 [3](<https://seti.berkeley.edu/atlas/Breakthrough_Listen_Observations_of_3I_Atlas_with_the_GBT.pdf>)

成立條件：依作者式一。

### 5. 檢查頻帶落差

```text
d=1.8 au，S系=10–15 Jy ⇒ P≈0.100–0.149 W
```

摘要的 0.1 W 對應較靈敏端，若 β 小於一，門檻按 1/β 增加。 [3](<https://seti.berkeley.edu/atlas/Breakthrough_Listen_Observations_of_3I_Atlas_with_the_GBT.pdf>)

成立條件：以 β=1 作理想核算。

## 證據與結果

天區交替篩選後有九個事件，作者檢視後均歸於射頻干擾。 [3](<https://seti.berkeley.edu/atlas/Breakthrough_Listen_Observations_of_3I_Atlas_with_the_GBT.pdf>)

證據閱讀範圍：full-text
限制：結論限於觀測時段及搜尋範圍。

報告以約 0.1 W 表達連續窄線的等效功率限制。 [1](<https://doi.org/10.3847/2515-5172/ae3083>) [3](<https://seti.berkeley.edu/atlas/Breakthrough_Listen_Observations_of_3I_Atlas_with_the_GBT.pdf>)

證據閱讀範圍：full-text
限制：間歇、寬頻或衰減嚴重的訊號需另算。

## 方法

- 射電頻譜
- 輻射計方程
- 天區交替觀測

## 未解問題

- 逐頻帶估計實際雜訊後，有多少有效頻寬達到摘要所列量級？（編輯延伸提案）[1](<https://doi.org/10.3847/2515-5172/ae3083>) [3](<https://seti.berkeley.edu/atlas/Breakthrough_Listen_Observations_of_3I_Atlas_with_the_GBT.pdf>)
- 若把間歇性納入時窗模型，單次訪問對重複短暫天文訊號的涵蓋率是多少？（編輯延伸提案）[1](<https://doi.org/10.3847/2515-5172/ae3083>) [3](<https://seti.berkeley.edu/atlas/Breakthrough_Listen_Observations_of_3I_Atlas_with_the_GBT.pdf>)

## 重現研究設計：重建逐頻帶靈敏度

輸入：GBT 公開頻譜與六次掃描標頭

1. 讀取頻寬與曝光
2. 分離目標與鄰區
3. 估各段穩健雜訊
4. 將不確定度傳到等效功率

基線：β=1 的輻射計估算

診斷：
- 有效曝光
- 非高斯尾端

交付：
- 頻帶靈敏度圖
- 缺測頻率表

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。
範圍：已按式一與二核算理想效率下的功率範圍。未重跑公開頻譜搜尋。
預期用途：列出可達門檻的頻寬占比。

## 已執行的數值核對

已按式一與二核算理想效率下的功率範圍。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-026/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-026/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.3847/2515-5172/ae3083>) 讀 2025 年十二月十八日觀測的非偵測結論。
- [2](<https://seti.berkeley.edu/atlas/>) 核對望遠鏡、頻帶和公開掃描編號。
- [3](<https://seti.berkeley.edu/atlas/Breakthrough_Listen_Observations_of_3I_Atlas_with_the_GBT.pdf>) 查式一、二與圖一，分開候選數和靈敏度。
- [4](<https://bldata.berkeley.edu/ATLAS/GB_ATLAS/>) 對照計畫頁挑選 L、S、C、X 各頻段的六次掃描。
- [5](<https://arxiv.org/abs/2512.19763>) 供核對稿次，與典藏報告屬同一研究。

## 參考文獻

[1] Ben Jacobson-Bell, Steve Croft 等. Breakthrough Listen Observations of 3I/ATLAS with the Green Bank Telescope at 1–12 GHz. 2025. Research Notes of the AAS 期刊論文. https://doi.org/10.3847/2515-5172/ae3083
DOI: 10.3847/2515-5172/ae3083
查核範圍：讀 2025 年十二月十八日觀測的非偵測結論。

[2] UC Berkeley. Breakthrough Listen observations of interstellar object 3I/ATLAS. 2025. 機構研究介紹. https://seti.berkeley.edu/atlas/
DOI: 未提供
查核範圍：核對望遠鏡、頻帶和公開掃描編號。

[3] Ben Jacobson-Bell, Steve Croft 等. Breakthrough Listen Observations of 3I/ATLAS with the Green Bank Telescope at 1–12 GHz. 2025. 柏克萊典藏作者稿. https://seti.berkeley.edu/atlas/Breakthrough_Listen_Observations_of_3I_Atlas_with_the_GBT.pdf
DOI: 未提供
查核範圍：查式一、二與圖一，分開候選數和靈敏度。

[4] Breakthrough Listen. Green Bank Telescope observations of 3I/ATLAS. 2025. 公開觀測檔案目錄. https://bldata.berkeley.edu/ATLAS/GB_ATLAS/
DOI: 未提供
查核範圍：對照計畫頁挑選 L、S、C、X 各頻段的六次掃描。

[5] Ben Jacobson-Bell, Steve Croft 等. Breakthrough Listen Observations of 3I/ATLAS with the Green Bank Telescope at 1–12 GHz. 2025. 作者稿索引. https://arxiv.org/abs/2512.19763
DOI: 10.48550/arXiv.2512.19763
查核範圍：供核對稿次，與典藏報告屬同一研究。


---

# 長程密度波消失後，如何追蹤仍存在的短程激子關聯？

Short-range excitonic correlations and enhanced excitonic susceptibility in 1T-TiSe2

學門：P07, C04, P03
機構：加州大學柏克萊分校
關係：Zong、Lin 等的研究包含柏克萊化學系與勞倫斯柏克萊國家實驗室合作。
機構 ni2026-025：Zong、Lin 等的研究包含柏克萊化學系與勞倫斯柏克萊國家實驗室合作。 [1](<https://doi.org/10.1038/s41567-026-03423-z>) [2](<https://vcresearch.berkeley.edu/news/study-catches-quantum-material-transforming-real-time-revealing-what-drives-its-shift>)
狀態：已按圖四泵浦值核算兩組低背景極限比。
查核：2026-12-06

## 研究問題

為何不能直接把兩條初始時間相除檢驗平方根律？

在 1T-TiSe₂ 中，局部電子與電洞仍可能相關，即使跨層的長程相位已失序。作者追蹤 Se 4p 空穴產生的初始時間，對照泵浦能量面密度和溫度，檢驗屏蔽加速的解釋。

## 前沿意義

晶格畸變和電子關聯可以共存。局部核層訊號與長程有序指標對空間尺度的敏感度不同，可用來檢查兩種機制各自能解釋多少。

## 先備理論

- 電漿頻率
- 時間解析光譜
- 非線性回歸

## 形式系統

```text
t初=τ₀+A/√(n熱+αF)
```

- F 是泵浦能量面密度，α 換算光生載子。
- n熱 是背景載子，A 吸收有效質量和介電因子。

假設：
- 用單一屏蔽時間近似。
- 固定溫度比較時視 α 為常數。

先扣除常數時間，再檢查平方根標度。溫度掃描還要考慮背景載子。

## 核心理論推導

### 1. 計入光生載子

```text
n總=n熱+αF
```

低階近似把吸收光子數轉成可移動載子數。 [4](<https://www.nature.com/articles/s41567-026-03423-z.pdf>)

成立條件：忽略吸收飽和。

### 2. 估屏蔽頻率

```text
ω²≈n總e²/(ε₀εᵣm*)
```

集體電荷位移受到回復力，頻率隨密度平方根增加。 [4](<https://www.nature.com/articles/s41567-026-03423-z.pdf>)

成立條件：有效介質的長波尺度。

### 3. 換成反應時間

```text
t初−τ₀∝1/ω
```

屏蔽加快可縮短空穴產生時間，圖四 d 擬合含約 25 fs 偏移。 [4](<https://www.nature.com/articles/s41567-026-03423-z.pdf>)

成立條件：不把偏移單獨指認為某個散射過程。

### 4. 取低背景極限

```text
R=(t低−τ₀)/(t高−τ₀)≈√(2.0/0.2)=3.162
```

這是用圖四 e 常用泵浦對推得的預測，總時間比因偏移而更小。 [4](<https://www.nature.com/articles/s41567-026-03423-z.pdf>)

成立條件：忽略熱載子，F 單位 mJ/cm²。

### 5. 處理例外點

```text
R₃₅₀≈√(1.1/0.2)=2.345
```

350 K 高檔實為 1.1，若照用 2.0 會製造額外溫度偏差。 [4](<https://www.nature.com/articles/s41567-026-03423-z.pdf>)

成立條件：同樣僅算低背景極限，實際熱載子會壓低比值。

## 證據與結果

圖四顯示高於有序轉變仍有依泵浦強度變化的快速響應。 [4](<https://www.nature.com/articles/s41567-026-03423-z.pdf>)

證據閱讀範圍：full-text
限制：局部關聯不保證三維長程相干。

低泵浦下初始時間隨溫度非單調，高泵浦下溫度依賴較弱。 [1](<https://doi.org/10.1038/s41567-026-03423-z>) [4](<https://www.nature.com/articles/s41567-026-03423-z.pdf>)

證據閱讀範圍：full-text
限制：作者以載子屏蔽和激子關聯解讀，仍容許晶格共同參與。

## 方法

- 超快核層吸收
- 瞬態屏蔽尺度
- 跨溫度擬合

## 未解問題

- 容許介電常數隨溫度變化後，仍需要多少額外的激子響應增強？（編輯延伸提案）[1](<https://doi.org/10.1038/s41567-026-03423-z>) [4](<https://www.nature.com/articles/s41567-026-03423-z.pdf>)
- 用遠離轉變區的資料固定時間偏移，能否預測轉變附近的低泵浦極小值？（編輯延伸提案）[1](<https://doi.org/10.1038/s41567-026-03423-z>) [4](<https://www.nature.com/articles/s41567-026-03423-z.pdf>)

## 重現研究設計：分開熱背景和泵浦效應

輸入：Dryad 瞬態吸收、圖四條件和儀器響應

1. 逐點核對泵浦
2. 卷積擬合初始時間
3. 比較有無熱背景
4. 留出轉變區驗證

基線：扣偏移後的純平方根律

診斷：
- 偏移與背景共變
- 350 K 例外點影響

交付：
- 殘差熱圖
- 參數區間

計算資源：隨附核算用 Python 3 標準函式庫。以下延伸實作另需所列資料與相應分析工具。
範圍：已按圖四泵浦值核算兩組低背景極限比。屬模型預測，未重新擬合瞬態光譜。
預期用途：判定哪些溫度需要超出純光生載子尺度的解釋。

## 已執行的數值核對

已按圖四泵浦值核算兩組低背景極限比。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-027/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-027/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41567-026-03423-z>) 讀短程關聯與轉變附近的響應增強。
- [2](<https://vcresearch.berkeley.edu/news/study-catches-quantum-material-transforming-real-time-revealing-what-drives-its-shift>) 核對柏克萊團隊與超快吸收方法。
- [3](<https://doi.org/10.5061/dryad.cc2fqz6n8>) Dryad 題名沿用研究早期表述，可循資料核對吸收曲線。
- [4](<https://www.nature.com/articles/s41567-026-03423-z.pdf>) 查圖四 d、e 的時間偏移、兩種泵浦與 350 K 例外。

## 參考文獻

[1] Alfred Zong, Sheng-Chih Lin 等. Short-range excitonic correlations and enhanced excitonic susceptibility in 1T-TiSe2. 2026. Nature Physics 期刊論文. https://doi.org/10.1038/s41567-026-03423-z
DOI: 10.1038/s41567-026-03423-z
查核範圍：讀短程關聯與轉變附近的響應增強。

[2] UC Berkeley. Study Catches a Quantum Material Transforming in Real Time, Revealing What Drives Its Shift. 2026. 機構研究介紹. https://vcresearch.berkeley.edu/news/study-catches-quantum-material-transforming-real-time-revealing-what-drives-its-shift
DOI: 未提供
查核範圍：核對柏克萊團隊與超快吸收方法。

[3] Zong, Alfred 等. Data from: Core-level signature of long-range density-wave order and short-range excitonic correlations probed by attosecond broadband spectroscopy. 2026. 作者公開資料紀錄. https://doi.org/10.5061/dryad.cc2fqz6n8
DOI: 10.5061/dryad.cc2fqz6n8
查核範圍：Dryad 題名沿用研究早期表述，可循資料核對吸收曲線。

[4] Alfred Zong, Sheng-Chih Lin 等. Short-range excitonic correlations and enhanced excitonic susceptibility in 1T-TiSe2. 2026. 期刊全文. https://www.nature.com/articles/s41567-026-03423-z.pdf
DOI: 10.1038/s41567-026-03423-z
查核範圍：查圖四 d、e 的時間偏移、兩種泵浦與 350 K 例外。


---

# 兩條長基線如何拆解微中子的物質效應與 CP 相位

Joint neutrino oscillation analysis from the T2K and NOvA experiments

學門：P08, M06, P05
機構：東京大學
關係：東京大學宇宙線研究所參與 T2K 與超級神岡，聯合結果同時使用美國 NOvA。
機構 ni2026-016：東京大學宇宙線研究所參與 T2K 與超級神岡，聯合結果同時使用美國 NOvA。 [1](<https://doi.org/10.1038/s41586-025-09599-3>) [2](<https://www.icrr.u-tokyo.ac.jp/en/news/17245/>)
狀態：已核算指定推論。用兩種排序的中心值與兩條基線核算第一次真空極值能量。
查核：2026-12-06

## 研究問題

兩束微中子都接近第一次振盪極大，為何合併仍能增加資訊？

兩組實驗讓不同能量的束流走過不同長度的地殼。比較電子味出現率時，物質造成的粒子與反粒子差異會隨路徑改變，內禀相位卻由兩組共用。

## 前沿意義

同一對出現事件數可能兼容不同排序與相位。聯合分析需要追蹤近端探測器對通量和截面的約束能否跨實驗轉移。

## 先備理論

- 三味混合
- 酉演化
- 條件概似

## 形式系統

```text
Δ₃₂=1.267 Δm²₃₂ L/E，a=2√2 G_F nₑ E
```

- L 公里
- E GeV
- Δm² 以 eV² 計
- nₑ 電子密度

假設：
- 量級核算用單能近似
- 傳播哈密頓量採三味標準模型

真空相位依賴距能比，物質項的相對尺度另隨能量變。

## 核心理論推導

### 1. 寫出傳播子

```text
S=U diag(exp(−i mⱼ²L/2E)) U†
```

相同的整體相位不影響機率，只剩質量平方差。 [1](<https://doi.org/10.1038/s41586-025-09599-3>) [3](<https://arxiv.org/pdf/2510.19888>)

成立條件：超相對論真空傳播

### 2. 抽出大氣尺度

```text
Pμμ≈1−4s(1−s)sin²Δ₃₂
```

令 s=∣Uμ3∣² 並合併兩個較近本徵值，可直接尋找消失谷。 [1](<https://doi.org/10.1038/s41586-025-09599-3>) [3](<https://arxiv.org/pdf/2510.19888>)

成立條件：捨棄太陽尺度，僅作定位

### 3. 定位第一次極值

```text
E*=2×1.267 ∣Δm²₃₂∣L/π
```

用各排序條件峰值代入，先檢查束流覆蓋，再談出現通道。 [1](<https://doi.org/10.1038/s41586-025-09599-3>) [3](<https://arxiv.org/pdf/2510.19888>)

成立條件：單能且忽略物質修正

### 4. 補入前向散射

```text
2EH=U M² U†+diag(a,0,0)
```

反粒子同時使 U 共軛和 a 變號。固定 L/E 仍可改變 a/Δm²。 [1](<https://doi.org/10.1038/s41586-025-09599-3>) [4](<https://doi.org/10.1038/s41586-020-2177-0>)

成立條件：電子密度近似常數，使用自然單位

### 5. 聯合消去干擾量

```text
ℒ=∏ₑᵦ Pois(nₑᵦ;μₑᵦ(δ,排序,η)) × C(η)
```

對共同干擾量只加一次約束，分排序掃描 δ 才能區分物質與 CP 效應。 [1](<https://doi.org/10.1038/s41586-025-09599-3>) [3](<https://arxiv.org/pdf/2510.19888>)

成立條件：在指定參數後各箱獨立，示意概似

## 證據與結果

聯合分析在正常與反轉排序下分別給出約 +2.43×10⁻³ 與 −2.48×10⁻³ eV² 的 Δm²₃₂。 [1](<https://doi.org/10.1038/s41586-025-09599-3>) [3](<https://arxiv.org/pdf/2510.19888>)

證據閱讀範圍：full-text
限制：兩個條件峰值不能合併成單一高斯。

資料沒有強烈選定排序，反轉排序下對 CP 守恆的排斥較強。 [1](<https://doi.org/10.1038/s41586-025-09599-3>) [2](<https://www.icrr.u-tokyo.ac.jp/en/news/17245/>)

證據閱讀範圍：full-text
限制：結論依排序與三味假設，不能當作無條件發現。

## 方法

- 讀取近遠端能譜與響應
- 逐層乘傳播矩陣
- 以共享截面參數擬合兩束流

## 未解問題

- 讓核反應截面的共享參數從完全相關連續變到獨立，哪一組能量箱最改變相位區間？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-025-09599-3>) [3](<https://arxiv.org/pdf/2510.19888>)
- 若用真實地殼密度剖面取代均勻密度，兩個排序橢圓的最小間距能改變多少？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-025-09599-3>) [4](<https://doi.org/10.1038/s41586-020-2177-0>)

## 重現研究設計：用兩種排序的中心值與兩條基線核算第一次真空極值能量。

輸入：摘要與圖 1 前實驗設定。295 km、0.6 GeV 和 810 km、2 GeV。

1. 讀取近遠端能譜與響應
2. 逐層乘傳播矩陣
3. 以共享截面參數擬合兩束流
4. 分排序比較相位掃描

基線：正常排序下極值約為 0.58 與 1.59 GeV。

診斷：
- 檢查能量遷移尾端
- 比較共同與獨立截面先驗

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。dm2, km, peak GeV, nominal sin²: 0.00243 295 0.5782 0.9967
dm2, km, peak GeV, nominal sin²: 0.00243 810 1.5876 0.8987
dm2, km, peak GeV, nominal sin²: -0.00248 295 0.5901 0.9993
dm2, km, peak GeV, nominal sin²: -0.00248 810 1.6203 0.9137
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：分清幾何定位與實驗相位區間的資訊差距。

## 已執行的數值核對

用兩種排序的中心值與兩條基線核算第一次真空極值能量。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-028/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-028/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://www.icrr.u-tokyo.ac.jp/en/news/17245/>) 東京大學宇宙線研究所參與 T2K 與超級神岡，聯合結果同時使用美國 NOvA。
- [1](<https://doi.org/10.1038/s41586-025-09599-3>) 核對摘要的兩個質量排序條件解、實驗基線及圖 1 雙事件平面。
- [3](<https://arxiv.org/pdf/2510.19888>) 與主文同一研究，供定位公式與圖表。核對摘要的兩個質量排序條件解、實驗基線及圖 1 雙事件平面。
- [4](<https://doi.org/10.1038/s41586-020-2177-0>) 比較單一實驗限制 CP 相位時的排序依賴。

## 參考文獻

[1] T2K Collaboration, NOvA Collaboration. Joint neutrino oscillation analysis from the T2K and NOvA experiments. 2025. Nature 原始研究. https://doi.org/10.1038/s41586-025-09599-3
DOI: 10.1038/s41586-025-09599-3
查核範圍：核對摘要的兩個質量排序條件解、實驗基線及圖 1 雙事件平面。

[2] 東京大學. T2K 與 NOvA 首次聯合分析（東京大學宇宙線研究所）. 2025. 校方研究說明. https://www.icrr.u-tokyo.ac.jp/en/news/17245/
DOI: 未提供
查核範圍：東京大學宇宙線研究所參與 T2K 與超級神岡，聯合結果同時使用美國 NOvA。

[3] T2K Collaboration, NOvA Collaboration. arXiv 2510.19888 · 兩條長基線如何拆解微中子的物質效應與 CP 相位. 2025. 同篇作者稿. https://arxiv.org/pdf/2510.19888
DOI: 未提供
查核範圍：與主文同一研究，供定位公式與圖表。核對摘要的兩個質量排序條件解、實驗基線及圖 1 雙事件平面。

[4] T2K Collaboration. Constraint on the matter–antimatter symmetry-violating phase in neutrino oscillations. 2020. 延伸論文. https://doi.org/10.1038/s41586-020-2177-0
DOI: 10.1038/s41586-020-2177-0
查核範圍：比較單一實驗限制 CP 相位時的排序依賴。


---

# 從龍宮黏土的交換電荷反推母體流體

Reconstructing the aqueous environment of the Ryugu parent body through the speciation of multiple elements

學門：E06, C04, C03
機構：東京大學
關係：東京大學理學系研究科的 Kawai 等研究隼鳥二號帶回的龍宮樣本。
機構 ni2026-016：東京大學理學系研究科的 Kawai 等研究隼鳥二號帶回的龍宮樣本。 [1](<https://doi.org/10.1038/s41467-026-78348-5>) [2](<https://www.s.u-tokyo.ac.jp/en/press/11258/>)
狀態：已核算指定推論。逐項重算表 1 的層間離子庫存，並回代電荷平衡。
查核：2026-12-06

## 研究問題

為什麼把鈣的交換當量百分比直接當作離子百分比會誤讀小行星的水？

礦物層間記錄帶電位點的分配。先將每公斤交換電荷除以離子價數，才有可與交換平衡比較的莫耳庫存。氯與鈉的局部配位另能檢驗岩鹽假說。

## 前沿意義

離子庫存到古流體組成之間還隔著選擇係數與活度修正。多種元素提供彼此獨立程度不同的限制。

## 先備理論

- 電荷守恆
- 化學勢
- 吸收光譜

## 形式系統

```text
nᵢ=C Xᵢ/zᵢ
```

- C 交換容量
- X 當量分率
- z 正價數
- n 毫莫耳每公斤

假設：
- 四種主要陽離子封閉歸一
- 沿用樣本的質量基準

每毫當量單價離子是一毫莫耳，二價離子只有一半。

## 核心理論推導

### 1. 封閉位點

```text
ΣXᵢ=1
```

層間負電荷須由吸附陽離子補償。 [1](<https://doi.org/10.1038/s41467-026-78348-5>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13675196/>)

成立條件：略去次要離子

### 2. 換成當量

```text
Qᵢ=C Xᵢ
```

鈣占四分之一，對應 103.5 meq/kg。 [1](<https://doi.org/10.1038/s41467-026-78348-5>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13675196/>)

成立條件：採表 1 容量

### 3. 數離子

```text
nᵢ=Qᵢ/zᵢ
```

鈣每粒補償兩單位電荷，故僅 51.75 mmol/kg。 [1](<https://doi.org/10.1038/s41467-026-78348-5>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13675196/>)

成立條件：鎂鈣皆二價

### 4. 重新歸一

```text
xᵢ=nᵢ/Σnⱼ
```

四離子合計 347.76 mmol/kg，鈣粒子分率約 14.88%。 [1](<https://doi.org/10.1038/s41467-026-78348-5>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13675196/>)

成立條件：同一乾重基準

### 5. 連回流體

```text
K=(a_CaX₂ a_Na⁺²)/(a_NaX² a_Ca²⁺)
```

對 Ca²⁺+2NaX ⇌ CaX₂+2Na⁺ 寫質量作用式。只有給定相內活度與 K 才能反推流體比值。 [1](<https://doi.org/10.1038/s41467-026-78348-5>) [4](<https://doi.org/10.1126/science.abn8671>)

成立條件：假設交換平衡，X 在反應式中代表位點

## 證據與結果

表 1 給出的 Na、K、Mg、Ca 當量分率為 0.64、0.04、0.07、0.25，容量為 414 meq/kg。 [1](<https://doi.org/10.1038/s41467-026-78348-5>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13675196/>)

證據閱讀範圍：full-text
限制：當量分率有四捨五入，層間庫存不能直接除以水量求古濃度。

多元素形態與表面吸附解釋支持鹼性還原環境，鈉氯共存本身不足以推定岩鹽。 [1](<https://doi.org/10.1038/s41467-026-78348-5>) [2](<https://www.s.u-tokyo.ac.jp/en/press/11258/>)

證據閱讀範圍：full-text
限制：流體條件受平衡模型及保存史限制。

## 方法

- 逐粒整理配位譜
- 重估端元權重
- 傳播容量與價數誤差

## 未解問題

- 若以二價離子選擇係數的實測分布取代單值，允許的鈣鈉活度比擴張多少？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-026-78348-5>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13675196/>)
- 讓不同粒子有不同水岩比，還能由同一套酸鹼條件解釋硫與鐵形態嗎？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-026-78348-5>) [4](<https://doi.org/10.1126/science.abn8671>)

## 重現研究設計：逐項重算表 1 的層間離子庫存，並回代電荷平衡。

輸入：表 1 四個當量分率及正文交換容量。

1. 逐粒整理配位譜
2. 重估端元權重
3. 傳播容量與價數誤差
4. 比較吸附和析鹽模型

基線：對照直接把 25% 當鈣粒子比例的偏差。

診斷：
- 確認電荷閉合
- 檢查端元共線性

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。Na K Mg Ca mmol/kg 264.96 16.56 14.49 51.75 Ca fraction 0.14881
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：得到有單位的離子庫存與依賴選擇係數的流體範圍。

## 已執行的數值核對

逐項重算表 1 的層間離子庫存，並回代電荷平衡。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-029/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-029/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://www.s.u-tokyo.ac.jp/en/press/11258/>) 東京大學理學系研究科的 Kawai 等研究隼鳥二號帶回的龍宮樣本。
- [1](<https://doi.org/10.1038/s41467-026-78348-5>) 核對表 1 層間當量比、交換容量與多元素形態限制。
- [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13675196/>) 與主文同一研究，供定位公式與圖表。核對表 1 層間當量比、交換容量與多元素形態限制。
- [4](<https://doi.org/10.1126/science.abn8671>) 對照龍宮母體水岩反應的礦物背景，年份採線上版。

## 參考文獻

[1] Takahiro Kawai, Keisuke Fukushi, Tomohiro Ohno, Hiroki Suga 等. Reconstructing the aqueous environment of the Ryugu parent body through the speciation of multiple elements. 2026. Nature Communications 原始研究. https://doi.org/10.1038/s41467-026-78348-5
DOI: 10.1038/s41467-026-78348-5
查核範圍：核對表 1 層間當量比、交換容量與多元素形態限制。

[2] 東京大學. The sodium and chlorine on Ryugu exist in an adsorbed state, not as salt.. 2026. 校方研究說明. https://www.s.u-tokyo.ac.jp/en/press/11258/
DOI: 未提供
查核範圍：東京大學理學系研究科的 Kawai 等研究隼鳥二號帶回的龍宮樣本。

[3] Takahiro Kawai, Keisuke Fukushi, Tomohiro Ohno, Hiroki Suga 等. 開放全文 · 從龍宮黏土的交換電荷反推母體流體. 2026. 同篇公開版本. https://pmc.ncbi.nlm.nih.gov/articles/PMC13675196/
DOI: 未提供
查核範圍：與主文同一研究，供定位公式與圖表。核對表 1 層間當量比、交換容量與多元素形態限制。

[4] T. Nakamura 等. Formation and evolution of carbonaceous asteroid Ryugu: Direct evidence from returned samples. 2022. 延伸論文. https://doi.org/10.1126/science.abn8671
DOI: 10.1126/science.abn8671
查核範圍：對照龍宮母體水岩反應的礦物背景，年份採線上版。


---

# 早期巨型棒旋星系的解析度帳本

ADF22-WEB: A giant barred spiral starburst galaxy in the z = 3.1 SSA22 protocluster core

學門：E05, P03, X01
機構：東京大學
關係：東京大學理學部介紹共同研究者 Kotaro Kohno參與的 SSA22 星系研究。
機構 ni2026-016：東京大學理學部介紹共同研究者 Kotaro Kohno參與的 SSA22 星系研究。 [1](<https://doi.org/10.1093/pasj/psaf010>) [2](<https://www.s.u-tokyo.ac.jp/en/press/10733/>)
狀態：已核算指定推論。把表 1 七個波束換成 kpc 雙軸與高斯有效面積。
查核：2026-12-06

## 研究問題

最細的塵埃影像能否替氣體速度場保證相同的空間解析度？

在 z 約 3.09 的原星系團核心，近紅外恆星光、塵埃和電離碳各追蹤不同成分。把合成波束投影到星系平面之前，先在天球上算出每筆資料真正平均了多大區域。

## 前沿意義

早期高速盤如何取得角動量，部分取決於非圓周運動的大小。未解析的速度梯度可以冒充湍流，改變盤穩定性的推論。

## 先備理論

- 角徑距離
- 高斯卷積
- 盤面運動學

## 形式系統

```text
σ_obs²≈σ_int²+gᵀΣ_b g+σ_chan²
```

- Σ_b 波束協方差
- g 投影速度梯度
- σ_chan 通道寬度的標準差

假設：
- 局部亮度近似均勻
- 三個展寬來源獨立

局部梯度 g 經空間波束混合後轉成譜線方差。

## 核心理論推導

### 1. 角度投影

```text
d=7.63 θ kpc
```

沿兩主軸分別換算，θ 以角秒計。 [1](<https://doi.org/10.1093/pasj/psaf010>) [3](<https://arxiv.org/pdf/2410.22155>)

成立條件：沿用作者宇宙學

### 2. 積分波束

```text
A=π d₁ d₂/(4 ln2)
```

由高斯半高全寬轉標準差，再積分峰值為一的橢圓。 [1](<https://doi.org/10.1093/pasj/psaf010>) [3](<https://arxiv.org/pdf/2410.22155>)

成立條件：忽略旁瓣

### 3. 統一解析度

```text
Σ_kernel=Σ_target−Σ_b
```

高斯卷積的協方差相加。旋轉到共同座標後才能相減。 [1](<https://doi.org/10.1093/pasj/psaf010>) [4](<https://almascience.eso.org/aq/>)

成立條件：差矩陣須半正定

### 4. 投影梯度

```text
v(x)=v₀+gᵀx
```

把一個波束內的天空位置視為協方差 Σ_b 的隨機變量。 [1](<https://doi.org/10.1093/pasj/psaf010>) [3](<https://arxiv.org/pdf/2410.22155>)

成立條件：局部線性

### 5. 分解譜寬

```text
Var(v_obs)=E[Var(v∣x)]+Var(E[v∣x])
```

第二項正是 gᵀΣ_b g，可用不同波束測試假性展寬。 [1](<https://doi.org/10.1093/pasj/psaf010>) [3](<https://arxiv.org/pdf/2410.22155>)

成立條件：亮度權重已知且儀器響應獨立

## 證據與結果

作者稿報告旋轉速度約 530±10 km/s，並從多波段影像辨認棒與旋臂。 [1](<https://doi.org/10.1093/pasj/psaf010>) [3](<https://arxiv.org/pdf/2410.22155>)

證據閱讀範圍：full-text
限制：反投影依賴傾角與非圓運動模型。

表 1 最細 1.1 mm 波束寬約 320 pc，較細的碳線波束長軸仍達 1.75 kpc。 [1](<https://doi.org/10.1093/pasj/psaf010>) [3](<https://arxiv.org/pdf/2410.22155>)

證據閱讀範圍：full-text
限制：兩者靈敏度與缺失的空間頻率也不同。

## 方法

- 按計畫編號取得資料
- 統一座標與取樣
- 模擬傾斜含棒速度盤

## 未解問題

- 若在可見度平面匹配取樣，棒端與碳線速度殘差是否仍共位？（編輯延伸提案）[1](<https://doi.org/10.1093/pasj/psaf010>) [4](<https://almascience.eso.org/aq/>)
- 同時容許翹曲與棒流後，比角動量的後驗對外盤遮罩有多敏感？（編輯延伸提案）[1](<https://doi.org/10.1093/pasj/psaf010>) [3](<https://arxiv.org/pdf/2410.22155>)

## 重現研究設計：把表 1 七個波束換成 kpc 雙軸與高斯有效面積。

輸入：依作者稿表序輸入角秒，保留兩組同波段影像。

1. 按計畫編號取得資料
2. 統一座標與取樣
3. 模擬傾斜含棒速度盤
4. 分波束比較譜線殘差

基線：最細連續譜與較細碳線的面積比約為 1 比 22。

診斷：
- 追查短基線缺失
- 改動傾角先驗

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。kpc, kpc, kpc² 1.7549 1.2971 2.5792
kpc, kpc, kpc² 7.0196 6.4092 50.9777
kpc, kpc, kpc² 0.5951 0.4731 0.319
kpc, kpc, kpc² 1.6023 1.526 2.7705
kpc, kpc, kpc² 0.3205 0.3205 0.1164
kpc, kpc, kpc² 0.6028 0.6028 0.4117
kpc, kpc, kpc² 24.6449 19.4565 543.3206
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：交付各尺度可辨認的非圓周速度上限。

## 已執行的數值核對

把表 1 七個波束換成 kpc 雙軸與高斯有效面積。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-030/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-030/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://www.s.u-tokyo.ac.jp/en/press/10733/>) 東京大學理學部介紹共同研究者 Kotaro Kohno參與的 SSA22 星系研究。
- [1](<https://doi.org/10.1093/pasj/psaf010>) 核對作者稿表 1 七種合成波束、角尺度及旋轉盤結果。
- [3](<https://arxiv.org/pdf/2410.22155>) 與主文同一研究，供定位公式與圖表。核對作者稿表 1 七種合成波束、角尺度及旋轉盤結果。
- [4](<https://almascience.eso.org/aq/>) 可用表 1 的 2019.1.00008.S 和 2021.1.01406.S 尋找連續譜與譜線。

## 參考文獻

[1] Hideki Umehata, Charles C Steidel, Ian Smail, Mark Swinbank 等. ADF22-WEB: A giant barred spiral starburst galaxy in the z = 3.1 SSA22 protocluster core. 2025. Publications of the Astronomical Society of Japan 原始研究. https://doi.org/10.1093/pasj/psaf010
DOI: 10.1093/pasj/psaf010
查核範圍：核對作者稿表 1 七種合成波束、角尺度及旋轉盤結果。

[2] 東京大學. A "Giant Spiral" Discovered 11.5 Billion Light-Years Away. 2025. 校方研究說明. https://www.s.u-tokyo.ac.jp/en/press/10733/
DOI: 未提供
查核範圍：東京大學理學部介紹共同研究者 Kotaro Kohno參與的 SSA22 星系研究。

[3] Hideki Umehata, Charles C Steidel, Ian Smail, Mark Swinbank 等. arXiv 2410.22155 · 早期巨型棒旋星系的解析度帳本. 2024. 同篇作者稿. https://arxiv.org/pdf/2410.22155
DOI: 未提供
查核範圍：與主文同一研究，供定位公式與圖表。核對作者稿表 1 七種合成波束、角尺度及旋轉盤結果。

[4] ALMA. ALMA Science Archive. 頁面未標年份. 資料入口. https://almascience.eso.org/aq/
DOI: 未提供
查核範圍：可用表 1 的 2019.1.00008.S 和 2021.1.01406.S 尋找連續譜與譜線。


---

# 南海海槽的八張鎖固圖有多少獨立資訊

Decadal seafloor geodesy reveals constantly locked areas and temporal changes in the slip deficit rate along the Nankai Trough

學門：E02, M06, M02
機構：東京大學
關係：東京大學生產技術研究所 Yokota 等分析日本陸上與海底定位資料。
機構 ni2026-016：東京大學生產技術研究所 Yokota 等分析日本陸上與海底定位資料。 [1](<https://doi.org/10.1186/s40623-026-02472-1>) [2](<https://www.iis.u-tokyo.ac.jp/en/news/5081/>)
狀態：已核算指定推論。重建論文時間窗，另以年度白噪音假設計算斜率相關。
查核：2026-12-06

## 研究問題

滑動四年窗連續出現鎖固變化，需要幾次獨立觀測才能支持？

海底定位補足陸站看不清的近海板塊界面。連續四年估計一次速度且逐年平移，同一位置誤差會在不同時間窗以不同正負權重出現。

## 前沿意義

短時慢滑移、長期鎖固與平滑先驗都能改變反演圖。先把時間相關傳遞到速度差，才能判斷哪些空間變化值得追蹤。

## 先備理論

- 彈性格林函數
- 廣義最小平方
- 協方差

## 形式系統

```text
Cov(v)=W Cₓ Wᵀ
```

- x 位置
- v 速度
- G 彈性響應
- s 滑移虧損率

假設：
- 示例假設年度等距取樣
- 實際應按每站日期和誤差重建 W

W 每列是一個時間窗的斜率權重，Cₓ 是位置誤差協方差。

## 核心理論推導

### 1. 分離截距

```text
wᵢ=(tᵢ−t̄)/Σ(tⱼ−t̄)²
```

線性迴歸先將時間中心化，斜率不受位置原點影響。 [1](<https://doi.org/10.1186/s40623-026-02472-1>) [3](<https://link.springer.com/article/10.1186/s40623-026-02472-1>)

成立條件：等權且含截距

### 2. 排列時間窗

```text
Wₖ,ₖ:ₖ₊₄=(−3,−1,1,3)/10
```

每年移一格，其餘補零。 [1](<https://doi.org/10.1186/s40623-026-02472-1>) [3](<https://link.springer.com/article/10.1186/s40623-026-02472-1>)

成立條件：四筆年度代表位置的教學設定

### 3. 算跨窗相關

```text
r_h=Σwᵢwᵢ₊ₕ/Σwᵢ²
```

同一誤差落在早端與晚端時會給負乘積。 [1](<https://doi.org/10.1186/s40623-026-02472-1>) [3](<https://link.springer.com/article/10.1186/s40623-026-02472-1>)

成立條件：年度誤差白且同方差

### 4. 比較速度差

```text
Var(vₖ₊₁−vₖ)=2σᵥ²(1−r₁)
```

忽略相關會錯算變化的不確定度。 [1](<https://doi.org/10.1186/s40623-026-02472-1>) [3](<https://link.springer.com/article/10.1186/s40623-026-02472-1>)

成立條件：各窗邊際方差相同

### 5. 傳遞到界面

```text
ŝ=argmin[(v−Gs)ᵀCᵥ⁻¹(v−Gs)+λ∥Ds∥²]
```

聯合排列各窗資料，D 控制空間粗糙度。可比較保留跨窗項前後的差異。 [1](<https://doi.org/10.1186/s40623-026-02472-1>) [4](<https://doi.org/10.1038/nature17632>)

成立條件：示意線性反演，Cᵥ 可逆且 λ 固定

## 證據與結果

研究辨認持續鎖固區，也報告部分區域隨時間改變。 [1](<https://doi.org/10.1186/s40623-026-02472-1>) [2](<https://www.iis.u-tokyo.ac.jp/en/news/5081/>)

證據閱讀範圍：full-text
限制：空間解析度隨測站幾何改變，鎖固不能指定破裂時間。

十一年資料產生八個四年窗。相鄰窗共享三年，但共享比例並不等於斜率相關。 [1](<https://doi.org/10.1186/s40623-026-02472-1>) [3](<https://link.springer.com/article/10.1186/s40623-026-02472-1>)

證據閱讀範圍：full-text
限制：下面的相關數字來自教學取樣，未估作者測站噪音。

## 方法

- 匯入各測站原始日期
- 同時估季節訊號及位置跳變
- 傳遞速度協方差

## 未解問題

- 將每站實測日期放入 W，哪些相鄰窗差異在共同噪音下仍顯著？（編輯延伸提案）[1](<https://doi.org/10.1186/s40623-026-02472-1>) [3](<https://link.springer.com/article/10.1186/s40623-026-02472-1>)
- 移除一排海底站後，深部持續鎖固區是否仍與早期靜態結果重合？（編輯延伸提案）[1](<https://doi.org/10.1186/s40623-026-02472-1>) [4](<https://doi.org/10.1038/nature17632>)

## 重現研究設計：重建論文時間窗，另以年度白噪音假設計算斜率相關。

輸入：2013 至 2023 與四年窗取自原文，等距等權為教學設定。

1. 匯入各測站原始日期
2. 同時估季節訊號及位置跳變
3. 傳遞速度協方差
4. 留站交叉驗證界面反演

基線：獨立窗假說預期所有非零延遲相關均為零。

診斷：
- 檢查時間殘差自相關
- 掃描空間平滑強度

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。[(2013, 2016), (2014, 2017), (2015, 2018), (2016, 2019), (2017, 2020), (2018, 2021), (2019, 2022), (2020, 2023)] illustrative lag correlations [1.0, 0.25, -0.3, -0.45, 0.0]
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：比較真實日期與理想日期下的滑移變化區間。

## 已執行的數值核對

重建論文時間窗，另以年度白噪音假設計算斜率相關。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-031/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-031/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://www.iis.u-tokyo.ac.jp/en/news/5081/>) 東京大學生產技術研究所 Yokota 等分析日本陸上與海底定位資料。
- [1](<https://doi.org/10.1186/s40623-026-02472-1>) 核對測站配置、2013 至 2023 的八段速度窗與滑移虧損反演圖。
- [3](<https://link.springer.com/article/10.1186/s40623-026-02472-1>) 與主文同一研究，供定位公式與圖表。核對測站配置、2013 至 2023 的八段速度窗與滑移虧損反演圖。
- [4](<https://doi.org/10.1038/nature17632>) 對照較早海底測地的靜態耦合分布。
- [5](<https://doi.org/10.57553/2024001>) 原文資料聲明列出的海底站定位資料，可用來恢復實際觀測時刻與斜率權重。

## 參考文獻

[1] Yusuke Yokota, Shun-ichi Watanabe, Koya Nagae, Yuto Nakamura 等. Decadal seafloor geodesy reveals constantly locked areas and temporal changes in the slip deficit rate along the Nankai Trough. 2026. Earth, Planets and Space 原始研究. https://doi.org/10.1186/s40623-026-02472-1
DOI: 10.1186/s40623-026-02472-1
查核範圍：核對測站配置、2013 至 2023 的八段速度窗與滑移虧損反演圖。

[2] 東京大學. Unlocking a new frontier in earthquake preparation: new seafloor data reveals ‘locking state’ variability - Institute of Industrial Science, the University of Tokyo. 2026. 校方研究說明. https://www.iis.u-tokyo.ac.jp/en/news/5081/
DOI: 未提供
查核範圍：東京大學生產技術研究所 Yokota 等分析日本陸上與海底定位資料。

[3] Yusuke Yokota, Shun-ichi Watanabe, Koya Nagae, Yuto Nakamura 等. 開放全文 · 南海海槽的八張鎖固圖有多少獨立資訊. 2026. 同篇公開版本. https://link.springer.com/article/10.1186/s40623-026-02472-1
DOI: 未提供
查核範圍：與主文同一研究，供定位公式與圖表。核對測站配置、2013 至 2023 的八段速度窗與滑移虧損反演圖。

[4] Y. Yokota 等. Seafloor geodetic constraints on interplate coupling of the Nankai Trough megathrust zone. 2016. 延伸論文. https://doi.org/10.1038/nature17632
DOI: 10.1038/nature17632
查核範圍：對照較早海底測地的靜態耦合分布。

[5] Japan Coast Guard. GNSS-A observation data in GARPOS format obtained at the SGO-A sites. 2024. 研究資料入口. https://doi.org/10.57553/2024001
DOI: 10.57553/2024001
查核範圍：原文資料聲明列出的海底站定位資料，可用來恢復實際觀測時刻與斜率權重。


---

# 毫米海嘯能否用同一個震源倍率解釋

Segmented Trapdoor Fault in Kita‐Ioto Caldera, Japan: Insights From Millimeter Tsunami Waves Captured by an Array Network of Ocean Bottom Pressure Gauges

學門：E02, E04, M06
機構：東京大學
關係：東京大學地震研究所 Sandanbata 團隊使用 DONET 海底壓力紀錄研究北硫黃島附近海底破火山口。
機構 ni2026-016：東京大學地震研究所 Sandanbata 團隊使用 DONET 海底壓力紀錄研究北硫黃島附近海底破火山口。 [1](<https://doi.org/10.1029/2024JB029755>) [2](<https://www.eri.u-tokyo.ac.jp/en/research/6579/>)
狀態：已核算指定推論。以圖 4 峰值擬合單一倍率，檢查殘差正交。
查核：2026-12-06

## 研究問題

兩次事件在兩個測網的疊加振幅都變大，就能說斷層只改變滑移量嗎？

相干疊波讓毫米水柱訊號浮現。若空間位移形狀不變且傳播近似線性，各網峰值應共享倍率。用兩個峰值先檢查這個必要條件，再回到相位與到時。

## 前沿意義

分段活動的辨識依賴完整波列。海底地形、站點權重或時移誤差都會改變疊加峰值，兩個數值只能篩選假說。

## 先備理論

- 淺水波
- 匹配濾波
- 最小平方

## 形式系統

```text
â=(xᵀWy)/(xᵀWx)
```

- x 2017 峰值
- y 2019 峰值
- a 正倍率

假設：
- 網內處理一致
- 數值練習取 W 為單位矩陣

比較兩年疊波的共同倍率，W 指定殘差權重。

## 核心理論推導

### 1. 壓力換算

```text
p≈ρgη
```

長波近靜水，水柱高度與壓力近似線性。 [1](<https://doi.org/10.1029/2024JB029755>) [3](<https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2024JB029755>)

成立條件：波長遠大於水深

### 2. 移時疊波

```text
s(t)=Σwⱼpⱼ(t+τⱼ)/Σwⱼ
```

按預測走時對齊，相干波累加，非相干誤差衰減。 [1](<https://doi.org/10.1029/2024JB029755>) [3](<https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2024JB029755>)

成立條件：時移固定且權重和非零

### 3. 提出可否證預測

```text
u₂=a u₁ ⇒ s₂=a s₁
```

線性傳播和同一疊波算子保持比例，正倍率也保持峰值比。 [1](<https://doi.org/10.1029/2024JB029755>) [4](<https://doi.org/10.1029/2023JB027917>)

成立條件：相同站群及震源時函數形狀

### 4. 擬合共同倍率

```text
∂ₐ∥y−ax∥²=−2xᵀ(y−ax)=0
```

給出兩網等權、把首年視為固定的條件解。 [1](<https://doi.org/10.1029/2024JB029755>) [3](<https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2024JB029755>)

成立條件：x 非零

### 5. 檢查失配

```text
r=y−âx，xᵀr=0
```

殘差與原向量正交，尚餘一個方向檢查形狀。兩年皆有誤差時需聯合估計。 [1](<https://doi.org/10.1029/2024JB029755>) [3](<https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2024JB029755>)

成立條件：無截距且等權

## 證據與結果

圖 4 兩網峰值分別由 0.96、0.73 增至 1.64、1.14 mm 水柱。 [1](<https://doi.org/10.1029/2024JB029755>) [3](<https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2024JB029755>)

證據閱讀範圍：full-text
限制：疊波峰值不能直接代入單站地表位移。

作者利用海嘯波形支持分段活門式斷層活動。 [1](<https://doi.org/10.1029/2024JB029755>) [2](<https://www.eri.u-tokyo.ac.jp/en/research/6579/>)

證據閱讀範圍：full-text
限制：下列幅值擬合未比較空間震源，也沒有顯著性檢定。

## 方法

- 截取事件前後連續紀錄
- 以相同規則濾波對時
- 比較單段與雙段合成波列

## 未解問題

- 從事件前噪音重抽樣，兩網倍率差在時移誤差下是否仍可辨？（編輯延伸提案）[1](<https://doi.org/10.1029/2024JB029755>) [3](<https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2024JB029755>)
- 把破火山口力學位移場作為先驗，哪些站的到時最能區分兩段滑移？（編輯延伸提案）[1](<https://doi.org/10.1029/2024JB029755>) [4](<https://doi.org/10.1029/2023JB027917>)

## 重現研究設計：以圖 4 峰值擬合單一倍率，檢查殘差正交。

輸入：依 DONET1、DONET2 次序輸入兩次事件峰值。

1. 截取事件前後連續紀錄
2. 以相同規則濾波對時
3. 比較單段與雙段合成波列
4. 留站預測到時

基線：對照各網單獨擬合的倍率，等權是額外設定。

診斷：
- 檢查時移擾動
- 用背景段估網間協方差

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。ratios 1.7083 1.5616 pooled 1.65459 residual mm 0.05159 -0.06785
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：量化形狀差相對於傳播與噪音不確定度的大小。

## 已執行的數值核對

以圖 4 峰值擬合單一倍率，檢查殘差正交。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-032/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-032/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://www.eri.u-tokyo.ac.jp/en/research/6579/>) 東京大學地震研究所 Sandanbata 團隊使用 DONET 海底壓力紀錄研究北硫黃島附近海底破火山口。
- [1](<https://doi.org/10.1029/2024JB029755>) 核對圖 4 疊加峰值及兩次小事件的波形比較。
- [3](<https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2024JB029755>) 與主文同一研究，供定位公式與圖表。核對圖 4 疊加峰值及兩次小事件的波形比較。
- [4](<https://doi.org/10.1029/2023JB027917>) 延伸閱讀破火山口形變與力學模型的聯繫。
- [5](<https://doi.org/10.17598/NIED.0008>) 原文資料聲明指向此測網。2016 年 4 月以後的壓力資料由 NIED 提供，延伸重做仍需波形及海底地形。

## 參考文獻

[1] Osamu Sandanbata, Tatsuhiko Saito. Segmented Trapdoor Fault in Kita‐Ioto Caldera, Japan: Insights From Millimeter Tsunami Waves Captured by an Array Network of Ocean Bottom Pressure Gauges. 2024. Journal of Geophysical Research: Solid Earth 原始研究. https://doi.org/10.1029/2024JB029755
DOI: 10.1029/2024JB029755
查核範圍：核對圖 4 疊加峰值及兩次小事件的波形比較。

[2] 東京大學. Segmented trapdoor fault in a submarine caldera revealed with milli-meter tsunami waveform record – Earthquake Research Institute, the University of Tokyo. 2024. 校方研究說明. https://www.eri.u-tokyo.ac.jp/en/research/6579/
DOI: 未提供
查核範圍：東京大學地震研究所 Sandanbata 團隊使用 DONET 海底壓力紀錄研究北硫黃島附近海底破火山口。

[3] Osamu Sandanbata, Tatsuhiko Saito. 開放全文 · 毫米海嘯能否用同一個震源倍率解釋. 2024. 同篇公開版本. https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2024JB029755
DOI: 未提供
查核範圍：與主文同一研究，供定位公式與圖表。核對圖 4 疊加峰值及兩次小事件的波形比較。

[4] O. Sandanbata、T. Saito. Quantifying Magma Overpressure Beneath a Submarine Caldera: A Mechanical Modeling Approach to Tsunamigenic Trapdoor Faulting Near Kita-Ioto Island, Japan. 2024. 延伸論文. https://doi.org/10.1029/2023JB027917
DOI: 10.1029/2023JB027917
查核範圍：延伸閱讀破火山口形變與力學模型的聯繫。

[5] National Research Institute for Earth Science and Disaster Resilience. NIED DONET. 2019. 研究資料入口. https://doi.org/10.17598/NIED.0008
DOI: 10.17598/NIED.0008
查核範圍：原文資料聲明指向此測網。2016 年 4 月以後的壓力資料由 NIED 提供，延伸重做仍需波形及海底地形。


---

# 岩芯的年代倒置如何揭露看不見的搬運層

Sequential high-density radiocarbon dating to detect invisible event layers in marine sediments

學門：E01, E04, M06
機構：東京大學
關係：東京大學團隊在熊野灘岩芯進行高密度放射性碳定年。
機構 ni2026-016：東京大學團隊在熊野灘岩芯進行高密度放射性碳定年。 [1](<https://doi.org/10.1017/RDC.2026.10255>) [2](<https://www.u-tokyo.ac.jp/focus/en/press/z0508_00482.html>)
狀態：已核算指定推論。逐對計算表 1 頂部八片的傳統碳年差與分析誤差。
查核：2026-12-06

## 研究問題

深一層反而顯得較年輕，如何先排除單純量測誤差？

半公分切片讓外觀均勻的岩芯出現可檢驗的活度跳變。先比較相鄰樣本對數比，再考慮舊碳再沉積、生物擾動及海洋儲庫差異。

## 前沿意義

事件沉積會把碳的形成時間與最後沉積時間分開。穩健的災害史必須估算這兩個時鐘的偏移。

## 先備理論

- 指數衰變
- 誤差傳播
- 沉積地層學

## 形式系統

```text
Δt=−8033 ln(F深/F淺)
```

- F 現代碳分率
- 8033 傳統平均壽命年
- Δt 表觀年差

假設：
- 沿用傳統碳年定義
- 誤差先按獨立小擾動處理

傳統放射性碳年差為負，表示較深樣本的碳表觀較年輕。

## 核心理論推導

### 1. 定義表觀時鐘

```text
F=exp(−t/8033)
```

使用傳統放射性碳年慣例，與真實曆年校正分開。 [1](<https://doi.org/10.1017/RDC.2026.10255>) [4](<https://doi.org/10.1017/RDC.2020.68>) [5](<https://doi.org/10.1017/S0033822200003672>)

成立條件：已標準化分率

### 2. 消去共同基準

```text
Δt=−8033 ln(F₂/F₁)
```

兩點相減可消去共同乘法因子。 [1](<https://doi.org/10.1017/RDC.2026.10255>) [3](<https://www.cambridge.org/core/services/aop-cambridge-core/content/view/E11AED48E35794E40D7297F81730DE21/S0033822226102550a.pdf/sequential_highdensity_radiocarbon_dating_to_detect_invisible_event_layers_in_marine_sediments.pdf>)

成立條件：2 在較深處，兩者皆正

### 3. 線性化誤差

```text
σΔ=8033 √[(σ₁/F₁)²+(σ₂/F₂)²]
```

對數導數為倒數。共享校正誤差時另有交叉項。 [1](<https://doi.org/10.1017/RDC.2026.10255>) [3](<https://www.cambridge.org/core/services/aop-cambridge-core/content/view/E11AED48E35794E40D7297F81730DE21/S0033822226102550a.pdf/sequential_highdensity_radiocarbon_dating_to_detect_invisible_event_layers_in_marine_sediments.pdf>)

成立條件：獨立近高斯小誤差

### 4. 尋找異常

```text
z=Δt/σΔ
```

負值較大時優先回查。相鄰差共用樣本，不能當成獨立檢定。 [1](<https://doi.org/10.1017/RDC.2026.10255>) [3](<https://www.cambridge.org/core/services/aop-cambridge-core/content/view/E11AED48E35794E40D7297F81730DE21/S0033822226102550a.pdf/sequential_highdensity_radiocarbon_dating_to_detect_invisible_event_layers_in_marine_sediments.pdf>)

成立條件：只作候選排序

### 5. 加入混合機制

```text
F_mix=(1−p)F_new+pF_old
```

按碳量加權後才取對數，年齡直接平均一般會偏老。 [1](<https://doi.org/10.1017/RDC.2026.10255>) [4](<https://doi.org/10.1017/RDC.2020.68>)

成立條件：兩端元且 p 為舊碳比例

## 證據與結果

表 1 在 3.0 至 4.0 cm 的兩片 F 值從 0.8087 升至 0.8482。 [1](<https://doi.org/10.1017/RDC.2026.10255>) [3](<https://www.cambridge.org/core/services/aop-cambridge-core/content/view/E11AED48E35794E40D7297F81730DE21/S0033822226102550a.pdf/sequential_highdensity_radiocarbon_dating_to_detect_invisible_event_layers_in_marine_sediments.pdf>)

證據閱讀範圍：full-text
限制：這是碳來源或年代異常的線索，不能直接指定災害種類。

研究用連續定年辨認肉眼難見的事件層。 [1](<https://doi.org/10.1017/RDC.2026.10255>) [2](<https://www.u-tokyo.ac.jp/focus/en/press/z0508_00482.html>)

證據閱讀範圍：full-text
限制：碳年差不等於校正曆年差，更不能直接當成事件間隔。

## 方法

- 匯入全岩芯分率
- 比較單調與允許再沉積的模型
- 掃描地方儲庫偏移

## 未解問題

- 若地方儲庫偏移隨水團變動，最大的相鄰倒置需要多大偏移才能消除？（編輯延伸提案）[1](<https://doi.org/10.1017/RDC.2026.10255>) [4](<https://doi.org/10.1017/RDC.2020.68>)
- 把年代跳變與粒徑及元素剖面盲比，哪些界面在不同岩芯仍能對齊？（編輯延伸提案）[1](<https://doi.org/10.1017/RDC.2026.10255>) [3](<https://www.cambridge.org/core/services/aop-cambridge-core/content/view/E11AED48E35794E40D7297F81730DE21/S0033822226102550a.pdf/sequential_highdensity_radiocarbon_dating_to_detect_invisible_event_layers_in_marine_sediments.pdf>)

## 重現研究設計：逐對計算表 1 頂部八片的傳統碳年差與分析誤差。

輸入：YAUT-000905 至 000912 的 F¹⁴C 和標準誤。

1. 匯入全岩芯分率
2. 比較單調與允許再沉積的模型
3. 掃描地方儲庫偏移
4. 用獨立標誌層檢驗

基線：以深度增加時表觀年齡不減作參照。

診斷：
- 保留校正後多峰分布
- 檢查切片厚度造成的混合

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。boundary cm, years, SE, z 0.5 253.5 42.2 6.01
boundary cm, years, SE, z 1.0 -201.9 42.3 -4.77
boundary cm, years, SE, z 1.5 62.8 40.6 1.55
boundary cm, years, SE, z 2.0 343.3 41.0 8.37
boundary cm, years, SE, z 2.5 -45.9 41.8 -1.1
boundary cm, years, SE, z 3.0 486.6 46.6 10.44
boundary cm, years, SE, z 3.5 -383.1 46.3 -8.28
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：列出穩健的倒置區及仍待外部定年的事件候選。

## 已執行的數值核對

逐對計算表 1 頂部八片的傳統碳年差與分析誤差。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-033/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-033/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://www.u-tokyo.ac.jp/focus/en/press/z0508_00482.html>) 東京大學團隊在熊野灘岩芯進行高密度放射性碳定年。
- [1](<https://doi.org/10.1017/RDC.2026.10255>) 逐列核對表 1 最上方八段 F¹⁴C、誤差及校正年代欄。
- [3](<https://www.cambridge.org/core/services/aop-cambridge-core/content/view/E11AED48E35794E40D7297F81730DE21/S0033822226102550a.pdf/sequential_highdensity_radiocarbon_dating_to_detect_invisible_event_layers_in_marine_sediments.pdf>) 與主文同一研究，供定位公式與圖表。逐列核對表 1 最上方八段 F¹⁴C、誤差及校正年代欄。
- [4](<https://doi.org/10.1017/RDC.2020.68>) 區分海洋校正曲線、地方儲庫偏移與原始活度。
- [5](<https://doi.org/10.1017/S0033822200003672>) 傳統碳年及活度報告慣例，供對照 8033 年係數。

## 參考文獻

[1] Akiko Omura, Yusuke Yokoyama, Shoko Hirabayashi, Yosuke Miyairi 等. Sequential high-density radiocarbon dating to detect invisible event layers in marine sediments. 2026. Radiocarbon 原始研究. https://doi.org/10.1017/RDC.2026.10255
DOI: 10.1017/RDC.2026.10255
查核範圍：逐列核對表 1 最上方八段 F¹⁴C、誤差及校正年代欄。

[2] 東京大學. Underwater record of “hidden” disasters discovered | The University of Tokyo. 2026. 校方研究說明. https://www.u-tokyo.ac.jp/focus/en/press/z0508_00482.html
DOI: 未提供
查核範圍：東京大學團隊在熊野灘岩芯進行高密度放射性碳定年。

[3] Akiko Omura, Yusuke Yokoyama, Shoko Hirabayashi, Yosuke Miyairi 等. 開放全文 · 岩芯的年代倒置如何揭露看不見的搬運層. 2026. 同篇公開版本. https://www.cambridge.org/core/services/aop-cambridge-core/content/view/E11AED48E35794E40D7297F81730DE21/S0033822226102550a.pdf/sequential_highdensity_radiocarbon_dating_to_detect_invisible_event_layers_in_marine_sediments.pdf
DOI: 未提供
查核範圍：與主文同一研究，供定位公式與圖表。逐列核對表 1 最上方八段 F¹⁴C、誤差及校正年代欄。

[4] T. J. Heaton 等. Marine20—The Marine Radiocarbon Age Calibration Curve (0–55,000 cal BP). 2020. 延伸論文. https://doi.org/10.1017/RDC.2020.68
DOI: 10.1017/RDC.2020.68
查核範圍：區分海洋校正曲線、地方儲庫偏移與原始活度。

[5] M. Stuiver、H. A. Polach. Discussion: Reporting of ¹⁴C Data. 1977. 方法原文. https://doi.org/10.1017/S0033822200003672
DOI: 10.1017/S0033822200003672
查核範圍：傳統碳年及活度報告慣例，供對照 8033 年係數。


---

# 超級神岡的太陽微中子精度由什麼限制

Solar neutrino measurements using the full data period of Super-Kamiokande-IV

學門：P08, E05, M06
機構：東京大學
關係：東京大學宇宙線研究所神岡團隊參與 Super-Kamiokande 國際合作。作者單位見原文，實驗頁介紹觀測設施。
機構 ni2026-016：東京大學宇宙線研究所神岡團隊參與 Super-Kamiokande 國際合作。作者單位見原文，實驗頁介紹觀測設施。 [1](<https://doi.org/10.1103/PhysRevD.109.092001>) [2](<https://www-sk.icrr.u-tokyo.ac.jp/en/sk/>)
狀態：已核算指定推論。核對表 I 總天數、第四期淨率及條件式曝光收益。
查核：2026-12-06

## 研究問題

第四期累積六萬多個訊號後，再多一倍觀測時間能改善多少通量精度？

先區分擬合的太陽事件與全部觸發計數，再區分電子味等效通量與太陽總通量。不同味的散射截面不一樣，事件數必須經能量響應積分才有物理解釋。

## 前沿意義

低能門檻擴大物質效應轉折區的覆蓋，也增加背景與增益漂移的影響。觀測時間收益取決於可校正誤差比例。

## 先備理論

- 彈性散射
- 混合角
- 概似估計

## 形式系統

```text
μᵢ=T∫Φ(E)[PₑₑKₑᵢ+(1−Pₑₑ)Kₓᵢ]dE+bᵢ
```

- T 有效時間
- Pₑₑ 存活率
- b 背景
- x 其他活性味

假設：
- 僅考慮活性味轉換
- 曝光外推假定系統誤差固定

核 K 吸收靶數、截面、重建與選取效率。

## 核心理論推導

### 1. 合併時間

```text
T=ΣTₚ
```

四期有效觀測日相加，先不假定相同效率。 [1](<https://doi.org/10.1103/PhysRevD.109.092001>) [3](<https://arxiv.org/pdf/2312.12907>)

成立條件：觀測不重疊

### 2. 換算淨率

```text
r=65443/2970
```

得到第四期分析窗中每日約 22 個擬合訊號。 [1](<https://doi.org/10.1103/PhysRevD.109.092001>) [3](<https://arxiv.org/pdf/2312.12907>)

成立條件：使用摘要中心值

### 3. 辨認等效通量

```text
Φ_eq≈Φ[Pₑₑ+(1−Pₑₑ)Kₓ/Kₑ]
```

以電子核除訊號，其他味仍貢獻一部分。 [1](<https://doi.org/10.1103/PhysRevD.109.092001>) [4](<https://doi.org/10.1103/PhysRevLett.112.091805>)

成立條件：窄能箱示意，寬譜須積分

### 4. 合併方差

```text
s²=0.014²+0.040²
```

系統項占總方差約 89%，單純增加事件的收益有限。 [1](<https://doi.org/10.1103/PhysRevD.109.092001>) [3](<https://arxiv.org/pdf/2312.12907>)

成立條件：兩類誤差不相關

### 5. 外推曝光

```text
s(k)=√(0.014²/k+0.040²)
```

以 k 倍有效曝光縮小統計項。極限仍為 0.040。 [1](<https://doi.org/10.1103/PhysRevD.109.092001>) [3](<https://arxiv.org/pdf/2312.12907>)

成立條件：背景比例、儀器及系統預算不變

## 證據與結果

表 I 四期有效時間合計 5805 天，第四期 2970 天，門檻為 3.49 MeV。 [1](<https://doi.org/10.1103/PhysRevD.109.092001>) [3](<https://arxiv.org/pdf/2312.12907>)

證據閱讀範圍：full-text
限制：各期門檻和效率不同，天數不能直接當作合併權重。

第四期等效通量為 2.314±0.014（統計）±0.040（系統），單位百萬每平方公分每秒。 [1](<https://doi.org/10.1103/PhysRevD.109.092001>) [3](<https://arxiv.org/pdf/2312.12907>)

證據閱讀範圍：full-text
限制：這是按純電子味無振盪換算的通量。

## 方法

- 逐期整理門檻與效率
- 卷積散射核
- 加入共同校正參數

## 未解問題

- 以校正期為階層估計增益漂移，低能譜斜率與通量歸一化的協方差如何變化？（編輯延伸提案）[1](<https://doi.org/10.1103/PhysRevD.109.092001>) [3](<https://arxiv.org/pdf/2312.12907>)
- 日夜比值能抵銷多少共同尺度誤差，還有哪些會隨太陽天頂角改變的背景？（編輯延伸提案）[1](<https://doi.org/10.1103/PhysRevD.109.092001>) [4](<https://doi.org/10.1103/PhysRevLett.112.091805>)

## 重現研究設計：核對表 I 總天數、第四期淨率及條件式曝光收益。

輸入：摘要 65443 個擬合事件及兩類通量誤差，表 I 各期日數。

1. 逐期整理門檻與效率
2. 卷積散射核
3. 加入共同校正參數
4. 比較日夜譜聯合擬合

基線：與所有誤差皆按曝光平方根下降的假說比較。

診斷：
- 檢查低能背景
- 掃描跨期增益相關

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。days 5805 events/day 22.0347 sigma now, doubled 0.04237924020083418 0.04120679555607303 gain 0.02767
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：拆開曝光與校正改善各自的精度貢獻。

## 已執行的數值核對

核對表 I 總天數、第四期淨率及條件式曝光收益。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-034/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-034/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://www-sk.icrr.u-tokyo.ac.jp/en/sk/>) 東京大學宇宙線研究所神岡團隊參與 Super-Kamiokande 國際合作。作者單位見原文，實驗頁介紹觀測設施。
- [1](<https://doi.org/10.1103/PhysRevD.109.092001>) 核對作者稿摘要的訊號與通量誤差、表 I 四期有效天數和反沖電子門檻。
- [3](<https://arxiv.org/pdf/2312.12907>) 與主文同一研究，供定位公式與圖表。核對作者稿摘要的訊號與通量誤差、表 I 四期有效天數和反沖電子門檻。
- [4](<https://doi.org/10.1103/PhysRevLett.112.091805>) 閱讀日夜比較如何消去部分共同通量尺度。

## 參考文獻

[1] K. Abe 等, Super-Kamiokande Collaboration. Solar neutrino measurements using the full data period of Super-Kamiokande-IV. 2024. Physical Review D 原始研究. https://doi.org/10.1103/PhysRevD.109.092001
DOI: 10.1103/PhysRevD.109.092001
查核範圍：核對作者稿摘要的訊號與通量誤差、表 I 四期有效天數和反沖電子門檻。

[2] 東京大學. Super-Kamiokande 實驗介紹. 頁面未標年份. 校方研究說明. https://www-sk.icrr.u-tokyo.ac.jp/en/sk/
DOI: 未提供
查核範圍：東京大學宇宙線研究所神岡團隊參與 Super-Kamiokande 國際合作。作者單位見原文，實驗頁介紹觀測設施。

[3] K. Abe 等, Super-Kamiokande Collaboration. arXiv 2312.12907 · 超級神岡的太陽微中子精度由什麼限制. 2023. 同篇作者稿. https://arxiv.org/pdf/2312.12907
DOI: 未提供
查核範圍：與主文同一研究，供定位公式與圖表。核對作者稿摘要的訊號與通量誤差、表 I 四期有效天數和反沖電子門檻。

[4] K. Abe 等. First Indication of Terrestrial Matter Effects on Solar Neutrino Oscillation. 2014. 延伸論文. https://doi.org/10.1103/PhysRevLett.112.091805
DOI: 10.1103/PhysRevLett.112.091805
查核範圍：閱讀日夜比較如何消去部分共同通量尺度。


---

# 黑洞鐵線紅翼需要哪一種光譜模型

XRISM Time-resolved Fe Kα Spectroscopy of NGC 4395: Time-variable Inner-disk Emission

學門：E05, M06, P06
機構：大阪大學
關係：大阪大學理學研究科川室太希等結合 XRISM 與 NuSTAR 研究 NGC 4395。
機構 ni2026-094：大阪大學理學研究科川室太希等結合 XRISM 與 NuSTAR 研究 NGC 4395。 [1](<https://doi.org/10.3847/2041-8213/ae796e>) [2](<https://resou.osaka-u.ac.jp/ja/research/2026/20260709_1>)
狀態：已核算指定推論。由表 1 十列 C 與自由度重算資訊準則，逐列比對刊列值。
查核：2026-12-06

## 研究問題

資料明顯偏好增加寬線，是否也同樣精確地選出了發射盤外半徑？

在同一平均光譜上分開提出兩個問題。先比較有無寬成分，再固定參數個數比較兩個盤外半徑。表中的差值沿各自父模型計算。

## 前沿意義

窄線與低能紅翼能分開時，仍有多種反射幾何產生類似譜形。時間變化提供平均譜以外的辨識資訊。

## 先備理論

- 卜瓦松概似
- 資訊準則
- 相對論頻移

## 形式系統

```text
IC=C+2k+2k(k+1)/(n−k−1)
```

- C 計數偏差統計量
- k 自由參數數
- n 擬合箱數

假設：
- 各分支使用相同能箱
- 採與表值相容的 n=1945

表列數值與帶有限樣本修正的形式相符。這裡由表值逆向核算。

## 核心理論推導

### 1. 計數概似

```text
C=2Σ[μ−y+y ln(y/μ)]
```

從 Poisson 飽和模型扣除共同常數，零計數的對數項取極限零。 [1](<https://doi.org/10.3847/2041-8213/ae796e>) [4](<https://doi.org/10.1086/156922>)

成立條件：μ 正且能箱條件獨立

### 2. 數參數

```text
k=n−ν
```

取 M0 三參數配 1942 自由度，推得 n=1945，再按各列反推 k。 [1](<https://doi.org/10.3847/2041-8213/ae796e>) [3](<https://arxiv.org/pdf/2606.21180>)

成立條件：採可重建表值的參數計數慣例

### 3. 加有限樣本項

```text
IC−C=2k+2k(k+1)/(1945−k−1)
```

M4a 有九參數，修正約 0.093，能解釋表中小數。 [1](<https://doi.org/10.3847/2041-8213/ae796e>) [3](<https://arxiv.org/pdf/2606.21180>)

成立條件：同一資料集，n 大於 k+1

### 4. 沿父節點比較

```text
ΔIC₄ₐ=2014.38−2037.57
```

M4a 與 M3 都從 M2 分出，不能把相鄰列依序相減。 [1](<https://doi.org/10.3847/2041-8213/ae796e>) [3](<https://arxiv.org/pdf/2606.21180>)

成立條件：使用印刷精度

### 5. 比較同維度盤線

```text
IC₄ᵦ−IC₄ₐ=1997.07−1996.29
```

懲罰完全消去。相對支持指標 exp(−0.78/2) 約 0.68，兩者仍接近。 [1](<https://doi.org/10.3847/2041-8213/ae796e>) [3](<https://arxiv.org/pdf/2606.21180>)

成立條件：僅比較這兩個候選，指標非後驗機率

## 證據與結果

表 1 從 M2 加入 M4a 盤線後，資訊準則下降約 23.19。 [1](<https://doi.org/10.3847/2041-8213/ae796e>) [3](<https://arxiv.org/pdf/2606.21180>)

證據閱讀範圍：full-text
限制：此差值僅相對 M2，不能轉成發現顯著度。

固定外半徑為 200 與 1000 重力半徑的 M4a、M4b 只差約 0.78。作者另分析內盤隨時間改變。 [1](<https://doi.org/10.3847/2041-8213/ae796e>) [3](<https://arxiv.org/pdf/2606.21180>)

證據閱讀範圍：full-text
限制：平均譜核算無法重建分段發射史。

## 方法

- 取得 Resolve 譜與響應
- 固定一致的能箱遮罩
- 逐父節點重新優化

## 未解問題

- 若讓盤傾角與連續譜斜率跨時間段部分共享，紅翼變化是否仍需要可變內半徑？（編輯延伸提案）[1](<https://doi.org/10.3847/2041-8213/ae796e>) [2](<https://resou.osaka-u.ac.jp/ja/research/2026/20260709_1>)
- 以無寬線的 Poisson 合成譜重做模型搜尋，最佳改善量的尾端分布如何？（編輯延伸提案）[1](<https://doi.org/10.3847/2041-8213/ae796e>) [4](<https://doi.org/10.1086/156922>)

## 重現研究設計：由表 1 十列 C 與自由度重算資訊準則，逐列比對刊列值。

輸入：作者稿表 1 的 M0 至 M7b，未含帶撇號支線。箱數由基準列推定。

1. 取得 Resolve 譜與響應
2. 固定一致的能箱遮罩
3. 逐父節點重新優化
4. 對時間切分做留段預測

基線：純 C+2k 與加入有限樣本修正的殘差比較。

診斷：
- 檢查邊界參數
- 改變連續譜形式

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。IC 2085.562 2039.761 2037.573 2017.423 2014.383 2015.163 2026.183 2019.418 2014.644 2014.454 M4a-M2 -23.19 M4b-M4a 0.78
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：確認表值算術，另評估盤線在不同時間窗的預測力。

## 已執行的數值核對

由表 1 十列 C 與自由度重算資訊準則，逐列比對刊列值。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-035/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-035/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://resou.osaka-u.ac.jp/ja/research/2026/20260709_1>) 大阪大學理學研究科川室太希等結合 XRISM 與 NuSTAR 研究 NGC 4395。
- [1](<https://doi.org/10.3847/2041-8213/ae796e>) 核對作者稿表 1 時間平均譜的父模型、自由度、C 值及資訊準則，另讀時間分段解釋。
- [3](<https://arxiv.org/pdf/2606.21180>) 與主文同一研究，供定位公式與圖表。核對作者稿表 1 時間平均譜的父模型、自由度、C 值及資訊準則，另讀時間分段解釋。
- [4](<https://doi.org/10.1086/156922>) 連結稀疏光子計數的 Poisson 概似。

## 參考文獻

[1] Taiki Kawamuro, Satoshi Yamada, Hirofumi Noda, Yoshiyuki Inoue 等. XRISM Time-resolved Fe Kα Spectroscopy of NGC 4395: Time-variable Inner-disk Emission. 2026. The Astrophysical Journal Letters 原始研究. https://doi.org/10.3847/2041-8213/ae796e
DOI: 10.3847/2041-8213/ae796e
查核範圍：核對作者稿表 1 時間平均譜的父模型、自由度、C 值及資訊準則，另讀時間分段解釋。

[2] 大阪大學. ＼銀河の“最深部”の動きをX線で追う！／ ブラックホール時空に振り回される物質たち - ResOU. 2026. 校方研究說明. https://resou.osaka-u.ac.jp/ja/research/2026/20260709_1
DOI: 未提供
查核範圍：大阪大學理學研究科川室太希等結合 XRISM 與 NuSTAR 研究 NGC 4395。

[3] Taiki Kawamuro, Satoshi Yamada, Hirofumi Noda, Yoshiyuki Inoue 等. arXiv 2606.21180 · 黑洞鐵線紅翼需要哪一種光譜模型. 2026. 同篇作者稿. https://arxiv.org/pdf/2606.21180
DOI: 未提供
查核範圍：與主文同一研究，供定位公式與圖表。核對作者稿表 1 時間平均譜的父模型、自由度、C 值及資訊準則，另讀時間分段解釋。

[4] W. Cash. Parameter estimation in astronomy through application of the likelihood ratio. 1979. 延伸論文. https://doi.org/10.1086/156922
DOI: 10.1086/156922
查核範圍：連結稀疏光子計數的 Poisson 概似。


---

# 圓規座星系的鐵線光回聲如何約束三維位置

Possible time-variable iron-Kα emission in the circumnuclear region of the Circinus galaxy

學門：E05, P03, M06
機構：大阪大學
關係：大阪大學理學研究科宮本愛子、川室太希等比較圓規座星系的空間分區光譜。
機構 ni2026-094：大阪大學理學研究科宮本愛子、川室太希等比較圓規座星系的空間分區光譜。 [1](<https://doi.org/10.1093/pasj/psag002>) [2](<https://resou.osaka-u.ac.jp/ja/research/2026/20260302_1>)
狀態：已核算指定推論。用表 2 前兩期中心值核算東西雙比與隱含連續譜比。
查核：2026-12-06

## 研究問題

東側鐵線變暗而西側近似不變，能否直接量出兩團氣體的前後距離？

空間分區把中央光源的歷史分成不同延遲的回聲。但線通量與等值寬度回答不同問題，必須先排除連續譜改變及中央亮源溢入。

## 前沿意義

延遲同時混合照明歷史和氣體分布。少數歷元能檢查恆定性，若缺少直接光變時鐘則仍有深度退化。

## 先備理論

- 光行時
- 卷積
- 低計數光譜

## 形式系統

```text
cτ=√(R²+z²)−z
```

- R 投影距離
- z 朝觀測者為正
- τ 延遲

假設：
- 遠場觀測
- 先考慮單次再處理與固定幾何

相對直達光，多走的距離由投影半徑與視線深度共同決定。

## 核心理論推導

### 1. 區分線與背景

```text
EW≈F_line/f_cont(E₀)
```

窄線面積除局部連續譜密度得到能量寬度。 [1](<https://doi.org/10.1093/pasj/psag002>) [3](<https://arxiv.org/pdf/2601.13660>)

成立條件：連續譜在窄線附近平緩

### 2. 消去共同尺度

```text
D=(F_E₂/F_E₁)/(F_W₂/F_W₁)
```

同一歷元共用的乘性校正相消，但加性核光污染仍在。 [1](<https://doi.org/10.1093/pasj/psag002>) [3](<https://arxiv.org/pdf/2601.13660>)

成立條件：各分母為正

### 3. 推導路程差

```text
Δℓ=√(R²+z²)+(D₀−z)−D₀
```

源至雲再至地球，扣掉直達路程 D₀。 [1](<https://doi.org/10.1093/pasj/psag002>) [3](<https://arxiv.org/pdf/2601.13660>)

成立條件：D₀ 遠大於雲尺度

### 4. 反解回聲面

```text
z=[R²−(cτ)²]/(2cτ)
```

指定延遲後才得到拋物面上的深度。兩次觀測的時間差不自動等於 τ。 [1](<https://doi.org/10.1093/pasj/psag002>) [3](<https://arxiv.org/pdf/2601.13660>)

成立條件：τ 正且能辨認同一次照明

### 5. 擴展至雲群

```text
Fᵣ(t)=∫Ψᵣ(τ)L(t−τ)dτ+Bᵣ(t)
```

延遲核吸收雲厚度與螢光效率。需共同約束光源史與污染。 [1](<https://doi.org/10.1093/pasj/psag002>) [4](<https://cxc.harvard.edu/cda/>)

成立條件：近線性響應

## 證據與結果

表 2 在 2000 年 3 月與 6 月給出東區線通量中心值 0.75、0.38，西區均約 0.85，單位 10⁻¹³ erg cm⁻² s⁻¹。 [1](<https://doi.org/10.1093/pasj/psag002>) [3](<https://arxiv.org/pdf/2601.13660>)

證據閱讀範圍：full-text
限制：單對數值有明顯不確定度，不能單獨確立變化。

西區兩期等值寬度中心值從 2.4 到 1.3 keV，說明線通量與相對連續譜強度有別。 [1](<https://doi.org/10.1093/pasj/psag002>) [3](<https://arxiv.org/pdf/2601.13660>)

證據閱讀範圍：full-text
限制：等值寬度與通量的估計相關。作者以更多歷元討論可能回聲。

## 方法

- 按歷元重建事件與響應
- 模擬核源溢入
- 聯合擬合各區線與連續譜

## 未解問題

- 在同時估計核源點擴散翼與各區背景後，哪些分區仍排斥恆定線通量？（編輯延伸提案）[1](<https://doi.org/10.1093/pasj/psag002>) [4](<https://cxc.harvard.edu/cda/>)
- 若加入獨立分子氣體速度先驗，哪些前後位置分支可以排除？（編輯延伸提案）[1](<https://doi.org/10.1093/pasj/psag002>) [3](<https://arxiv.org/pdf/2601.13660>)

## 重現研究設計：用表 2 前兩期中心值核算東西雙比與隱含連續譜比。

輸入：2000 年 3 月 14 日與 6 月 16 日 E、W 區通量及等值寬度。

1. 按歷元重建事件與響應
2. 模擬核源溢入
3. 聯合擬合各區線與連續譜
4. 比較恆定及延遲響應模型

基線：若只有共同乘性漂移，雙比應為一。

診斷：
- 保留非偵測上限
- 檢查核源污染的方位依賴

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。double ratio 0.5067 W implied continuum ratio 1.8462
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：分別給出時間變化證據與仍允許的延遲族。

## 已執行的數值核對

用表 2 前兩期中心值核算東西雙比與隱含連續譜比。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-036/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-036/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://resou.osaka-u.ac.jp/ja/research/2026/20260302_1>) 大阪大學理學研究科宮本愛子、川室太希等比較圓規座星系的空間分區光譜。
- [1](<https://doi.org/10.1093/pasj/psag002>) 核對作者稿表 2 在 2000 年兩次觀測的東西區鐵線通量及等值寬度，對照圖 6 的長期光變。
- [3](<https://arxiv.org/pdf/2601.13660>) 與主文同一研究，供定位公式與圖表。核對作者稿表 2 在 2000 年兩次觀測的東西區鐵線通量及等值寬度，對照圖 6 的長期光變。
- [4](<https://cxc.harvard.edu/cda/>) 依原文表 1 的觀測編號取得各期事件與校正資料。

## 參考文獻

[1] Aiko Miyamoto, Taiki Kawamuro, Hirokazu Odaka, Takuma Izumi 等. Possible time-variable iron-Kα emission in the circumnuclear region of the Circinus galaxy. 2026. Publications of the Astronomical Society of Japan 原始研究. https://doi.org/10.1093/pasj/psag002
DOI: 10.1093/pasj/psag002
查核範圍：核對作者稿表 2 在 2000 年兩次觀測的東西區鐵線通量及等值寬度，對照圖 6 的長期光變。

[2] 大阪大學. 超巨大ブラックホール周辺のX線エコーで 銀河中心の構造を解明 - ResOU. 2026. 校方研究說明. https://resou.osaka-u.ac.jp/ja/research/2026/20260302_1
DOI: 未提供
查核範圍：大阪大學理學研究科宮本愛子、川室太希等比較圓規座星系的空間分區光譜。

[3] Aiko Miyamoto, Taiki Kawamuro, Hirokazu Odaka, Takuma Izumi 等. arXiv 2601.13660 · 圓規座星系的鐵線光回聲如何約束三維位置. 2026. 同篇作者稿. https://arxiv.org/pdf/2601.13660
DOI: 未提供
查核範圍：與主文同一研究，供定位公式與圖表。核對作者稿表 2 在 2000 年兩次觀測的東西區鐵線通量及等值寬度，對照圖 6 的長期光變。

[4] Chandra X-ray Center. Chandra Data Archive. 頁面未標年份. 資料入口. https://cxc.harvard.edu/cda/
DOI: 未提供
查核範圍：依原文表 1 的觀測編號取得各期事件與校正資料。


---

# 磁暴時地球來源重離子掌握了多少環電流能量

Extreme dominance of Earth-origin heavy ions in the intense ring current near the Earth during the May 2024 super geomagnetic storm

學門：P02, E02, P01
機構：大阪大學
關係：大阪大學理學研究科横田勝一郎參與 Kitamura 等的 Arase 環電流研究。
機構 ni2026-094：大阪大學理學研究科横田勝一郎參與 Kitamura 等的 Arase 環電流研究。 [1](<https://doi.org/10.1126/sciadv.aee1069>) [2](<https://resou.osaka-u.ac.jp/ja/research/2026/20260627_1>)
狀態：已核算指定推論。由圖 4 正文上界重算兩軌重輕能量比，另測試純輕漏量情境。
查核：2026-12-06

## 研究問題

為何不能把重離子占環電流能量的比例直接當作氧離子數量比例？

Arase 沿軌道把粒子依質量電荷比分開。每個物種對環電流能量的貢獻還受能譜加權。用輕離子總份額的上界，可以不假設各重離子的精確比例，先檢查重離子主導是否成立。

## 前沿意義

太陽風提供外部驅動，地球高層大氣也供應粒子。將注入、加速與選擇性流失分開，才可能解釋磁暴高峰時的組成。

## 先備理論

- 速度分布
- 動理論
- 組成資料

## 形式系統

```text
Uₛ=∫(mₛv²/2) fₛ(v)d³v
```

- s 物種
- f 速度分布
- U 動能密度

假設：
- 非相對論
- 比較同一觀測區間與納入物種

速度分布的二階矩決定動能密度，零階矩才是數密度。

## 核心理論推導

### 1. 從通量到密度

```text
dnₛ=jₛ(E,Ω)dE dΩ/vₛ(E)
```

穿越面積的速率要除粒速才成局部數密度。 [1](<https://doi.org/10.1126/sciadv.aee1069>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13308607/>)

成立條件：方向微分通量採垂直入射面定義

### 2. 按能量加權

```text
Uₛ=∫E dnₛ=nₛ⟨E⟩ₛ
```

兩粒子群即使數量相同，能量貢獻也可能不同。 [1](<https://doi.org/10.1126/sciadv.aee1069>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13308607/>)

成立條件：先把每電荷能量換成粒子能量

### 3. 封閉分組

```text
h=1−ℓ
```

把氫與氦合為 ℓ，其餘量測成分合為 h。 [1](<https://doi.org/10.1126/sciadv.aee1069>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13308607/>)

成立條件：分母與圖 4 相同

### 4. 界定優勢

```text
h/ℓ>(1−b)/b
```

由 ℓ 小於 b 得兩軌比值下界約 6.14 與 2.125。 [1](<https://doi.org/10.1126/sciadv.aee1069>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13308607/>)

成立條件：輕成分為正，採報告的近似界限

### 5. 壓力測試

```text
h′=h/(1+u)
```

若另有相對已量能量為 u 的純輕成分，降到一半需 u≥2h−1。 [1](<https://doi.org/10.1126/sciadv.aee1069>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13308607/>)

成立條件：漏量全分給輕離子的極端假設

## 證據與結果

作者給出第 2、3 軌氫與兩種氦合計分別低於 14% 與 32%，近峰值時地球來源重離子主導能量。 [1](<https://doi.org/10.1126/sciadv.aee1069>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13308607/>)

證據閱讀範圍：full-text
限制：這是軌道及儀器涵蓋範圍內的結果。

正常模式下部分氮氧訊號無法分離，合併重成分仍可檢查能量優勢。 [1](<https://doi.org/10.1126/sciadv.aee1069>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13308607/>)

證據閱讀範圍：full-text
限制：來源歸類有物理假設，不能逐粒追蹤來源。

## 方法

- 依儀器模式切分軌道
- 轉換每電荷能量及粒速
- 按角度與能量積分

## 未解問題

- 若未覆蓋能段偏向質子，至少還要漏掉多少能量才會推翻重離子過半？（編輯延伸提案）[1](<https://doi.org/10.1126/sciadv.aee1069>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13308607/>)
- 把冷電漿平均質量與高能通量在相同磁殼配對，兩者上升有沒有時間差？（編輯延伸提案）[1](<https://doi.org/10.1126/sciadv.aee1069>) [4](<https://doi.org/10.1186/s40623-026-02452-5>)

## 重現研究設計：由圖 4 正文上界重算兩軌重輕能量比，另測試純輕漏量情境。

輸入：第 2、3 軌的輕成分上界取 0.14、0.32。

1. 依儀器模式切分軌道
2. 轉換每電荷能量及粒速
3. 按角度與能量積分
4. 以不同尾譜外推比較

基線：不補入未量能量時，重成分分率分別高於約 0.86、0.68。

診斷：
- 檢查物種串擾
- 限制在共同磁殼區間重算

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。2 heavy lower bound, ratio bound, missing light threshold (limiting case) 0.86 6.1429 0.72
3 heavy lower bound, ratio bound, missing light threshold (limiting case) 0.68 2.125 0.36
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：區分儀器區間內穩健的能量優勢與全域外推。

## 已執行的數值核對

由圖 4 正文上界重算兩軌重輕能量比，另測試純輕漏量情境。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-037/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-037/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://resou.osaka-u.ac.jp/ja/research/2026/20260627_1>) 大阪大學理學研究科横田勝一郎參與 Kitamura 等的 Arase 環電流研究。
- [1](<https://doi.org/10.1126/sciadv.aee1069>) 核對圖 4 D 至 F 及正文對第 2、3 軌的輕離子能量上界與質量分辨限制。
- [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13308607/>) 與主文同一研究，供定位公式與圖表。核對圖 4 D 至 F 及正文對第 2、3 軌的輕離子能量上界與質量分辨限制。
- [4](<https://doi.org/10.1186/s40623-026-02452-5>) 對照同次磁暴由磁力計推估的冷電漿平均質量。

## 參考文獻

[1] Naritoshi Kitamura, Kazuhiro Yamamoto, Shoichiro Yokota, Satoshi Kasahara 等. Extreme dominance of Earth-origin heavy ions in the intense ring current near the Earth during the May 2024 super geomagnetic storm. 2026. Science Advances 原始研究. https://doi.org/10.1126/sciadv.aee1069
DOI: 10.1126/sciadv.aee1069
查核範圍：核對圖 4 D 至 F 及正文對第 2、3 軌的輕離子能量上界與質量分辨限制。

[2] 大阪大學. 巨大磁気嵐発達のカギは圧倒的な割合の地球起源重イオン - ResOU. 2026. 校方研究說明. https://resou.osaka-u.ac.jp/ja/research/2026/20260627_1
DOI: 未提供
查核範圍：大阪大學理學研究科横田勝一郎參與 Kitamura 等的 Arase 環電流研究。

[3] Naritoshi Kitamura, Kazuhiro Yamamoto, Shoichiro Yokota, Satoshi Kasahara 等. 開放全文 · 磁暴時地球來源重離子掌握了多少環電流能量. 2026. 同篇公開版本. https://pmc.ncbi.nlm.nih.gov/articles/PMC13308607/
DOI: 未提供
查核範圍：與主文同一研究，供定位公式與圖表。核對圖 4 D 至 F 及正文對第 2、3 軌的輕離子能量上界與質量分辨限制。

[4] Y. Obana 等. Extreme O⁺ enrichment in the deep inner magnetosphere: the May 2024 geomagnetic storm. 2026. 延伸論文. https://doi.org/10.1186/s40623-026-02452-5
DOI: 10.1186/s40623-026-02452-5
查核範圍：對照同次磁暴由磁力計推估的冷電漿平均質量。


---

# 磁力線變慢時如何推估氧離子富集

Extreme O⁺ enrichment in the deep inner magnetosphere: the May 2024 geomagnetic storm

學門：P02, E02, P03
機構：大阪大學
關係：九州大學 Obana 與大阪大學理學研究科横田勝一郎等結合地面磁力計及 Arase 衛星。
機構 ni2026-094：九州大學 Obana 與大阪大學理學研究科横田勝一郎等結合地面磁力計及 Arase 衛星。 [1](<https://doi.org/10.1186/s40623-026-02452-5>) [2](<https://resou.osaka-u.ac.jp/ja/research/2026/20260618_1>)
狀態：已核算指定推論。用正文密度區間推算固定場形頻率，再以刻意錯配示範物理界限。
查核：2026-12-06

## 研究問題

能否把地面反演的最大質量密度除以附近衛星電子密度，直接讀出氧比例？

磁力線共振提供沿場質量負載的訊息，衛星量到局地電子密度。兩者需配對到同一磁殼、地方時與時段，才能轉為平均每電荷質量。

## 前沿意義

磁暴同時改變磁場幾何和離子組成。跨站硬配可能得到超過純氧的平均質量，這提供一個可查錯的物理界限。

## 先備理論

- 磁流體力學
- 駐波
- 電中性

## 形式系統

```text
f₁≈[2∫ds/v_A]⁻¹，v_A=B/√(μ₀ρ)
```

- B 磁場
- ρ 質量密度
- nₑ 電子密度
- x 氧數分率

假設：
- 行時近似忽略端點相移
- 成分反演示例只允許單價氫與氧

兩端之間的往返時間決定基頻的量級。

## 核心理論推導

### 1. 寫出波速

```text
v_A²=B²/(μ₀ρ)
```

磁張力提供回復力，質量密度決定慣性。 [1](<https://doi.org/10.1186/s40623-026-02452-5>) [3](<https://link.springer.com/article/10.1186/s40623-026-02452-5>)

成立條件：低頻理想磁流體

### 2. 積分行時

```text
T≈2∫√(μ₀ρ)ds/B
```

一個往返給基模週期量級。 [1](<https://doi.org/10.1186/s40623-026-02452-5>) [3](<https://link.springer.com/article/10.1186/s40623-026-02452-5>)

成立條件：固定反射端與可辨基模

### 3. 固定形狀縮放

```text
f/f₀≈√(ρ₀/ρ)
```

整條線密度同倍增加，行時按平方根增加。 [1](<https://doi.org/10.1186/s40623-026-02452-5>) [3](<https://link.springer.com/article/10.1186/s40623-026-02452-5>)

成立條件：幾何與 B 不變，僅作靈敏度核算

### 4. 用準中性封閉

```text
ρ/nₑ≈1+15x
```

以 amu 計，氫氧每粒各帶一正電，故平均質量線性混合。 [1](<https://doi.org/10.1186/s40623-026-02452-5>) [3](<https://link.springer.com/article/10.1186/s40623-026-02452-5>)

成立條件：同地同時且無其他離子

### 5. 檢查可行域

```text
1≤ρ/nₑ≤16
```

跨位置示範得到 35000/1500≈23.3，超出二元模型。應退回配對與成分假設。 [1](<https://doi.org/10.1186/s40623-026-02452-5>) [3](<https://link.springer.com/article/10.1186/s40623-026-02452-5>)

成立條件：故意錯配的反例，未重算作者氧分率

## 證據與結果

安靜期例子約 18 mHz、3000 amu/cm³，擾動時該段分析得到約 10000 至 25000 amu/cm³。 [1](<https://doi.org/10.1186/s40623-026-02452-5>) [3](<https://link.springer.com/article/10.1186/s40623-026-02452-5>)

證據閱讀範圍：full-text
限制：由頻率換密度需要磁場與沿線分布模型。

WAI–OAK 的峰值約 35000 amu/cm³。結合衛星後作者推論部分區域氧分率超過九成。 [1](<https://doi.org/10.1186/s40623-026-02452-5>) [2](<https://resou.osaka-u.ac.jp/ja/research/2026/20260618_1>)

證據閱讀範圍：full-text
限制：不可將此峰值和另一磁殼約 1500 cm⁻³ 的電子密度硬配。

## 方法

- 重算各站對交叉相位
- 沿擾動磁場解基模
- 按磁殼與時間配對電子密度

## 未解問題

- 若用擾動磁場模型逐時重建場線長度，哪些高氧比例區仍存在？（編輯延伸提案）[1](<https://doi.org/10.1186/s40623-026-02452-5>) [3](<https://link.springer.com/article/10.1186/s40623-026-02452-5>)
- 同一磁殼的能量組成與質量組成聯立時，加入氦能縮小或擴大氧比例範圍多少？（編輯延伸提案）[1](<https://doi.org/10.1186/s40623-026-02452-5>) [4](<https://doi.org/10.1126/sciadv.aee1069>)

## 重現研究設計：用正文密度區間推算固定場形頻率，再以刻意錯配示範物理界限。

輸入：18 mHz 與 3000 為參照。10000、25000 為擾動量級。35000 和 1500 不作有效配對。

1. 重算各站對交叉相位
2. 沿擾動磁場解基模
3. 按磁殼與時間配對電子密度
4. 加入氦作可行域分析

基線：只改密度而固定磁場，以此和完整本徵頻率模型比較。

診斷：
- 檢查諧波錯認
- 剔除時空錯配後重估

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。fixed-field mHz 9.859 6.235 deliberately mismatched amu/electron 23.333
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：交付可行的氧比例區間及無法配對的觀測清單。

## 已執行的數值核對

用正文密度區間推算固定場形頻率，再以刻意錯配示範物理界限。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-038/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-038/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://resou.osaka-u.ac.jp/ja/research/2026/20260618_1>) 九州大學 Obana 與大阪大學理學研究科横田勝一郎等結合地面磁力計及 Arase 衛星。
- [1](<https://doi.org/10.1186/s40623-026-02452-5>) 核對紐西蘭站對的共振頻率、質量密度時序與電子密度比對的地點。
- [3](<https://link.springer.com/article/10.1186/s40623-026-02452-5>) 與主文同一研究，供定位公式與圖表。核對紐西蘭站對的共振頻率、質量密度時序與電子密度比對的地點。
- [4](<https://doi.org/10.1126/sciadv.aee1069>) 對照另一個觀測量，即能量密度按物種的分配。
- [5](<https://ergsc.isee.nagoya-u.ac.jp/index.shtml.en>) 原文資料聲明列出的衛星資料入口。部分其他資料依合作協議提供，這裡沒有重建全套時空配對。

## 參考文獻

[1] Yuki Obana, Naritoshi Kitamura, Atsuki Shinbori, Kazuhiro Yamamoto 等. Extreme O⁺ enrichment in the deep inner magnetosphere: the May 2024 geomagnetic storm. 2026. Earth, Planets and Space 原始研究. https://doi.org/10.1186/s40623-026-02452-5
DOI: 10.1186/s40623-026-02452-5
查核範圍：核對紐西蘭站對的共振頻率、質量密度時序與電子密度比對的地點。

[2] 大阪大學. 巨大磁気嵐が地球大気由来の酸素イオンを宇宙へ大量輸送 - ResOU. 2026. 校方研究說明. https://resou.osaka-u.ac.jp/ja/research/2026/20260618_1
DOI: 未提供
查核範圍：九州大學 Obana 與大阪大學理學研究科横田勝一郎等結合地面磁力計及 Arase 衛星。

[3] Yuki Obana, Naritoshi Kitamura, Atsuki Shinbori, Kazuhiro Yamamoto 等. 開放全文 · 磁力線變慢時如何推估氧離子富集. 2026. 同篇公開版本. https://link.springer.com/article/10.1186/s40623-026-02452-5
DOI: 未提供
查核範圍：與主文同一研究，供定位公式與圖表。核對紐西蘭站對的共振頻率、質量密度時序與電子密度比對的地點。

[4] N. Kitamura 等. Extreme dominance of Earth-origin heavy ions in the intense ring current near the Earth during the May 2024 super geomagnetic storm. 2026. 延伸論文. https://doi.org/10.1126/sciadv.aee1069
DOI: 10.1126/sciadv.aee1069
查核範圍：對照另一個觀測量，即能量密度按物種的分配。

[5] Nagoya University, ERG Science Center. ERG Science Center · Arase data. 頁面未標年份. 研究資料入口. https://ergsc.isee.nagoya-u.ac.jp/index.shtml.en
DOI: 未提供
查核範圍：原文資料聲明列出的衛星資料入口。部分其他資料依合作協議提供，這裡沒有重建全套時空配對。


---

# 聲波如何把電荷密度波鎖在電流平台

Observation of Shapiro Steps in the Charge Density Wave State Induced by Strain on a Piezoelectric Substrate

學門：P07, P03, P02
機構：大阪大學
關係：大阪大學物理團隊藤原浩司、高田真太郎、新見康洋等研究 NbSe₃ 的集體輸運。
機構 ni2026-094：大阪大學物理團隊藤原浩司、高田真太郎、新見康洋等研究 NbSe₃ 的集體輸運。 [1](<https://doi.org/10.1103/p1nh-f6gn>) [2](<https://resou.osaka-u.ac.jp/ja/research/2025/20251217_1>)
狀態：已核算指定推論。由圖 2、3 近似值核算聲功率比例與兩階有效電荷。
查核：2026-12-06

## 研究問題

兩階平台相差約半微安，如何檢驗它們是否對應相同的每週期輸運電荷？

剝除普通導電電流後，滑動電荷密度波的平均相位速度可由平台位置追蹤。把每階電流除以階數與驅動頻率，便能檢查同一集體尺度。

## 前沿意義

平台間距檢查同步，平台寬度隨功率的變化則檢查驅動機制。應變調變釘扎與寄生電驅動可能同時存在。

## 先備理論

- 週期驅動
- 集體輸運
- 微分電阻

## 形式系統

```text
Iₙ=n f Q
```

- n 階數
- f 聲波頻率
- Q 有效電荷
- φ 集體相位

假設：
- 只分析扣除普通通道的電流
- 整數鎖定且活動截面穩定

Q 是集體相位每完整推進一圈通過截面的有效電荷。

## 核心理論推導

### 1. 重建電壓

```text
V(I)−V(0)=∫₀ᴵ(dV/dI′)dI′
```

從微分曲線回到輸運特性。 [1](<https://doi.org/10.1103/p1nh-f6gn>) [3](<https://arxiv.org/pdf/2511.09888>)

成立條件：準靜態單值掃描

### 2. 扣除普通通道

```text
I_c=I−GₙV
```

以線性普通電導為近似，留下集體電流。 [1](<https://doi.org/10.1103/p1nh-f6gn>) [3](<https://arxiv.org/pdf/2511.09888>)

成立條件：Gₙ 在分析範圍內穩定

### 3. 定義相位輸運

```text
I_c=Q⟨φ̇⟩/(2π)
```

每一完整相位週期輸送 Q。 [1](<https://doi.org/10.1103/p1nh-f6gn>) [3](<https://arxiv.org/pdf/2511.09888>)

成立條件：無長期電荷堆積

### 4. 施加同步

```text
φ(t+1/f)−φ(t)=2πn
```

平均相位速度鎖定，故 Iₙ=nfQ。 [1](<https://doi.org/10.1103/p1nh-f6gn>) [3](<https://arxiv.org/pdf/2511.09888>)

成立條件：整數週期鎖定

### 5. 交叉檢查

```text
Q₁=I₁/f，Q₂=I₂/(2f)
```

兩個近似平台皆給約 1.69 fC。這是整個活動截面的有效量。 [1](<https://doi.org/10.1103/p1nh-f6gn>) [3](<https://arxiv.org/pdf/2511.09888>)

成立條件：圖示中心值，未估鏈數

## 證據與結果

圖 3 在 296 MHz 附近顯示約 0.5 與 1 μA 的前兩階平台。 [1](<https://doi.org/10.1103/p1nh-f6gn>) [3](<https://arxiv.org/pdf/2511.09888>)

證據閱讀範圍：full-text
限制：近似讀值只能檢查比例，不能聲稱精密電荷計量。

聲波與直接交流驅動的階寬功率依賴不同，部分聲波階寬接近消失。 [1](<https://doi.org/10.1103/p1nh-f6gn>) [2](<https://resou.osaka-u.ac.jp/ja/research/2025/20251217_1>)

證據閱讀範圍：full-text
限制：平台位置本身不足以排除寄生電場或加熱。

## 方法

- 逐功率積分微分電阻
- 估普通導電背景
- 擷取平台中心與寬度

## 未解問題

- 若將橫軸換成獨立校準的應變振幅，不同樣品的階寬極小值能否重合？（編輯延伸提案）[1](<https://doi.org/10.1103/p1nh-f6gn>) [3](<https://arxiv.org/pdf/2511.09888>)
- 用多頻率資料聯合估 Q，偏離線性是否和活動截面變化同步？（編輯延伸提案）[1](<https://doi.org/10.1103/p1nh-f6gn>) [4](<https://doi.org/10.1103/PhysRevLett.11.80>)

## 重現研究設計：由圖 2、3 近似值核算聲功率比例與兩階有效電荷。

輸入：輸入 10 mW 對應約 0.95 mW 聲功率，頻率 296 MHz，平台約 0.5、1 μA。

1. 逐功率積分微分電阻
2. 估普通導電背景
3. 擷取平台中心與寬度
4. 同時比較聲驅動和直接電驅動

基線：兩階共用 Q，並以 9.5% 作該工作點的功率比例。

診斷：
- 掃描普通電導誤差
- 用失諧資料檢查加熱

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。power fraction 0.095 approximate fC 1.689 1.689
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：區分平台斜率所量的輸運電荷與階寬所反映的鎖定穩定性。

## 已執行的數值核對

由圖 2、3 近似值核算聲功率比例與兩階有效電荷。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-039/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-039/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://resou.osaka-u.ac.jp/ja/research/2025/20251217_1>) 大阪大學物理團隊藤原浩司、高田真太郎、新見康洋等研究 NbSe₃ 的集體輸運。
- [1](<https://doi.org/10.1103/p1nh-f6gn>) 核對圖 2 功率與共振頻率、圖 3 集體電流平台及圖 4 的功率依賴。
- [3](<https://arxiv.org/pdf/2511.09888>) 與主文同一研究，供定位公式與圖表。核對圖 2 功率與共振頻率、圖 3 集體電流平台及圖 4 的功率依賴。
- [4](<https://doi.org/10.1103/PhysRevLett.11.80>) 比較相位鎖定在不同物理系統中對應的量測量。

## 參考文獻

[1] Koji Fujiwara, Takuya Kawada, Natsumi Nikaido, Jihoon Park 等. Observation of Shapiro Steps in the Charge Density Wave State Induced by Strain on a Piezoelectric Substrate. 2025. Physical Review Letters 原始研究. https://doi.org/10.1103/p1nh-f6gn
DOI: 10.1103/p1nh-f6gn
查核範圍：核對圖 2 功率與共振頻率、圖 3 集體電流平台及圖 4 的功率依賴。

[2] 大阪大學. 音波が誘起する量子化電流 - ResOU. 2025. 校方研究說明. https://resou.osaka-u.ac.jp/ja/research/2025/20251217_1
DOI: 未提供
查核範圍：大阪大學物理團隊藤原浩司、高田真太郎、新見康洋等研究 NbSe₃ 的集體輸運。

[3] Koji Fujiwara, Takuya Kawada, Natsumi Nikaido, Jihoon Park 等. arXiv 2511.09888 · 聲波如何把電荷密度波鎖在電流平台. 2025. 同篇作者稿. https://arxiv.org/pdf/2511.09888
DOI: 未提供
查核範圍：與主文同一研究，供定位公式與圖表。核對圖 2 功率與共振頻率、圖 3 集體電流平台及圖 4 的功率依賴。

[4] S. Shapiro. Josephson Currents in Superconducting Tunneling: The Effect of Microwaves and Other Observations. 1963. 延伸論文. https://doi.org/10.1103/PhysRevLett.11.80
DOI: 10.1103/PhysRevLett.11.80
查核範圍：比較相位鎖定在不同物理系統中對應的量測量。


---

# 固定粒子數如何縮小多觀測量估計的成本界

Faster Quantum Algorithm for Multiple Observables Estimation

學門：X05, P05, M02
機構：大阪大學
關係：大阪大學量子情報・量子生命研究中心水上渉與東京大學、慶應義塾大學研究者共同提出演算法。
機構 ni2026-094：大阪大學量子情報・量子生命研究中心水上渉與東京大學、慶應義塾大學研究者共同提出演算法。 [1](<https://doi.org/10.1103/4c6g-zx6c>) [2](<https://resou.osaka-u.ac.jp/ja/research/2026/20260227_5>)
狀態：已核算指定推論。用自訂八模式兩粒子例子逐態枚舉，驗算定理 1 的範數因子。
查核：2026-12-06

## 研究問題

已知態只有兩個粒子時，為何不能直接用完整空間維度比宣稱量子加速？

定理把成本繫於對稱區塊中多個觀測量平方和的算子範數及維度相關項。用佔據投影的可列舉例子，能分開看維度縮小和算子尺度縮小。

## 前沿意義

逐項均方誤差、全部分量同時成功和硬體閘數是不同指標。理解改善來自哪一項，才有辦法判斷對稱資訊值得多少。

## 先備理論

- 投影算子
- 譜範數
- 量子查詢模型

## 形式系統

```text
Sη=∥Σⱼ(Oⱼ⁽η⁾)²∥
```

- η 固定粒子數
- N 模式數
- dη 扇區維度
- O 觀測量

假設：
- 態支撐在已知扇區
- 本例選守粒子數的佔據投影

定理 1 的查詢界含平方根尺度 √Sη，完整表達還有精度及對數因子。

## 核心理論推導

### 1. 限制支撐

```text
Πηψ=ψ ⇒ ⟨O⟩=⟨ΠηOΠη⟩
```

期望值只依賴支撐上的矩陣元。 [1](<https://doi.org/10.1103/4c6g-zx6c>) [3](<https://arxiv.org/pdf/2505.00697>)

成立條件：精確扇區，這一步只談期望值

### 2. 計算維度

```text
dη=C(N,η)
```

從 N 個二元模式挑 η 個佔據，完整空間則有 2ᴺ 態。 [1](<https://doi.org/10.1103/4c6g-zx6c>) [3](<https://arxiv.org/pdf/2505.00697>)

成立條件：無其他對稱限制

### 3. 選擇投影

```text
nⱼ²=nⱼ
```

二元佔據算子本徵值為零或一，且保持粒子數。 [1](<https://doi.org/10.1103/4c6g-zx6c>) [3](<https://arxiv.org/pdf/2505.00697>)

成立條件：教學特例

### 4. 計算平方和

```text
Σⱼnⱼ²=η Iη
```

每個基底向量恰有 η 個一，故扇區範數等於 η。 [1](<https://doi.org/10.1103/4c6g-zx6c>) [3](<https://arxiv.org/pdf/2505.00697>)

成立條件：遍歷所有模式一次

### 5. 分離成本因子

```text
√(S_full/Sη)=√(N/η)
```

完整空間最大總佔據為 N。對照定理時仍需保留對數項、精度與操作模型。 [1](<https://doi.org/10.1103/4c6g-zx6c>) [3](<https://arxiv.org/pdf/2505.00697>)

成立條件：η 正，僅比較這一因子

### 6. 檢視同時保證

```text
Pr(maxⱼ∣誤差ⱼ∣≥t)≤M ε²/t²
```

對平方誤差用 Markov，再用聯集界。逐項均方控制不自動等於高機率同時控制。 [1](<https://doi.org/10.1103/4c6g-zx6c>) [3](<https://arxiv.org/pdf/2505.00697>)

成立條件：M 項且 t 正，不需獨立

## 證據與結果

定理 1 對每一分量給均方誤差上界 ε²，計入態製備與逆操作查詢。 [1](<https://doi.org/10.1103/4c6g-zx6c>) [3](<https://arxiv.org/pdf/2505.00697>)

證據閱讀範圍：full-text
限制：沒有直接給出每次運行所有分量同時達標的機率。

方法可利用已知對稱扇區調整成本分析，作者也研究費米子部分斷層。 [1](<https://doi.org/10.1103/4c6g-zx6c>) [2](<https://resou.osaka-u.ac.jp/ja/research/2026/20260227_5>)

證據閱讀範圍：full-text
限制：下列可交換投影示例只驗算範數因子，並未實作作者演算法或展示量子優勢。

## 方法

- 生成守數但不對易的觀測量
- 分塊計算平方和譜範數
- 代回完整查詢界

## 未解問題

- 在有少量粒子數洩漏的態上，扇區替代造成的偏差何時超過 ε？（編輯延伸提案）[1](<https://doi.org/10.1103/4c6g-zx6c>) [3](<https://arxiv.org/pdf/2505.00697>)
- 把逆製備、容錯與讀出成本列入後，何種觀測量集合仍勝過直接分組量測？（編輯延伸提案）[1](<https://doi.org/10.1103/4c6g-zx6c>) [4](<https://doi.org/10.1103/PhysRevLett.129.240501>)

## 重現研究設計：用自訂八模式兩粒子例子逐態枚舉，驗算定理 1 的範數因子。

輸入：N=8、η=2 為學院教學設定。式 3 至 5 提供要比較的數學量。

1. 生成守數但不對易的觀測量
2. 分塊計算平方和譜範數
3. 代回完整查詢界
4. 另列態製備和讀出成本

基線：以完整 Fock 空間的最大平方和為基準。

診斷：
- 注入扇區洩漏
- 比較逐項誤差與最大誤差

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。dimensions 256 28 sqrt factor ratio 2.0
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：分清解析上界、數值範數與實際執行成本。

## 已執行的數值核對

用自訂八模式兩粒子例子逐態枚舉，驗算定理 1 的範數因子。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-040/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-040/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://resou.osaka-u.ac.jp/ja/research/2026/20260227_5>) 大阪大學量子情報・量子生命研究中心水上渉與東京大學、慶應義塾大學研究者共同提出演算法。
- [1](<https://doi.org/10.1103/4c6g-zx6c>) 核對作者稿式 3 至 5、定理 1 的逐項均方誤差、態製備查詢模型及對稱扇區假設。
- [3](<https://arxiv.org/pdf/2505.00697>) 與主文同一研究，供定位公式與圖表。核對作者稿式 3 至 5、定理 1 的逐項均方誤差、態製備查詢模型及對稱扇區假設。
- [4](<https://doi.org/10.1103/PhysRevLett.129.240501>) 對照多期望值量子梯度估計的查詢成本。

## 參考文獻

[1] Yuki Koizumi, Kaito Wada, Wataru Mizukami, Nobuyuki Yoshioka. Faster Quantum Algorithm for Multiple Observables Estimation. 2026. Physical Review Letters 原始研究. https://doi.org/10.1103/4c6g-zx6c
DOI: 10.1103/4c6g-zx6c
查核範圍：核對作者稿式 3 至 5、定理 1 的逐項均方誤差、態製備查詢模型及對稱扇區假設。

[2] 大阪大學. 対称性による量子測定アルゴリズムの加速を発見 - ResOU. 2026. 校方研究說明. https://resou.osaka-u.ac.jp/ja/research/2026/20260227_5
DOI: 未提供
查核範圍：大阪大學量子情報・量子生命研究中心水上渉與東京大學、慶應義塾大學研究者共同提出演算法。

[3] Yuki Koizumi, Kaito Wada, Wataru Mizukami, Nobuyuki Yoshioka. arXiv 2505.00697 · 固定粒子數如何縮小多觀測量估計的成本界. 2025. 同篇作者稿. https://arxiv.org/pdf/2505.00697
DOI: 未提供
查核範圍：與主文同一研究，供定位公式與圖表。核對作者稿式 3 至 5、定理 1 的逐項均方誤差、態製備查詢模型及對稱扇區假設。

[4] W. J. Huggins 等. Nearly Optimal Quantum Algorithm for Estimating Multiple Expectation Values. 2022. 延伸論文. https://doi.org/10.1103/PhysRevLett.129.240501
DOI: 10.1103/PhysRevLett.129.240501
查核範圍：對照多期望值量子梯度估計的查詢成本。


---

# 過冷水的局部結構能把溫度排得多準

Machine learning evaluation of structural descriptors for supercooled water

學門：C03, X02, M06
機構：大阪大學
關係：大阪大學基礎工學研究科吉川航平、四方志、金鋼、松林伸幸研究過冷水的分子結構描述量。
機構 ni2026-094：大阪大學基礎工學研究科吉川航平、四方志、金鋼、松林伸幸研究過冷水的分子結構描述量。 [1](<https://doi.org/10.1038/s42004-026-02097-1>) [2](<https://resou.osaka-u.ac.jp/ja/research/2026/20260706_1>)
狀態：已核算指定推論。換算表 1 後三個 AUC 下界的每千對逆序當量，另用自訂平手分數核對秩公式。
查核：2026-12-06

## 研究問題

用水分子結構分辨兩個溫度時，AUC 達 0.991 究竟保證什麼？

研究比較多種描述量在等容與等壓路徑的兩溫分類。局部結構指數 LSI 反映鄰居距離間隔的不均勻程度，能感受第一與第二配位殼分離。把 AUC 改寫成成對排序有助於讀懂結果。

## 前沿意義

高辨識力可能來自殼層重排，也可能隨系綜、取樣相關或模型改變。從分類跨到相變證據還需要獨立熱力學檢驗。

## 先備理論

- 分子動力學
- 配位殼層
- 秩統計

## 形式系統

```text
AUC=Pr(s₊>s₋)+½Pr(s₊=s₋)
```

- s 分類分數
- 正負號代表兩個溫度
- LSI 局部結構指數

假設：
- 保持分數方向一致
- 平手給半分

隨機抽兩類各一例，比較模型分數的次序。

## 核心理論推導

### 1. 排序鄰距

```text
Δⱼ=rⱼ₊₁−rⱼ
```

先將氧鄰距由小到大排列，殼層間空隙會形成較大間隔。 [1](<https://doi.org/10.1038/s42004-026-02097-1>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13338221/>)

成立條件：使用一致的鄰域截斷與外側鄰居

### 2. 量化離散

```text
VΔ=Σ(Δⱼ−平均Δ)²/n
```

用間隔方差說明 LSI 的物理直覺。只加總中心化偏差必為零，實作須核對平方慣例。 [1](<https://doi.org/10.1038/s42004-026-02097-1>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13338221/>)

成立條件：作為方差型描述量，n 為間隔數

### 3. 轉為成對分數

```text
h(a,b)=1[a>b]+½1[a=b]
```

每一正負樣本對產生一個秩比較。 [1](<https://doi.org/10.1038/s42004-026-02097-1>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13338221/>)

成立條件：正類高分方向固定

### 4. 連到 ROC 面積

```text
Â=Σᵢⱼh(sᵢ⁺,sⱼ⁻)/(n₊n₋)
```

依負類分數逐一掃門檻，平均正類勝率即經驗 ROC 面積。 [1](<https://doi.org/10.1038/s42004-026-02097-1>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13338221/>)

成立條件：平手線性內插

### 5. 解讀補數

```text
1−Â=(逆序數+平手數/2)/(n₊n₋)
```

因此 0.991 的下界對應每千對至多約九個逆序當量。 [1](<https://doi.org/10.1038/s42004-026-02097-1>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13338221/>)

成立條件：使用論文報告精度，換算尺度非樣本數

### 6. 檢查可識別量

```text
AUC(g∘s)=AUC(s)
```

嚴格遞增轉換保持次序，機率校準和固定門檻準確率卻可能改變。 [1](<https://doi.org/10.1038/s42004-026-02097-1>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13338221/>)

成立條件：g 嚴格遞增

## 證據與結果

作者對 200 至 300 K 的 TIP4P/2005 水進行比較。LSI 的 AUC 在等容至少 0.991，等壓至少 0.963。 [1](<https://doi.org/10.1038/s42004-026-02097-1>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13338221/>)

證據閱讀範圍：full-text
限制：限所測溫度配對、系綜與分析流程。

ζ 的最低 AUC 報為 0.842，殼層分離是理解兩種描述量的共同線索。 [1](<https://doi.org/10.1038/s42004-026-02097-1>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13338221/>)

證據閱讀範圍：full-text
限制：辨識溫度不能單獨證明存在液液相界。

## 方法

- 按模擬軌跡切分訓練與測試
- 固定鄰居定義重建描述量
- 逐溫度對重訓分類

## 未解問題

- 若以整條獨立軌跡為測試單位，LSI 在最接近的溫度對仍保持原有排序嗎？（編輯延伸提案）[1](<https://doi.org/10.1038/s42004-026-02097-1>) [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13338221/>)
- 在另一水模型中匹配密度和殼層分離後，剩餘分類能力能否預測熱容峰？（編輯延伸提案）[1](<https://doi.org/10.1038/s42004-026-02097-1>) [4](<https://doi.org/10.1038/35053024>)

## 重現研究設計：換算表 1 後三個 AUC 下界的每千對逆序當量，另用自訂平手分數核對秩公式。

輸入：原文 0.991、0.963、0.842。程式的小型分數陣列為教學資料。

1. 按模擬軌跡切分訓練與測試
2. 固定鄰居定義重建描述量
3. 逐溫度對重訓分類
4. 以軌跡區塊重抽樣

基線：隨機排序的期望逆序當量為每千對 500。

診斷：
- 檢查相鄰影格洩漏
- 比較等密度及跨模型轉移

交付：
- 本篇附 check.py 與預期數值。
- 延伸實作應交付輸入來源、逐步估計表及敏感度比較。

計算資源：已執行 Python 3 標準庫核算。per 1000 upper bounds at reported precision [9, 37, 158] toy tied AUC 0.875
範圍：已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。
預期用途：給出按溫度差分層的排名不確定度。

## 已執行的數值核對

換算表 1 後三個 AUC 下界的每千對逆序當量，另用自訂平手分數核對秩公式。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-041/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-041/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://resou.osaka-u.ac.jp/ja/research/2026/20260706_1>) 大阪大學基礎工學研究科吉川航平、四方志、金鋼、松林伸幸研究過冷水的分子結構描述量。
- [1](<https://doi.org/10.1038/s42004-026-02097-1>) 核對 TIP4P/2005 模擬條件、表 1 後的 LSI 與 ζ 分類下界及 ROC-AUC 定義。
- [3](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13338221/>) 與主文同一研究，供定位公式與圖表。核對 TIP4P/2005 模擬條件、表 1 後的 LSI 與 ζ 分類下界及 ROC-AUC 定義。
- [4](<https://doi.org/10.1038/35053024>) 對照局部序參數與水異常之間的物理問題。

## 參考文獻

[1] Kohei Yoshikawa, Kokoro Shikata, Kang Kim, Nobuyuki Matubayasi. Machine learning evaluation of structural descriptors for supercooled water. 2026. Communications Chemistry 原始研究. https://doi.org/10.1038/s42004-026-02097-1
DOI: 10.1038/s42004-026-02097-1
查核範圍：核對 TIP4P/2005 模擬條件、表 1 後的 LSI 與 ζ 分類下界及 ROC-AUC 定義。

[2] 大阪大學. 水の水素結合ネットワークから人工知能が温度を読み解いた！ - ResOU. 2026. 校方研究說明. https://resou.osaka-u.ac.jp/ja/research/2026/20260706_1
DOI: 未提供
查核範圍：大阪大學基礎工學研究科吉川航平、四方志、金鋼、松林伸幸研究過冷水的分子結構描述量。

[3] Kohei Yoshikawa, Kokoro Shikata, Kang Kim, Nobuyuki Matubayasi. 開放全文 · 過冷水的局部結構能把溫度排得多準. 2026. 同篇公開版本. https://pmc.ncbi.nlm.nih.gov/articles/PMC13338221/
DOI: 未提供
查核範圍：與主文同一研究，供定位公式與圖表。核對 TIP4P/2005 模擬條件、表 1 後的 LSI 與 ζ 分類下界及 ROC-AUC 定義。

[4] J. R. Errington、P. G. Debenedetti. Relationship between structural order and the anomalies of liquid water. 2001. 延伸論文. https://doi.org/10.1038/35053024
DOI: 10.1038/35053024
查核範圍：對照局部序參數與水異常之間的物理問題。


---

# 霍爾電荷為何會隨頻率回到量子化值？

Observation of quantized charge accumulation in a quantum anomalous Hall system

學門：P07, P02
機構：清華大學（北京）
關係：原文作者列有 State Key Laboratory of Low Dimensional Quantum Physics, Department of Physics, Tsinghua University, Beijing, People’s Republic of China。此處按共同署名歸類。
機構 ni2026-008：原文作者列有 State Key Laboratory of Low Dimensional Quantum Physics, Department of Physics, Tsinghua University, Beijing, People’s Republic of China。此處按共同署名歸類。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13816906/>) [3](<https://pubmed.ncbi.nlm.nih.gov/43108110/>)
狀態：查讀公開全文指定段落，已執行局部數值核對。
查核：2026-12-06

## 研究問題

磁場振幅相同，低頻測得較少電荷，是否代表拓樸量子化消失？

圖 4 的同相響應在 19.7777 Hz 約為量子值的七成，在 477.777 Hz 接近量子值。 縱向導電會讓累積電荷鬆弛。逐頻同時看同相和正交響應，才能分辨漏電與內禀斜率改變。 在量子反常霍爾平台，以電容讀出面電荷並同步追蹤相位，可直接檢驗斜率 e²/h。若只量振幅，正交分量也會進入讀值。

## 前沿意義

單一鬆弛時間是教學近似。接觸幾何和寄生電容也可能改變相位。 在不同圓盤半徑下，擬合出的 τ 是否按分布式電阻電容模型縮放？

## 先備理論

- 法拉第定律
- 霍爾電導
- 複數阻抗

## 形式系統

```text
dQ/dt+Q/τ=dQ₀/dt
```

- A 是感應面積
- G 是霍爾電導大小
- τ 是鬆弛時間
- ω 是角頻率

假設：
- 圓對稱且場均勻
- 線性單極點

電荷守恆要求扣掉流走的部分。

## 核心理論推導

### 1. 環路積分

```text
2πr Eθ=−πr² dB/dt
```

磁通變化產生環向電場。 [1](<https://doi.org/10.1038/s41467-026-78306-1>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13816906/>)

成立條件：圓對稱且場均勻

### 2. 積分徑向電流

```text
dQ₀/dt=A G dB/dt
```

霍爾電流垂直於環向場，沿圓周積分後半徑平方化為面積。 [1](<https://doi.org/10.1038/s41467-026-78306-1>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13816906/>)

成立條件：正號依電極方向選取，G=e²/h

### 3. 加入漏電

```text
dQ/dt+Q/τ=dQ₀/dt
```

電荷守恆要求扣掉流走的部分。 [1](<https://doi.org/10.1038/s41467-026-78306-1>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13816906/>)

成立條件：線性單極點

### 4. 分離兩個通道

```text
H=Q/Q₀=ix/(1+ix)，x=ωτ
```

代入簡諧解，同相為 x²/(1+x²)，正交為 x/(1+x²)。 [1](<https://doi.org/10.1038/s41467-026-78306-1>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13816906/>)

成立條件：採 exp(iωt)

### 5. 反推並外推

```text
τ=√[Re H/(1−Re H)]/(2πf)
```

低頻點定出時間尺度，再預測高頻的飽和程度。 [1](<https://doi.org/10.1038/s41467-026-78306-1>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13816906/>)

成立條件：跨頻率共用 τ

## 證據與結果

圖 4 的同相響應在 19.7777 Hz 約為量子值的七成，在 477.777 Hz 接近量子值。 在量子反常霍爾平台，以電容讀出面電荷並同步追蹤相位，可直接檢驗斜率 e²/h。若只量振幅，正交分量也會進入讀值。 [1](<https://doi.org/10.1038/s41467-026-78306-1>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13816906/>)

證據閱讀範圍：full-text
限制：單一鬆弛時間是教學近似。接觸幾何和寄生電容也可能改變相位。

單極點外推得到 τ 約 12.3 ms，高頻同相約 0.9993。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13816906/>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。低頻讀值經過取整，估計值沒有擬合誤差棒。

## 方法

- 比較縱向導電率與頻率兩條掃描，分離拓樸響應和漏電。
- 用低頻同相分量估算時間常數，保留高頻資料作外部核對。
- 把同相對正交作圖，檢查是否落在單極點半圓。

## 未解問題

- 在不同圓盤半徑下，擬合出的 τ 是否按分布式電阻電容模型縮放？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13816906/>)
- 若量到的複數響應偏離單極點半圓，如何區分兩個鬆弛通道與儀器延遲？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13816906/>) [4](<https://doi.org/10.1126/science.1187485>)

## 重現研究設計：局部核算與敏感度檢查

輸入：圖 4 兩頻率與約 0.7 的低頻讀值。

1. 對照公開全文。圖 1 的感應電場、圖 3 耗散擬合、圖 4 低耗散頻掃。下列用集總漏電近似。
2. 核對輸入。圖 4 兩頻率與約 0.7 的低頻讀值。
3. 執行 python3 check.py，逐項對照上述推導。
4. 進一步改變假設。把 0.7 改成 0.65 或 0.75，再量正交分量驗證。

基線：理想無漏電時兩頻率的同相值都為 1。

診斷：
- 低頻讀值經過取整，估計值沒有擬合誤差棒。
- 把 0.7 改成 0.65 或 0.75，再量正交分量驗證。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：單極點外推得到 τ 約 12.3 ms，高頻同相約 0.9993。

## 已執行的數值核對

單極點外推得到 τ 約 12.3 ms，高頻同相約 0.9993。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-042/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-042/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13816906/>) 圖 1 的感應電場、圖 3 耗散擬合、圖 4 低耗散頻掃。下列用集總漏電近似。
- [4](<https://doi.org/10.1126/science.1187485>) 延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
- [1](<https://doi.org/10.1038/s41467-026-78306-1>) 引用時查核正式出版版本。

## 參考文獻

[1] Li Y, Chen J, Wang R 等. Observation of quantized charge accumulation in a quantum anomalous Hall system. 2026. Nature Communications. https://doi.org/10.1038/s41467-026-78306-1
DOI: 10.1038/s41467-026-78306-1
查核範圍：原始研究，出版版本與正文圖表對讀。

[2] Li Y, Chen J, Wang R 等. Observation of quantized charge accumulation in a quantum anomalous Hall system（公開全文）. 2026. PubMed Central. https://pmc.ncbi.nlm.nih.gov/articles/PMC13816906/
DOI: 未提供
查核範圍：圖 1 的感應電場、圖 3 耗散擬合、圖 4 低耗散頻掃。下列用集總漏電近似。

[3] Li Y, Chen J, Wang R 等. 清華大學（北京）｜原文署名與機構. 2026. PubMed 作者單位. https://pubmed.ncbi.nlm.nih.gov/43108110/
DOI: 未提供
查核範圍：原文作者列有 State Key Laboratory of Low Dimensional Quantum Physics, Department of Physics, Tsinghua University, Beijing, People’s Republic of China。此處按共同署名歸類。

[4] Rui Yu, Wei Zhang, Hai-Jun Zhang 等. Quantized Anomalous Hall Effect in Magnetic Topological Insulators. 2010. Science. https://doi.org/10.1126/science.1187485
DOI: 10.1126/science.1187485
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。

[5] Cui-Zu Chang, Jinsong Zhang, Xiao Feng 等. Experimental Observation of the Quantum Anomalous Hall Effect in a Magnetic Topological Insulator. 2013. Science. https://doi.org/10.1126/science.1234414
DOI: 10.1126/science.1234414
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。


---

# 把量子糾錯碼放進三維空間，邏輯容量與碼距怎麼一起縮放？

Almost optimal geometrically local quantum LDPC codes in any dimension

學門：X05, M08, M04
機構：清華大學（北京）
關係：原文作者列有 Department of Computer Science and Technology, Tsinghua University, Beijing, People’s Republic of China。此處按共同署名歸類。
機構 ni2026-008：原文作者列有 Department of Computer Science and Technology, Tsinghua University, Beijing, People’s Republic of China。此處按共同署名歸類。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12982749/>) [3](<https://pubmed.ncbi.nlm.nih.gov/41644532/>)
狀態：查讀公開全文指定段落，已執行局部數值核對。
查核：2026-12-06

## 研究問題

每個檢查只涉及少量量子位元，為何還需要額外的幾何構造？

作者從三項鏈複形建構方格複形，再細分並嵌入 D 維格點。對 D≥3，從線性容量及線性碼距的良好量子 LDPC 碼出發，所得兩項尺度在忽略多對數因子時接近幾何上界。 稀疏只限制每項檢查的支撐數。要把相鄰檢查落在固定維度的短距離內，還須控制嵌入擁擠度。細分方格會增加物理位元，同時拉長非平凡邏輯算符。

## 前沿意義

這是碼族的漸近結果。有限尺寸常數、解碼時間與噪聲閾值仍須另外分析。能障結論另需原複形的小集合擴張條件。 在有限晶格中，嵌入擁擠度的常數何時會抵銷漸近碼距優勢？

## 先備理論

- CSS 穩定子碼
- 鏈複形與同調
- 漸近估計

## 形式系統

```text
L∼n^(1/(D−2))，N∼n^(D/(D−2))
```

- n 是原物理位元數
- N 是細分後總數
- L 是每邊細分尺度
- K 是新邏輯位元數
- δ 是新碼距
- 下列 ∼ 只比較冪次，省略多對數因子

假設：
- CSS 碼且穩定子相容
- 固定整數 D≥3

用定理 4 的尺度控制相鄰頂點距離和每格承載數，再代入面積成本。

## 核心理論推導

### 1. 把對易條件寫成邊界

```text
H_X H_Zᵀ=0，k=dim ker H_X−rank H_Z
```

在二元域上，Z 邏輯類是閉鏈除以邊界。這給出細分前後應比較的同調量。 [1](<https://doi.org/10.1038/s41467-026-69031-w>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12982749/>)

成立條件：CSS 碼且穩定子相容

### 2. 套用細分定理

```text
N∼nL²，K=k∼n，δ∼nL
```

方格面積按 L² 增加。維數由鏈映射保持，碼距線性放大則需要對非平凡代表另作上下界。 [1](<https://doi.org/10.1038/s41467-026-69031-w>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12982749/>)

成立條件：定理 3 的良好輸入碼和指定細分

### 3. 代入嵌入尺度

```text
L∼n^(1/(D−2))，N∼n^(D/(D−2))
```

用定理 4 的尺度控制相鄰頂點距離和每格承載數，再代入面積成本。 [1](<https://doi.org/10.1038/s41467-026-69031-w>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12982749/>)

成立條件：固定整數 D≥3

### 4. 改用最終硬體規模

```text
K∼N^((D−2)/D)，δ∼N^((D−1)/D)
```

先反解 n，再利用 δ∼nL。若直接用原 n 描述硬體，會高估碼率。 [1](<https://doi.org/10.1038/s41467-026-69031-w>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12982749/>)

成立條件：只追蹤冪指數

### 5. 對照局域權衡

```text
K δ^(2/(D−1))∼N^((D−2)/D+2/D)=N
```

乘積與局域碼上界同次，說明兩個量同時接近允許尺度。 [1](<https://doi.org/10.1038/s41467-026-69031-w>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12982749/>)

成立條件：未消去多對數損失

### 6. 反查碼率代價

```text
K/N∼N^(−2/D)
```

即使距離快速增長，固定維度下碼率仍遞減。 [1](<https://doi.org/10.1038/s41467-026-69031-w>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12982749/>)

成立條件：保持同一維度再令規模增大

## 證據與結果

作者從三項鏈複形建構方格複形，再細分並嵌入 D 維格點。對 D≥3，從線性容量及線性碼距的良好量子 LDPC 碼出發，所得兩項尺度在忽略多對數因子時接近幾何上界。 [1](<https://doi.org/10.1038/s41467-026-69031-w>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12982749/>)

證據閱讀範圍：full-text
限制：這是碼族的漸近結果。有限尺寸常數、解碼時間與噪聲閾值仍須另外分析。能障結論另需原複形的小集合擴張條件。

三維容量、碼距指數分別為 1/3、2/3，四維為 1/2、3/4。八個維度的權衡指數均為一。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12982749/>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。程式檢查尺度代數，沒有構建完整碼族。

## 方法

- 將 CSS 對易條件改寫成邊界映射，區分同調類數目與最短代表長度。
- 用細分前後鏈映射追蹤邏輯維數，再檢查碼距證明使用的局部結構。
- 代入格點嵌入尺度，分別以原碼長和最終物理位元數表示代價。

## 未解問題

- 在有限晶格中，嵌入擁擠度的常數何時會抵銷漸近碼距優勢？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12982749/>)
- 若局部缺陷迫使部分方格不均勻細分，哪一步最先失去非平凡邏輯算符的長度下界？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12982749/>) [4](<https://doi.org/10.1016/s0003-4916(02)00018-0>)

## 重現研究設計：局部核算與敏感度檢查

輸入：定理 3、4 的冪次，取 D=3 到 10。另比較三維 N 放大八倍。

1. 對照公開全文。先讀定理 1 的目標，再讀圖 1、2 的方格構造、定理 3 的細分參數與定理 4 的嵌入。方法節分別證明維數、距離與能障。
2. 核對輸入。定理 3、4 的冪次，取 D=3 到 10。另比較三維 N 放大八倍。
3. 執行 python3 check.py，逐項對照上述推導。
4. 進一步改變假設。加入假設的對數成本 L 乘 log n，畫出有限尺寸的有效碼率。

基線：以有理數精確核對容量與距離的權衡指數和為一。

診斷：
- 程式檢查尺度代數，沒有構建完整碼族。
- 加入假設的對數成本 L 乘 log n，畫出有限尺寸的有效碼率。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：三維容量、碼距指數分別為 1/3、2/3，四維為 1/2、3/4。八個維度的權衡指數均為一。

## 已執行的數值核對

三維容量、碼距指數分別為 1/3、2/3，四維為 1/2、3/4。八個維度的權衡指數均為一。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-043/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-043/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12982749/>) 先讀定理 1 的目標，再讀圖 1、2 的方格構造、定理 3 的細分參數與定理 4 的嵌入。方法節分別證明維數、距離與能障。
- [4](<https://doi.org/10.1016/s0003-4916(02)00018-0>) 延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
- [1](<https://doi.org/10.1038/s41467-026-69031-w>) 引用時查核正式出版版本。

## 參考文獻

[1] Li X, Lin TC, Wills A 等. Almost optimal geometrically local quantum LDPC codes in any dimension. 2026. Nature Communications. https://doi.org/10.1038/s41467-026-69031-w
DOI: 10.1038/s41467-026-69031-w
查核範圍：原始研究，出版版本與正文圖表對讀。

[2] Li X, Lin TC, Wills A 等. Almost optimal geometrically local quantum LDPC codes in any dimension（公開全文）. 2026. PubMed Central. https://pmc.ncbi.nlm.nih.gov/articles/PMC12982749/
DOI: 未提供
查核範圍：先讀定理 1 的目標，再讀圖 1、2 的方格構造、定理 3 的細分參數與定理 4 的嵌入。方法節分別證明維數、距離與能障。

[3] Li X, Lin TC, Wills A 等. 清華大學（北京）｜原文署名與機構. 2026. PubMed 作者單位. https://pubmed.ncbi.nlm.nih.gov/41644532/
DOI: 未提供
查核範圍：原文作者列有 Department of Computer Science and Technology, Tsinghua University, Beijing, People’s Republic of China。此處按共同署名歸類。

[4] A.Yu. Kitaev. Fault-tolerant quantum computation by anyons. 2003. Annals of Physics. https://doi.org/10.1016/s0003-4916(02)00018-0
DOI: 10.1016/s0003-4916(02)00018-0
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。

[5] H. Bombin, M. A. Martin-Delgado. Topological Quantum Distillation. 2006. Physical Review Letters. https://doi.org/10.1103/physrevlett.97.180501
DOI: 10.1103/physrevlett.97.180501
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。


---

# 縮短光子泵浦晶片時，怎麼區分共振轉移與沿途跟隨？

Superadiabatic topological pumping on photonic chips

學門：P03, P05
機構：清華大學（北京）
關係：原文作者列有 State Key Laboratory of Precision Measurement Technology and Instruments, Department of Precision Instrument, Tsinghua University, Beijing, China。此處按共同署名歸類。
機構 ni2026-008：原文作者列有 State Key Laboratory of Precision Measurement Technology and Instruments, Department of Precision Instrument, Tsinghua University, Beijing, China。此處按共同署名歸類。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12847713/>) [3](<https://pubmed.ncbi.nlm.nih.gov/41457153/>)
狀態：查讀公開全文指定段落，已執行局部數值核對。
查核：2026-12-06

## 研究問題

在單一長度量到近乎完全的邊緣轉移，足以判定傳輸穩健嗎？

作者在調變波導陣列比較三種方案。圖 2 的共振轉移對長度敏感，超絕熱方案在較長樣品仍能把光送到另一端。 共振也能在特定長度完全轉移。改變傳播長度和波長，才能檢查轉移依賴精準脈衝面積還是沿瞬時模態跟隨。 文中報告相對傳統絕熱泵浦約二十倍的尺度縮減，並討論 650 至 920 nm 的高效率區間。比較時應對齊各方案的目標轉移率及參考長度。

## 前沿意義

兩模約化忽略體模和損耗，以下的均勻耦合只建立共振對照。論文的高階基底變換須用實際波導參數重建。 若加入空間相關的波導寬度誤差，哪種方案的最低帶內轉移率較高？

## 先備理論

- 耦合模理論
- 二能階旋轉
- 絕熱定理

## 形式系統

```text
H旋=gσz/2−θ′σy/2
```

- z 是傳播長度
- κ 是模間耦合
- Δ 是傳播常數差
- θ 是混合角的兩倍

假設：
- 兩個正交模
- 繞 y 軸旋轉的慣例

基底本身隨 z 轉動，微分產生非對角耦合。

## 核心理論推導

### 1. 寫傳播生成元

```text
i∂zψ=(Δσz/2+κσx)ψ
```

去掉共同相位後，失諧與耦合決定旋轉軸。 [1](<https://doi.org/10.1038/s41467-025-67693-6>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12847713/>)

成立條件：兩個正交模

### 2. 求瞬時能隙

```text
g=√(Δ²+4κ²)，θ=atan2(2κ,Δ)
```

沿局部軸對角化可追蹤邊緣態成分。 [1](<https://doi.org/10.1038/s41467-025-67693-6>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12847713/>)

成立條件：能隙非零

### 3. 辨認漏轉移

```text
H旋=gσz/2−θ′σy/2
```

基底本身隨 z 轉動，微分產生非對角耦合。 [1](<https://doi.org/10.1038/s41467-025-67693-6>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12847713/>)

成立條件：繞 y 軸旋轉的慣例

### 4. 構造補償

```text
H補=θ′σy/2
```

抵消幾何項給出理想跟隨基準，也說明為何需再換基底以符合實際耦合限制。 [1](<https://doi.org/10.1038/s41467-025-67693-6>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12847713/>)

成立條件：端點旋轉與讀出基底相容

### 5. 建立共振對照

```text
P右=sin²(κL)
```

零失諧下直接指數化 σx，第一個峰值後會回落。 [1](<https://doi.org/10.1038/s41467-025-67693-6>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12847713/>)

成立條件：固定實耦合

## 證據與結果

作者在調變波導陣列比較三種方案。圖 2 的共振轉移對長度敏感，超絕熱方案在較長樣品仍能把光送到另一端。 文中報告相對傳統絕熱泵浦約二十倍的尺度縮減，並討論 650 至 920 nm 的高效率區間。比較時應對齊各方案的目標轉移率及參考長度。 [1](<https://doi.org/10.1038/s41467-025-67693-6>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12847713/>)

證據閱讀範圍：full-text
限制：兩模約化忽略體模和損耗，以下的均勻耦合只建立共振對照。論文的高階基底變換須用實際波導參數重建。

理想共振對照在 40、60 mm 的轉移率分別為 1、0.5。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12847713/>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。計算值只屬對照曲線。

## 方法

- 由耦合模方程抽出兩邊緣模，檢查與體模的能隙。
- 在瞬時基底計算導數耦合，與原文迭代換基底對讀。
- 同時掃長度和波長，區分單點峰值與寬頻轉移區。

## 未解問題

- 若加入空間相關的波導寬度誤差，哪種方案的最低帶內轉移率較高？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12847713/>)
- 當體模能隙縮小時，兩模補償首先在哪個傳播位置失準？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12847713/>) [4](<https://doi.org/10.1021/acs.chemrev.2c00800>)

## 重現研究設計：局部核算與敏感度檢查

輸入：用圖 2 的兩個長度，將理想均勻耦合的首峰校在 40 mm。

1. 對照公開全文。圖 1 邊緣模與基底、圖 2 的 40 和 60 mm 樣品、圖 3 波長掃描。
2. 核對輸入。用圖 2 的兩個長度，將理想均勻耦合的首峰校在 40 mm。
3. 執行 python3 check.py，逐項對照上述推導。
4. 進一步改變假設。改掃 κ 的相對偏差並加入失諧，與圖 3 的波長容差分開比較。

基線：以共振首峰為 1，固定 κ 後延長樣品。

診斷：
- 計算值只屬對照曲線。
- 改掃 κ 的相對偏差並加入失諧，與圖 3 的波長容差分開比較。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：理想共振對照在 40、60 mm 的轉移率分別為 1、0.5。

## 已執行的數值核對

理想共振對照在 40、60 mm 的轉移率分別為 1、0.5。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-044/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-044/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12847713/>) 圖 1 邊緣模與基底、圖 2 的 40 和 60 mm 樣品、圖 3 波長掃描。
- [4](<https://doi.org/10.1021/acs.chemrev.2c00800>) 延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
- [1](<https://doi.org/10.1038/s41467-025-67693-6>) 引用時查核正式出版版本。

## 參考文獻

[1] Wu JL, Xiao KH, Ni X 等. Superadiabatic topological pumping on photonic chips. 2025. Nature Communications. https://doi.org/10.1038/s41467-025-67693-6
DOI: 10.1038/s41467-025-67693-6
查核範圍：原始研究，出版版本與正文圖表對讀。

[2] Wu JL, Xiao KH, Ni X 等. Superadiabatic topological pumping on photonic chips（公開全文）. 2025. PubMed Central. https://pmc.ncbi.nlm.nih.gov/articles/PMC12847713/
DOI: 未提供
查核範圍：圖 1 邊緣模與基底、圖 2 的 40 和 60 mm 樣品、圖 3 波長掃描。

[3] Wu JL, Xiao KH, Ni X 等. 清華大學（北京）｜原文署名與機構. 2025. PubMed 作者單位. https://pubmed.ncbi.nlm.nih.gov/41457153/
DOI: 未提供
查核範圍：原文作者列有 State Key Laboratory of Precision Measurement Technology and Instruments, Department of Precision Instrument, Tsinghua University, Beijing, China。此處按共同署名歸類。

[4] Xiang Ni, Simon Yves, Alex Krasnok 等. Topological Metamaterials. 2023. Chemical Reviews. https://doi.org/10.1021/acs.chemrev.2c00800
DOI: 10.1021/acs.chemrev.2c00800
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。

[5] Gui-Geng Liu, Subhaskar Mandal, Xiang Xi 等. Photonic axion insulator. 2025. Science. https://doi.org/10.1126/science.adr5234
DOI: 10.1126/science.adr5234
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。


---

# 十二公里離子光子連線，記憶等得到成功訊號嗎？

Metropolitan-scale ion-photon entanglement via a quantum network node with hybrid multiplexing enhancements

學門：X05, P03, M06
機構：清華大學（北京）
關係：原文作者列有 Center for Quantum Information, Institute for Interdisciplinary Information Sciences, Tsinghua University, Beijing, China。此處按共同署名歸類。
機構 ni2026-008：原文作者列有 Center for Quantum Information, Institute for Interdisciplinary Information Sciences, Tsinghua University, Beijing, China。此處按共同署名歸類。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12820163/>) [3](<https://pubmed.ncbi.nlm.nih.gov/41353254/>)
狀態：查讀公開全文指定段落，已執行局部數值核對。
查核：2026-12-06

## 研究問題

平均連線時間短於記憶相干時間，能保證每次都及時完成嗎？

作者以混合多工產生最多 44 個時間模式，12 km 光纖的成功率為每秒 4.28 次，記憶相干時間為 366 ± 11 ms。 等待時間有長尾，相干也會逐漸衰減。應分別估算指定時間前成功的比例，以及成功時仍保留的平均相干振幅。 12 km 條件下報告糾纏保真度約 89.8 ± 1.1%。它與每秒成功次數有不同分母，不能用其中一項代替另一項。

## 前沿意義

固定速率與指數退相干是另外設定的模型。實際批次嘗試、死時間和條件保真度需獨立量測。 多工增加單輪成功率卻拉長輪長時，哪個模式數最大化平均相干？

## 先備理論

- 指數分布
- 量子相干
- 條件機率

## 形式系統

```text
E[W]=∫P(W>t)dt=1/r
```

- r 是每秒成功事件數
- W 是首次成功時間
- T 是相干時間

假設：
- 輪長 δ 固定，成功率 p 獨立
- 積分從零到無限

積分存活曲線即可得到平均時間。

## 核心理論推導

### 1. 離散起點

```text
P(W>nδ)=(1−p)ⁿ
```

等待超過 n 輪意味每輪都失敗。 [1](<https://doi.org/10.1038/s41467-025-67311-5>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12820163/>)

成立條件：輪長 δ 固定，成功率 p 獨立

### 2. 連續極限

```text
P(W>t)→exp(−rt)
```

令 p=rδ 並縮短輪長。 [1](<https://doi.org/10.1038/s41467-025-67311-5>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12820163/>)

成立條件：稀有且平穩

### 3. 計算等待

```text
E[W]=∫P(W>t)dt=1/r
```

積分存活曲線即可得到平均時間。 [1](<https://doi.org/10.1038/s41467-025-67311-5>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12820163/>)

成立條件：積分從零到無限

### 4. 計算時間窗

```text
P(W≤T)=1−exp(−rT)
```

把 T 當作比較用的時間窗。 [1](<https://doi.org/10.1038/s41467-025-67311-5>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12820163/>)

成立條件：計時從空閒節點開始

### 5. 平均相干

```text
E[exp(−W/T)]=rT/(1+rT)
```

用等待密度 r exp(−rt) 加權並積分。 [1](<https://doi.org/10.1038/s41467-025-67311-5>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12820163/>)

成立條件：單指數振幅衰減

## 證據與結果

作者以混合多工產生最多 44 個時間模式，12 km 光纖的成功率為每秒 4.28 次，記憶相干時間為 366 ± 11 ms。 12 km 條件下報告糾纏保真度約 89.8 ± 1.1%。它與每秒成功次數有不同分母，不能用其中一項代替另一項。 [1](<https://doi.org/10.1038/s41467-025-67311-5>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12820163/>)

證據閱讀範圍：full-text
限制：固定速率與指數退相干是另外設定的模型。實際批次嘗試、死時間和條件保真度需獨立量測。

平均等待約 234 ms，模型給出 366 ms 內成功約 79.1%，平均剩餘相干約 0.610。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12820163/>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。相干振幅不能直接讀成糾纏保真度。

## 方法

- 將短距離、多公里及十二公里的每輪模式數和成功率分表。
- 由成功率推等待分布，與獨立量測的記憶衰減相乘。
- 分開報告等待、相干和成功後糾纏保真度。

## 未解問題

- 多工增加單輪成功率卻拉長輪長時，哪個模式數最大化平均相干？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12820163/>)
- 若兩端都需獨立成功，第一端等待第二端的時間分布如何受重置策略影響？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12820163/>) [4](<https://doi.org/10.1038/s41586-024-08404-x>)

## 重現研究設計：局部核算與敏感度檢查

輸入：r=4.28/s，T 取 0.355、0.366、0.377 秒。

1. 對照公開全文。圖 3 短距離多工、圖 4 記憶相干、圖 6 長光纖。勿把短距離計數率代入長距離結果。
2. 核對輸入。r=4.28/s，T 取 0.355、0.366、0.377 秒。
3. 執行 python3 check.py，逐項對照上述推導。
4. 進一步改變假設。用實測時間戳重算存活曲線，檢查批次間隔。

基線：原文平均約 234 ms。其餘為指定分布下的推論。

診斷：
- 相干振幅不能直接讀成糾纏保真度。
- 用實測時間戳重算存活曲線，檢查批次間隔。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：平均等待約 234 ms，模型給出 366 ms 內成功約 79.1%，平均剩餘相干約 0.610。

## 已執行的數值核對

平均等待約 234 ms，模型給出 366 ms 內成功約 79.1%，平均剩餘相干約 0.610。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-045/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-045/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12820163/>) 圖 3 短距離多工、圖 4 記憶相干、圖 6 長光纖。勿把短距離計數率代入長距離結果。
- [4](<https://doi.org/10.1038/s41586-024-08404-x>) 延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
- [1](<https://doi.org/10.1038/s41467-025-67311-5>) 引用時查核正式出版版本。
- [6](<https://zenodo.org/records/17590282>) 離子光子多工原始資料。依文章的資料或程式可用性聲明定位，未執行該外部資料包。

## 參考文獻

[1] Cui ZB, Wang ZQ, Lai PC 等. Metropolitan-scale ion-photon entanglement via a quantum network node with hybrid multiplexing enhancements. 2025. Nature Communications. https://doi.org/10.1038/s41467-025-67311-5
DOI: 10.1038/s41467-025-67311-5
查核範圍：原始研究，出版版本與正文圖表對讀。

[2] Cui ZB, Wang ZQ, Lai PC 等. Metropolitan-scale ion-photon entanglement via a quantum network node with hybrid multiplexing enhancements（公開全文）. 2025. PubMed Central. https://pmc.ncbi.nlm.nih.gov/articles/PMC12820163/
DOI: 未提供
查核範圍：圖 3 短距離多工、圖 4 記憶相干、圖 6 長光纖。勿把短距離計數率代入長距離結果。

[3] Cui ZB, Wang ZQ, Lai PC 等. 清華大學（北京）｜原文署名與機構. 2025. PubMed 作者單位. https://pubmed.ncbi.nlm.nih.gov/41353254/
DOI: 未提供
查核範圍：原文作者列有 Center for Quantum Information, Institute for Interdisciplinary Information Sciences, Tsinghua University, Beijing, China。此處按共同署名歸類。

[4] D. Main, P. Drmota, D. P. Nadlinger 等. Distributed quantum computing across an optical network link. 2025. Nature. https://doi.org/10.1038/s41586-024-08404-x
DOI: 10.1038/s41586-024-08404-x
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。

[5] L.-M. Duan, M. D. Lukin, J. I. Cirac 等. Long-distance quantum communication with atomic ensembles and linear optics. 2001. Nature. https://doi.org/10.1038/35106500
DOI: 10.1038/35106500
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。

[6] 原論文所列研究團隊. 離子光子多工原始資料. 頁面未標年份. 研究材料. https://zenodo.org/records/17590282
DOI: 未提供
查核範圍：依文章的資料或程式可用性聲明定位，未執行該外部資料包。


---

# 三個複本徵值相遇，怎樣證明只有一個本徵向量？

Quantum tomography of a third-order exceptional point in a dissipative trapped ion

學門：P05, M02
機構：清華大學（北京）
關係：原文作者列有 Center for Quantum Information, Institute for Interdisciplinary Information Sciences, Tsinghua University, Beijing, PR China。此處按共同署名歸類。
機構 ni2026-008：原文作者列有 Center for Quantum Information, Institute for Interdisciplinary Information Sciences, Tsinghua University, Beijing, PR China。此處按共同署名歸類。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12343828/>) [3](<https://pubmed.ncbi.nlm.nih.gov/40796773/>)
狀態：查讀公開全文指定段落，已執行局部數值核對。
查核：2026-12-06

## 研究問題

三條譜線重合為何不足以認定三階例外點？

受耗散的囚禁離子實驗把吸收光譜、本徵態層析與淬火動力學並列，分別探查有效哈密頓量及 Liouvillian 的退化。 重根只決定代數重數。還要檢查本徵空間維數、廣義本徵向量鏈，並分清條件演化和含量子跳躍的生成元。 在文中定義的耦合與耗散比 Ω/γ=1 處，有效三能階的三個本徵態合併。作者另用密度矩陣演化辨識內禀 Liouvillian 例外點，單看有效哈密頓量會漏掉這種情況。

## 前沿意義

下列 Jordan 塊示範一般擾動方向。特定對稱路徑可能出現不同冪次，不能據此宣稱實驗量到立方根增益。 若只能量到一個密度矩陣元素，哪些初態能把二次項與兩個相近指數區分？

## 先備理論

- Jordan 標準形
- 密度矩陣
- 複數譜

## 形式系統

```text
exp(−iNt)=I−itN−t²N²/2
```

- N 是三階上移矩陣
- E₃₁ 只有第三列第一欄為一
- ε 是無因次擾動

假設：
- 已在 Jordan 基底
- 初態與讀出能看見 N²

冪級數截斷，二次項記錄第三級鏈。

## 核心理論推導

### 1. 去除共同譜值

```text
H=λ₀I+N，N₁₂=N₂₃=1
```

其餘元素置零，保留最短的三級鏈。 [1](<https://doi.org/10.1038/s41467-025-62573-5>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12343828/>)

成立條件：已在 Jordan 基底

### 2. 查核鏈長

```text
N³=0，N²≠0，dim ker N=1
```

只有第一個基向量留在核，與三重普通退化可區分。 [1](<https://doi.org/10.1038/s41467-025-62573-5>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12343828/>)

成立條件：精確退化

### 3. 預測時間訊號

```text
exp(−iNt)=I−itN−t²N²/2
```

冪級數截斷，二次項記錄第三級鏈。 [1](<https://doi.org/10.1038/s41467-025-62573-5>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12343828/>)

成立條件：初態與讀出能看見 N²

### 4. 閉合鏈

```text
det[zI−N−εE₃₁]=z³−ε
```

行列式新增循環置換項。 [1](<https://doi.org/10.1038/s41467-025-62573-5>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12343828/>)

成立條件：只擾動左下角

### 5. 追蹤分支

```text
zₖ=ε^(1/3) exp(2πik/3)
```

繞原點一周交換分支，三周回原位。 [1](<https://doi.org/10.1038/s41467-025-62573-5>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12343828/>)

成立條件：連續跟蹤相位且避開零點

## 證據與結果

受耗散的囚禁離子實驗把吸收光譜、本徵態層析與淬火動力學並列，分別探查有效哈密頓量及 Liouvillian 的退化。 在文中定義的耦合與耗散比 Ω/γ=1 處，有效三能階的三個本徵態合併。作者另用密度矩陣演化辨識內禀 Liouvillian 例外點，單看有效哈密頓量會漏掉這種情況。 [1](<https://doi.org/10.1038/s41467-025-62573-5>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12343828/>)

證據閱讀範圍：full-text
限制：下列 Jordan 塊示範一般擾動方向。特定對稱路徑可能出現不同冪次，不能據此宣稱實驗量到立方根增益。

擾動放大千倍，標準形的譜半徑放大十倍。沿連續分支三圈才復原。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12343828/>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。這是解析標準形的數值核對。

## 方法

- 用吸收光譜定位複數譜的靠近區域。
- 以層析比較本徵向量是否合併，再檢查淬火訊號的時間依賴。
- 將條件哈密頓量與完整密度矩陣生成元分開討論。

## 未解問題

- 若只能量到一個密度矩陣元素，哪些初態能把二次項與兩個相近指數區分？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12343828/>)
- 加入保持受限對稱的擾動後，特徵多項式哪一項先出現？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12343828/>) [4](<https://doi.org/10.1126/science.1258479>)

## 重現研究設計：局部核算與敏感度檢查

輸入：無因次擾動 10⁻⁶、10⁻³，沿複平面連續繞行。

1. 對照公開全文。圖 1 譜、圖 2 態、圖 3 淬火。另讀文末內禀 Liouvillian 例外點的討論。
2. 核對輸入。無因次擾動 10⁻⁶、10⁻³，沿複平面連續繞行。
3. 執行 python3 check.py，逐項對照上述推導。
4. 進一步改變假設。把左下角改為對角擾動並比較根。

基線：普通三重簡併 λ₀I 的核維數為三，沒有二次時間項。

診斷：
- 這是解析標準形的數值核對。
- 把左下角改為對角擾動並比較根。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：擾動放大千倍，標準形的譜半徑放大十倍。沿連續分支三圈才復原。

## 已執行的數值核對

擾動放大千倍，標準形的譜半徑放大十倍。沿連續分支三圈才復原。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-046/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-046/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12343828/>) 圖 1 譜、圖 2 態、圖 3 淬火。另讀文末內禀 Liouvillian 例外點的討論。
- [4](<https://doi.org/10.1126/science.1258479>) 延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
- [1](<https://doi.org/10.1038/s41467-025-62573-5>) 引用時查核正式出版版本。
- [6](<https://doi.org/10.6084/m9.figshare.29301071>) 三階例外點量測資料。依文章的資料或程式可用性聲明定位，未執行該外部資料包。

## 參考文獻

[1] Chen YY, Li K, Zhang L 等. Quantum tomography of a third-order exceptional point in a dissipative trapped ion. 2025. Nature Communications. https://doi.org/10.1038/s41467-025-62573-5
DOI: 10.1038/s41467-025-62573-5
查核範圍：原始研究，出版版本與正文圖表對讀。

[2] Chen YY, Li K, Zhang L 等. Quantum tomography of a third-order exceptional point in a dissipative trapped ion（公開全文）. 2025. PubMed Central. https://pmc.ncbi.nlm.nih.gov/articles/PMC12343828/
DOI: 未提供
查核範圍：圖 1 譜、圖 2 態、圖 3 淬火。另讀文末內禀 Liouvillian 例外點的討論。

[3] Chen YY, Li K, Zhang L 等. 清華大學（北京）｜原文署名與機構. 2025. PubMed 作者單位. https://pubmed.ncbi.nlm.nih.gov/40796773/
DOI: 未提供
查核範圍：原文作者列有 Center for Quantum Information, Institute for Interdisciplinary Information Sciences, Tsinghua University, Beijing, PR China。此處按共同署名歸類。

[4] Liang Feng, Zi Jing Wong, Ren-Min Ma 等. Single-mode laser by parity-time symmetry breaking. 2014. Science. https://doi.org/10.1126/science.1258479
DOI: 10.1126/science.1258479
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。

[5] Hossein Hodaei, Mohammad-Ali Miri, Matthias Heinrich 等. Parity-time–symmetric microring lasers. 2014. Science. https://doi.org/10.1126/science.1258480
DOI: 10.1126/science.1258480
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。

[6] 原論文所列研究團隊. 三階例外點量測資料. 頁面未標年份. 研究材料. https://doi.org/10.6084/m9.figshare.29301071
DOI: 未提供
查核範圍：依文章的資料或程式可用性聲明定位，未執行該外部資料包。


---

# 光子晶片量到的頻峰，何時可以解讀成能隙？

Generalised quantum computational spectroscopy on a quantum chip

學門：X05, P05, X01
機構：北京大學
關係：原文作者列有 State Key Laboratory for Mesoscopic Physics, School of Physics, Peking University, Beijing, China。此處按共同署名歸類。
機構 ni2026-006：原文作者列有 State Key Laboratory for Mesoscopic Physics, School of Physics, Peking University, Beijing, China。此處按共同署名歸類。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13486694/>) [3](<https://pubmed.ncbi.nlm.nih.gov/42443169/>)
狀態：查讀公開全文指定段落，已執行局部數值核對。
查核：2026-12-06

## 研究問題

明明有兩個能級，為何自相關頻譜可能沒有對應的峰？

作者在可程式化矽光子晶片量取廣義自相關，涵蓋自旋、非厄米和週期驅動例。圖 3 自旋基準使用 120 個時間點。 可見性由初態權重和算符矩陣元共同決定。有限觀測窗還會把單一頻率分散到多個頻格。 圖 3 每點約使用一千次光子符合計數。增加每點計數能降低抽樣波動，增加總觀測時長則改變頻率解析度，兩者消耗的資源不同。

## 前沿意義

以下只推封閉、定態混合的相關譜。耗散使譜線展寬，受驅動系統還有準能量分支。 如何聯合設計多個 M，使每條待測躍遷至少在一組資料可見？

## 先備理論

- 譜分解
- 離散傅立葉轉換
- 量子測量

## 形式系統

```text
D(δ)=Σⱼ exp(ijδ)/N
```

- M 是厄米觀測量
- pₐ 是能量本徵態權重
- Δt 是取樣間距

假設：
- ℏ=1 且 ρ 與 H 對易
- 矩形窗、等距取樣

每個躍遷對鄰近頻格貢獻幾何級數，δ 為每步相位差。

## 核心理論推導

### 1. 寫相關函數

```text
C(t)=Tr[ρ M(t)M]
```

把量測問題改成時間延遲的函數。 [1](<https://doi.org/10.1038/s41467-026-74936-7>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13486694/>)

成立條件：ℏ=1 且 ρ 與 H 對易

### 2. 插入完備基底

```text
C(t)=Σₐᵦ pₐ abs(Mₐᵦ)² exp[i(Eₐ−Eᵦ)t]
```

躍遷權重為零時即使有能隙也不顯峰。 [1](<https://doi.org/10.1038/s41467-026-74936-7>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13486694/>)

成立條件：使用共同本徵基底

### 3. 有限窗求和

```text
D(δ)=Σⱼ exp(ijδ)/N
```

每個躍遷對鄰近頻格貢獻幾何級數，δ 為每步相位差。 [1](<https://doi.org/10.1038/s41467-026-74936-7>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13486694/>)

成立條件：矩形窗、等距取樣

### 4. 找第一個零點

```text
abs(D)=abs(sin(Nδ/2)/(N sin(δ/2)))
```

第一零點在 2π/N，換回角頻率須再除以 Δt。 [1](<https://doi.org/10.1038/s41467-026-74936-7>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13486694/>)

成立條件：零相位取連續極限

### 5. 檢查混疊

```text
ω≡ω+2πm/Δt
```

所有整數 m 都給出相同取樣，延長時間與縮短步距解決不同問題。 [1](<https://doi.org/10.1038/s41467-026-74936-7>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13486694/>)

成立條件：只使用等距序列

## 證據與結果

作者在可程式化矽光子晶片量取廣義自相關，涵蓋自旋、非厄米和週期驅動例。圖 3 自旋基準使用 120 個時間點。 圖 3 每點約使用一千次光子符合計數。增加每點計數能降低抽樣波動，增加總觀測時長則改變頻率解析度，兩者消耗的資源不同。 [1](<https://doi.org/10.1038/s41467-026-74936-7>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13486694/>)

證據閱讀範圍：full-text
限制：以下只推封閉、定態混合的相關譜。耗散使譜線展寬，受驅動系統還有準能量分支。

偏半格時最近格振幅約 0.637，偏整格時趨近零。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13486694/>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。合成訊號沒有晶片噪聲。

## 方法

- 從受控演化取得自相關的複數分量。
- 由初態與量測算符列出可見躍遷，再作有限時間傅立葉分析。
- 把封閉系統基準和開放、週期驅動的峰義分開。

## 未解問題

- 如何聯合設計多個 M，使每條待測躍遷至少在一組資料可見？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13486694/>)
- 若兩模式的衰減時間短於觀測窗，何時增加時間點已無法改善分辨率？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13486694/>) [4](<https://doi.org/10.1038/s41578-022-00530-0>)

## 重現研究設計：局部核算與敏感度檢查

輸入：沿用 N=120，設定 Δt=1，合成落在頻格上和偏半格的單頻訊號。

1. 對照公開全文。圖 1 的受控演化、圖 3 兩自旋基準、圖 4 開放與週期系統。對照有限時間平均留下的非對角項。
2. 核對輸入。沿用 N=120，設定 Δt=1，合成落在頻格上和偏半格的單頻訊號。
3. 執行 python3 check.py，逐項對照上述推導。
4. 進一步改變假設。換 Hann 窗後同時比較主瓣寬度與旁瓣。

基線：對齊頻格且振幅歸一時，匹配振幅等於一。

診斷：
- 合成訊號沒有晶片噪聲。
- 換 Hann 窗後同時比較主瓣寬度與旁瓣。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：偏半格時最近格振幅約 0.637，偏整格時趨近零。

## 已執行的數值核對

偏半格時最近格振幅約 0.637，偏整格時趨近零。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-047/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-047/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13486694/>) 圖 1 的受控演化、圖 3 兩自旋基準、圖 4 開放與週期系統。對照有限時間平均留下的非對角項。
- [4](<https://doi.org/10.1038/s41578-022-00530-0>) 延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
- [1](<https://doi.org/10.1038/s41467-026-74936-7>) 引用時查核正式出版版本。
- [6](<https://github.com/Celesoar/MindQuantum-for-UQCS>) 含噪量子電路模擬程式。依文章的資料或程式可用性聲明定位，未執行該外部資料包。

## 參考文獻

[1] Zhai C, Sun J, Huang J 等. Generalised quantum computational spectroscopy on a quantum chip. 2026. Nature Communications. https://doi.org/10.1038/s41467-026-74936-7
DOI: 10.1038/s41467-026-74936-7
查核範圍：原始研究，出版版本與正文圖表對讀。

[2] Zhai C, Sun J, Huang J 等. Generalised quantum computational spectroscopy on a quantum chip（公開全文）. 2026. PubMed Central. https://pmc.ncbi.nlm.nih.gov/articles/PMC13486694/
DOI: 未提供
查核範圍：圖 1 的受控演化、圖 3 兩自旋基準、圖 4 開放與週期系統。對照有限時間平均留下的非對角項。

[3] Zhai C, Sun J, Huang J 等. 北京大學｜原文署名與機構. 2026. PubMed 作者單位. https://pubmed.ncbi.nlm.nih.gov/42443169/
DOI: 未提供
查核範圍：原文作者列有 State Key Laboratory for Mesoscopic Physics, School of Physics, Peking University, Beijing, China。此處按共同署名歸類。

[4] Alfred Zong, Bailey R. Nebgen, Sheng-Chih Lin 等. Emerging ultrafast techniques for studying quantum materials. 2023. Nature Reviews Materials. https://doi.org/10.1038/s41578-022-00530-0
DOI: 10.1038/s41578-022-00530-0
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。

[5] F. J. García de Abajo. Optical excitations in electron microscopy. 2010. Reviews of Modern Physics. https://doi.org/10.1103/revmodphys.82.209
DOI: 10.1103/revmodphys.82.209
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。

[6] 原論文所列研究團隊. 含噪量子電路模擬程式. 頁面未標年份. 研究材料. https://github.com/Celesoar/MindQuantum-for-UQCS
DOI: 未提供
查核範圍：依文章的資料或程式可用性聲明定位，未執行該外部資料包。


---

# 從動量峰辨認維度跨越時，有限視窗會製造什麼偏差？

Probing universal phase diagram of dimensional crossover with an atomic quantum simulator

學門：P04, P05
機構：北京大學
關係：原文作者列有 State Key Laboratory of Photonics and Communications, School of Electronics, Peking University, Beijing, China。此處按共同署名歸類。
機構 ni2026-006：原文作者列有 State Key Laboratory of Photonics and Communications, School of Electronics, Peking University, Beijing, China。此處按共同署名歸類。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13254326/>) [3](<https://pubmed.ncbi.nlm.nih.gov/41986368/>)
狀態：查讀公開全文指定段落，已執行局部數值核對。
查核：2026-12-06

## 研究問題

中央動量窗內的粒子比例下降，是否足以判定某方向失去量子相干？

作者調節光晶格與初始溫度，繪出從三維到零維的量子區域，也看到先經較低維量子區域再進入熱區域的路徑。 這個比例同時依賴動量寬度、系統長度和成像解析度。需把各方向的變化與空間關聯函數對讀。 圖 2 以 23、36、199、223 nK 四組初始溫度呈現相圖。圖 3 的特殊路徑提醒讀者，加熱途中觀察到低維特徵時，須同時確認哪些方向仍保有相干。

## 前沿意義

高斯單峰只是量測偏差的對照。實際相界另用分段擬合及關聯函數，不能由一個比例直接指定。 跨溫度比較時，若以各次實測 L 修正視窗，轉折點移動多少？

## 先備理論

- 玻色凝聚
- 高斯積分
- 有限尺寸效應

## 形式系統

```text
f=erf[K/(√2 σ)]
```

- L 是指定方向長度
- σ 是動量波數標準差
- s 是成像核寬度

假設：
- 總粒子數有限
- 對稱單峰

把波數除以標準差即可化成標準常態積分。

## 核心理論推導

### 1. 邊際化

```text
p(kᵧ)=∫n(k)d kₓ d k_z /∫n(k)d³k
```

將其他方向積掉，保留一個歸一化分布。 [1](<https://doi.org/10.1038/s41467-026-71881-3>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13254326/>)

成立條件：總粒子數有限

### 2. 設積分窗

```text
K=2π/L，f=∫₋ᴷᴷp(k)dk
```

窗寬隨系統尺寸而改變。 [1](<https://doi.org/10.1038/s41467-026-71881-3>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13254326/>)

成立條件：依正文方向定義

### 3. 積分高斯

```text
f=erf[K/(√2 σ)]
```

把波數除以標準差即可化成標準常態積分。 [1](<https://doi.org/10.1038/s41467-026-71881-3>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13254326/>)

成立條件：對稱單峰

### 4. 加入解析度

```text
σ觀²=σ²+s²
```

獨立高斯卷積使變異數相加。 [1](<https://doi.org/10.1038/s41467-026-71881-3>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13254326/>)

成立條件：點擴散核已校準

### 5. 辨識退化

```text
f觀=erf[2π/(L√(2(σ²+s²)))]
```

只看比例只能限制長度乘以有效寬度，兩者無法分別反演。 [1](<https://doi.org/10.1038/s41467-026-71881-3>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13254326/>)

成立條件：忽略背景與有限像素

## 證據與結果

作者調節光晶格與初始溫度，繪出從三維到零維的量子區域，也看到先經較低維量子區域再進入熱區域的路徑。 圖 2 以 23、36、199、223 nK 四組初始溫度呈現相圖。圖 3 的特殊路徑提醒讀者，加熱途中觀察到低維特徵時，須同時確認哪些方向仍保有相干。 [1](<https://doi.org/10.1038/s41467-026-71881-3>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13254326/>)

證據閱讀範圍：full-text
限制：高斯單峰只是量測偏差的對照。實際相界另用分段擬合及關聯函數，不能由一個比例直接指定。

解析度寬度等於真實寬度時，中央比例由 0.683 降到 0.520。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13254326/>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。這些是儀器效應算例。

## 方法

- 沿各方向積分動量影像，按系統尺寸設定中央窗。
- 在晶格深度掃描中分段擬合轉折，與關聯函數的判據對讀。
- 依初始溫度分面，比較直接進入熱區域與經低維區域的路徑。

## 未解問題

- 跨溫度比較時，若以各次實測 L 修正視窗，轉折點移動多少？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13254326/>)
- 用兩種解析度聯合擬合，能否把熱尾與窄相干峰分離？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13254326/>) [4](<https://doi.org/10.1090/conm/601/11962>)

## 重現研究設計：局部核算與敏感度檢查

輸入：令 K=σ=1，比較 s=0、s=σ 和長度加倍。

1. 對照公開全文。正文式 1 的方向零動量比例與圖 1、2 的轉折判讀。圖 2 使用初始溫度標示不同面板。
2. 核對輸入。令 K=σ=1，比較 s=0、s=σ 和長度加倍。
3. 執行 python3 check.py，逐項對照上述推導。
4. 進一步改變假設。加入寬熱尾並改用固定物理窗口比較。

基線：無模糊且積到一個標準差應約為 68.27%。

診斷：
- 這些是儀器效應算例。
- 加入寬熱尾並改用固定物理窗口比較。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：解析度寬度等於真實寬度時，中央比例由 0.683 降到 0.520。

## 已執行的數值核對

解析度寬度等於真實寬度時，中央比例由 0.683 降到 0.520。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-048/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-048/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13254326/>) 正文式 1 的方向零動量比例與圖 1、2 的轉折判讀。圖 2 使用初始溫度標示不同面板。
- [4](<https://doi.org/10.1090/conm/601/11962>) 延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
- [1](<https://doi.org/10.1038/s41467-026-71881-3>) 引用時查核正式出版版本。
- [6](<https://doi.org/10.5281/zenodo.17558857>) 維度跨越圖表資料。依文章的資料或程式可用性聲明定位，未執行該外部資料包。

## 參考文獻

[1] Tian J, Yu Z, Liu J 等. Probing universal phase diagram of dimensional crossover with an atomic quantum simulator. 2026. Nature Communications. https://doi.org/10.1038/s41467-026-71881-3
DOI: 10.1038/s41467-026-71881-3
查核範圍：原始研究，出版版本與正文圖表對讀。

[2] Tian J, Yu Z, Liu J 等. Probing universal phase diagram of dimensional crossover with an atomic quantum simulator（公開全文）. 2026. PubMed Central. https://pmc.ncbi.nlm.nih.gov/articles/PMC13254326/
DOI: 未提供
查核範圍：正文式 1 的方向零動量比例與圖 1、2 的轉折判讀。圖 2 使用初始溫度標示不同面板。

[3] Tian J, Yu Z, Liu J 等. 北京大學｜原文署名與機構. 2026. PubMed 作者單位. https://pubmed.ncbi.nlm.nih.gov/41986368/
DOI: 未提供
查核範圍：原文作者列有 State Key Laboratory of Photonics and Communications, School of Electronics, Peking University, Beijing, China。此處按共同署名歸類。

[4] Eric Akkermans. Statistical Mechanics and Quantum Fields on Fractals. 2013. Contemporary Mathematics. https://doi.org/10.1090/conm/601/11962
DOI: 10.1090/conm/601/11962
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。

[5] Anuradha Jagannathan. The Fibonacci quasicrystal: Case study of hidden dimensions and multifractality. 2021. Reviews of Modern Physics. https://doi.org/10.1103/revmodphys.93.045001
DOI: 10.1103/revmodphys.93.045001
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。

[6] 原論文所列研究團隊. 維度跨越圖表資料. 頁面未標年份. 研究材料. https://doi.org/10.5281/zenodo.17558857
DOI: 未提供
查核範圍：依文章的資料或程式可用性聲明定位，未執行該外部資料包。


---

# 八公分薄膜的靜壓靈敏度如何約束面張力？

Highly sensitive microphones based on large freestanding reduced graphene oxide membranes

學門：P01, C05, P03
機構：北京大學
關係：原文作者列有 State Key Lab for Mesoscopic Physics, Frontiers Science Centre for Nano-optoelectronics, School of Physics, Peking University, Beijing, China。此處按共同署名歸類。
機構 ni2026-006：原文作者列有 State Key Lab for Mesoscopic Physics, Frontiers Science Centre for Nano-optoelectronics, School of Physics, Peking University, Beijing, China。此處按共同署名歸類。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13357591/>) [3](<https://pubmed.ncbi.nlm.nih.gov/42091605/>)
狀態：查讀公開全文指定段落，已執行局部數值核對。
查核：2026-12-06

## 研究問題

大口徑薄膜的高位移響應，能直接推知麥克風頻寬嗎？

原文報導直徑 8 cm、厚度 80 nm 的大面積薄膜，靜壓響應可達約 500 μm/Pa，另測試動態麥克風。 靜態斜率主要限制張力與口徑的組合，動態頻率另依賴面密度、氣體負載與邊界。兩項量測須分開讀。 原文另報告 1 kHz 下最高約 115 dB 的動態訊噪比。若要換算等效輸入噪聲，還需聲壓振幅、積分頻寬與讀出鏈增益。

## 前沿意義

把最大尺寸與代表斜率放進同一理想膜，只估等效張力量級。實際裝置的有效懸空半徑、預應力與電極需逐件核實。 用掃描位移直接量到的徑向曲線能否辨認非均勻張力？

## 先備理論

- 連續介質
- 軸對稱方程
- 量綱分析

## 形式系統

```text
w(r)=p(a²−r²)/(4T)
```

- a 是半徑
- T 是每單位長度張力
- w 是位移
- μ 是面密度

假設：
- 小斜率，忽略彎曲
- 圓形自由跨距

令 w(a)=0 得到拋物線。

## 核心理論推導

### 1. 平衡環形薄片

```text
T(rw′)′/r=−p
```

均勻壓差由面內張力的垂直分量平衡。 [1](<https://doi.org/10.1038/s41467-026-72771-4>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13357591/>)

成立條件：小斜率，忽略彎曲

### 2. 排除奇點

```text
w′=−pr/(2T)
```

一次積分後用中心正則條件去掉 1/r 項。 [1](<https://doi.org/10.1038/s41467-026-72771-4>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13357591/>)

成立條件：張力均勻

### 3. 套用固定邊界

```text
w(r)=p(a²−r²)/(4T)
```

令 w(a)=0 得到拋物線。 [1](<https://doi.org/10.1038/s41467-026-72771-4>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13357591/>)

成立條件：圓形自由跨距

### 4. 反推面張力

```text
S中心=a²/(4T)，S平均=S中心/2
```

面積平均要用 2r/a² 加權，混用會使反演差一倍。 [1](<https://doi.org/10.1038/s41467-026-72771-4>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13357591/>)

成立條件：線性靜態區間

### 5. 連到動態

```text
f₀≈2.405√(T/μ)/(2πa)
```

第一個軸對稱貝塞爾零點決定基頻，面密度仍待量測。 [1](<https://doi.org/10.1038/s41467-026-72771-4>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13357591/>)

成立條件：真空理想膜

## 證據與結果

原文報導直徑 8 cm、厚度 80 nm 的大面積薄膜，靜壓響應可達約 500 μm/Pa，另測試動態麥克風。 原文另報告 1 kHz 下最高約 115 dB 的動態訊噪比。若要換算等效輸入噪聲，還需聲壓振幅、積分頻寬與讀出鏈增益。 [1](<https://doi.org/10.1038/s41467-026-72771-4>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13357591/>)

證據閱讀範圍：full-text
限制：把最大尺寸與代表斜率放進同一理想膜，只估等效張力量級。實際裝置的有效懸空半徑、預應力與電極需逐件核實。

徑厚比為百萬。條件推算的張力在中心與平均讀出下分別為 0.8 與 0.4 N/m。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13357591/>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。張力值依賴假定的有效跨距。

## 方法

- 從自由跨距與厚度核算幾何比。
- 用壓差對中心位移的局部斜率估面張力，另算面積平均讀出。
- 將靜壓、頻率響應和辨識任務分表，避免把不同裝置條件混用。

## 未解問題

- 用掃描位移直接量到的徑向曲線能否辨認非均勻張力？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13357591/>)
- 若氣隙縮小，電容讀出增益與空氣阻尼如何共同改變有效頻帶？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13357591/>) [4](<https://doi.org/10.1002/adma.201904020>)

## 重現研究設計：局部核算與敏感度檢查

輸入：直徑 0.08 m、厚 80 nm、斜率 500×10⁻⁶ m/Pa。

1. 對照公開全文。圖 1 幾何模型、圖 3b 壓差位移斜率、圖 4 動態訊噪。先查量的是中心或面積平均。
2. 核對輸入。直徑 0.08 m、厚 80 nm、斜率 500×10⁻⁶ m/Pa。
3. 執行 python3 check.py，逐項對照上述推導。
4. 進一步改變假設。以實測跨距替換直徑，檢查平方敏感度。

基線：先驗算直徑厚度比，再比較兩種讀出定義。

診斷：
- 張力值依賴假定的有效跨距。
- 以實測跨距替換直徑，檢查平方敏感度。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：徑厚比為百萬。條件推算的張力在中心與平均讀出下分別為 0.8 與 0.4 N/m。

## 已執行的數值核對

徑厚比為百萬。條件推算的張力在中心與平均讀出下分別為 0.8 與 0.4 N/m。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-049/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-049/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13357591/>) 圖 1 幾何模型、圖 3b 壓差位移斜率、圖 4 動態訊噪。先查量的是中心或面積平均。
- [4](<https://doi.org/10.1002/adma.201904020>) 延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
- [1](<https://doi.org/10.1038/s41467-026-72771-4>) 引用時查核正式出版版本。

## 參考文獻

[1] Zhao G, Zheng Y, Liu C 等. Highly sensitive microphones based on large freestanding reduced graphene oxide membranes. 2026. Nature Communications. https://doi.org/10.1038/s41467-026-72771-4
DOI: 10.1038/s41467-026-72771-4
查核範圍：原始研究，出版版本與正文圖表對讀。

[2] Zhao G, Zheng Y, Liu C 等. Highly sensitive microphones based on large freestanding reduced graphene oxide membranes（公開全文）. 2026. PubMed Central. https://pmc.ncbi.nlm.nih.gov/articles/PMC13357591/
DOI: 未提供
查核範圍：圖 1 幾何模型、圖 3b 壓差位移斜率、圖 4 動態訊噪。先查量的是中心或面積平均。

[3] Zhao G, Zheng Y, Liu C 等. 北京大學｜原文署名與機構. 2026. PubMed 作者單位. https://pubmed.ncbi.nlm.nih.gov/42091605/
DOI: 未提供
查核範圍：原文作者列有 State Key Lab for Mesoscopic Physics, Frontiers Science Centre for Nano-optoelectronics, School of Physics, Peking University, Beijing, China。此處按共同署名歸類。

[4] Young Hoon Jung, Seong Kwang Hong, Hee Seung Wang 等. Flexible Piezoelectric Acoustic Sensors and Machine Learning for Speech Processing. 2019. Advanced Materials. https://doi.org/10.1002/adma.201904020
DOI: 10.1002/adma.201904020
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。

[5] Hengyu Guo, Xianjie Pu, Jie Chen 等. A highly sensitive, self-powered triboelectric auditory sensor for social robotics and hearing aids. 2018. Science Robotics. https://doi.org/10.1126/scirobotics.aat2516
DOI: 10.1126/scirobotics.aat2516
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。


---

# 森林遇熱又遇旱，怎麼判斷兩種逆境彼此放大？

Biodiversity buffers forest ecosystems from compound climate extremes

學門：L04, E03, M06
機構：北京大學
關係：原文作者列有 Institute of Ecology, College of Urban and Environmental Science and Key Laboratory for Earth Surface Processes of the Ministry of Education, Peking University, Beijing, China。此處按共同署名歸類。
機構 ni2026-006：原文作者列有 Institute of Ecology, College of Urban and Environmental Science and Key Laboratory for Earth Surface Processes of the Ministry of Education, Peking University, Beijing, China。此處按共同署名歸類。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13486676/>) [3](<https://pubmed.ncbi.nlm.nih.gov/42443190/>)
狀態：查讀公開全文指定段落，已執行局部數值核對。
查核：2026-12-06

## 研究問題

兩種逆境同時發生時損失更大，是否已足以稱為協同作用？

研究發現較高樹種多樣性與較佳抵抗和恢復相關。圖 4 中熱旱協同的樣區比例在當年與後續階段分別約 72% 和 69%。 需要先選擇單獨衝擊相加或相乘的零模型，再分開計算受擾當年和次年的偏差。兩種尺度可能給出不同判定。 熱與過濕共同發生時，兩階段協同比例約為 53% 與 63%。因此以當年損失排序和以隔年殘留影響排序，兩種逆境的差距並不相同。

## 前沿意義

樣區比例無法給出每區損失幅度，也無法單獨識別植樹干預的因果效果。相鄰樣區與共同氣候驅動需納入。 把正常年改為隨林齡漂移的反事實基線，協同分類有多少翻轉？

## 先備理論

- 反事實比較
- 交互作用
- 空間自相關

## 形式系統

```text
I乘=L_HD−[1−(1−L_H)(1−L_D)]
```

- Y₀ 是正常年平均
- H、D 表示熱與旱
- L 是用正數表示損失的比例

假設：
- 基準為正且可比較
- 相對保留比例獨立

讓第二次損失作用在剩餘生長量上。

## 核心理論推導

### 1. 統一方向

```text
Lₓ=1−Yₓ/Y₀
```

把負的生長偏差換成正損失，避免判讀符號相反。 [1](<https://doi.org/10.1038/s41467-026-75370-5>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13486676/>)

成立條件：基準為正且可比較

### 2. 相加基準

```text
I加=L_HD−L_H−L_D
```

扣掉兩個主效應，正值表示超額損失。 [1](<https://doi.org/10.1038/s41467-026-75370-5>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13486676/>)

成立條件：同一時間窗

### 3. 相乘基準

```text
I乘=L_HD−[1−(1−L_H)(1−L_D)]
```

讓第二次損失作用在剩餘生長量上。 [1](<https://doi.org/10.1038/s41467-026-75370-5>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13486676/>)

成立條件：相對保留比例獨立

### 4. 找判別分歧

```text
I乘−I加=L_H L_D
```

兩個單獨損失愈大，尺度選擇影響愈大。 [1](<https://doi.org/10.1038/s41467-026-75370-5>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13486676/>)

成立條件：共用同一正常年基準

### 5. 回到樣區比例

```text
q=Σₛ 1[Iₛ>0]/N
```

先逐區判定再取比例，不能從平均損失直接得到 q。 [1](<https://doi.org/10.1038/s41467-026-75370-5>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13486676/>)

成立條件：示意等權且排除缺測

## 證據與結果

研究發現較高樹種多樣性與較佳抵抗和恢復相關。圖 4 中熱旱協同的樣區比例在當年與後續階段分別約 72% 和 69%。 熱與過濕共同發生時，兩階段協同比例約為 53% 與 63%。因此以當年損失排序和以隔年殘留影響排序，兩種逆境的差距並不相同。 [1](<https://doi.org/10.1038/s41467-026-75370-5>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13486676/>)

證據閱讀範圍：full-text
限制：樣區比例無法給出每區損失幅度，也無法單獨識別植樹干預的因果效果。相鄰樣區與共同氣候驅動需納入。

熱旱與熱濕的協同比例分別變動 −3、+10 個百分點。算例在相加與相乘基準下分別為 −0.03、+0.03。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13486676/>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。兩階段邊際差沒有配對不確定度。

## 方法

- 以正常年為基準，分別記錄受擾和後續年度生長偏差。
- 逐樣區將共同衝擊與兩個單獨衝擊比較。
- 把協同的出現比例、幅度和物種豐富度效應分開估計。

## 未解問題

- 把正常年改為隨林齡漂移的反事實基線，協同分類有多少翻轉？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13486676/>)
- 在同氣候帶內配對樹種豐富度不同的樣區，並按區域封鎖驗證，多樣性效應仍穩定嗎？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13486676/>) [4](<https://doi.org/10.1038/s41586-023-06723-z>)

## 重現研究設計：局部核算與敏感度檢查

輸入：圖 4 的四個百分比，另設熱損失 20%、旱損失 30%、共同損失 47%。

1. 對照公開全文。圖 4 協同比例、圖 5 物種豐富度與方法式 4、5 的正常年參照。下列另設乘法基準作敏感度分析。
2. 核對輸入。圖 4 的四個百分比，另設熱損失 20%、旱損失 30%、共同損失 47%。
3. 執行 python3 check.py，逐項對照上述推導。
4. 進一步改變假設。對共同樣區按氣候區分塊重抽並重算兩種尺度。

基線：比較協同比例的百分點差，另以兩種零模型判讀同一教學樣區。

診斷：
- 兩階段邊際差沒有配對不確定度。
- 對共同樣區按氣候區分塊重抽並重算兩種尺度。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：熱旱與熱濕的協同比例分別變動 −3、+10 個百分點。算例在相加與相乘基準下分別為 −0.03、+0.03。

## 已執行的數值核對

熱旱與熱濕的協同比例分別變動 −3、+10 個百分點。算例在相加與相乘基準下分別為 −0.03、+0.03。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-050/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-050/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13486676/>) 圖 4 協同比例、圖 5 物種豐富度與方法式 4、5 的正常年參照。下列另設乘法基準作敏感度分析。
- [4](<https://doi.org/10.1038/s41586-023-06723-z>) 延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
- [1](<https://doi.org/10.1038/s41467-026-75370-5>) 引用時查核正式出版版本。
- [6](<https://doi.org/10.6084/m9.figshare.29359112>) 森林複合極端分析資料。依文章的資料或程式可用性聲明定位，未執行該外部資料包。
- [7](<https://github.com/xuetaoqiao/compoundextremes/releases/tag/v1.0.0>) 複合極端分析程式 v1.0.0。依文章的資料或程式可用性聲明定位，未執行該外部資料包。

## 參考文獻

[1] Qiao X, Zscheischler J, Loreau M 等. Biodiversity buffers forest ecosystems from compound climate extremes. 2026. Nature Communications. https://doi.org/10.1038/s41467-026-75370-5
DOI: 10.1038/s41467-026-75370-5
查核範圍：原始研究，出版版本與正文圖表對讀。

[2] Qiao X, Zscheischler J, Loreau M 等. Biodiversity buffers forest ecosystems from compound climate extremes（公開全文）. 2026. PubMed Central. https://pmc.ncbi.nlm.nih.gov/articles/PMC13486676/
DOI: 未提供
查核範圍：圖 4 協同比例、圖 5 物種豐富度與方法式 4、5 的正常年參照。下列另設乘法基準作敏感度分析。

[3] Qiao X, Zscheischler J, Loreau M 等. 北京大學｜原文署名與機構. 2026. PubMed 作者單位. https://pubmed.ncbi.nlm.nih.gov/42443190/
DOI: 未提供
查核範圍：原文作者列有 Institute of Ecology, College of Urban and Environmental Science and Key Laboratory for Earth Surface Processes of the Ministry of Education, Peking University, Beijing, China。此處按共同署名歸類。

[4] Lidong Mo, Constantin M. Zohner, Peter B. Reich 等. Integrated global assessment of the natural forest carbon potential. 2023. Nature. https://doi.org/10.1038/s41586-023-06723-z
DOI: 10.1038/s41586-023-06723-z
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。

[5] Sebastiaan Luyssaert, E. -Detlef Schulze, Annett Börner 等. Old-growth forests as global carbon sinks. 2008. Nature. https://doi.org/10.1038/nature07276
DOI: 10.1038/nature07276
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。

[6] 原論文所列研究團隊. 森林複合極端分析資料. 頁面未標年份. 研究材料. https://doi.org/10.6084/m9.figshare.29359112
DOI: 未提供
查核範圍：依文章的資料或程式可用性聲明定位，未執行該外部資料包。

[7] 原論文所列研究團隊. 複合極端分析程式 v1.0.0. 頁面未標年份. 研究材料. https://github.com/xuetaoqiao/compoundextremes/releases/tag/v1.0.0
DOI: 未提供
查核範圍：依文章的資料或程式可用性聲明定位，未執行該外部資料包。


---

# 室溫下最低朗道帶仍佔多數，單看能隙夠嗎？

Phonon-scattering-induced linear magnetoresistance in the quantum limit up to room temperature

學門：P07, P04
機構：北京大學
關係：原文作者列有 International Center for Quantum Materials, School of Physics, Peking University, Beijing, China。此處按共同署名歸類。
機構 ni2026-006：原文作者列有 International Center for Quantum Materials, School of Physics, Peking University, Beijing, China。此處按共同署名歸類。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13249866/>) [3](<https://pubmed.ncbi.nlm.nih.gov/41980978/>)
狀態：查讀公開全文指定段落，已執行局部數值核對。
查核：2026-12-06

## 研究問題

最低激發能大於熱能，能否直接算出最低朗道帶的載子比例？

碲的高場輸運研究提出聲子散射機制。作者數值估計在 300 K、15 T 與 20 T，最低帶分別佔 63.13% 與 70.65%。 能隙控制熱激發尺度，佔據率還要沿磁場方向積分態密度並確定化學勢。要解釋磁阻斜率，還需散射模型。 研究跨 40 至 300 K，磁場最高 60 T。橫向與縱向線性磁阻斜率的逆溫度依賴，是作者判斷聲子散射角色的重要依據。僅看到磁阻對場呈線性，仍容許其他輸運解釋。

## 前沿意義

這兩項比例來自論文計算。下列二能階對照省略色散、簡併差與費米統計，偏差可用來診斷簡化程度。 若用實測載子濃度自洽求 μ(B,T)，不同晶向的最低帶比例會如何改變？

## 先備理論

- 朗道能階
- 費米分布
- 輸運散射

## 形式系統

```text
Nₙ=∫Dₙ(E,B) fFD(E−μ,T)dE
```

- Dₙ 是第 n 帶態密度
- μ 是化學勢
- Δ 是能隙
- Γ 是展寬

假設：
- 室溫取 300 K
- 平衡近似

每個允許能量都要乘上態密度和佔據機率。

## 核心理論推導

### 1. 建立熱尺度

```text
kBT=0.08617333 T meV
```

此式 T 使用開爾文，勿把磁場單位誤代。 [1](<https://doi.org/10.1038/s41467-026-71665-9>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13249866/>)

成立條件：室溫取 300 K

### 2. 檢查兩種展寬

```text
Δ/(kBT)≥39/(kBT)，Γ/Δ<3.8/39
```

熱佔據與無序展寬是不同判準。 [1](<https://doi.org/10.1038/s41467-026-71665-9>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13249866/>)

成立條件：採文中能量估計

### 3. 寫出帶佔據

```text
Nₙ=∫Dₙ(E,B) fFD(E−μ,T)dE
```

每個允許能量都要乘上態密度和佔據機率。 [1](<https://doi.org/10.1038/s41467-026-71665-9>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13249866/>)

成立條件：平衡近似

### 4. 歸一並約化

```text
p₀=N₀/ΣNₙ≈1/(1+exp(−Δ/kBT))
```

右式只留下兩個等簡併離散能級，權重比化為玻爾茲曼因子。 [1](<https://doi.org/10.1038/s41467-026-71665-9>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13249866/>)

成立條件：稀薄極限

### 5. 量化偏差

```text
δ=p₀簡化−p₀論文
```

同場同溫比較可揭示單能隙近似漏掉多少結構。 [1](<https://doi.org/10.1038/s41467-026-71665-9>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13249866/>)

成立條件：以 39 meV 作示意

## 證據與結果

碲的高場輸運研究提出聲子散射機制。作者數值估計在 300 K、15 T 與 20 T，最低帶分別佔 63.13% 與 70.65%。 研究跨 40 至 300 K，磁場最高 60 T。橫向與縱向線性磁阻斜率的逆溫度依賴，是作者判斷聲子散射角色的重要依據。僅看到磁阻對場呈線性，仍容許其他輸運解釋。 [1](<https://doi.org/10.1038/s41467-026-71665-9>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13249866/>)

證據閱讀範圍：full-text
限制：這兩項比例來自論文計算。下列二能階對照省略色散、簡併差與費米統計，偏差可用來診斷簡化程度。

熱能約 25.85 meV。二能階給出約 81.9%，比 15 T 的原文多約 18.8 個百分點。原文兩場相差 7.52 個百分點。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13249866/>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。簡化模型的偏差無法單獨認定散射機制。

## 方法

- 把不同溫度的磁阻曲線與朗道帶分離尺度並列。
- 比較熱能、展寬及激發能，再積分各帶的佔據權重。
- 以二能階極限檢查偏差，另讀聲子散射對輸運的影響。

## 未解問題

- 若用實測載子濃度自洽求 μ(B,T)，不同晶向的最低帶比例會如何改變？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13249866/>)
- 哪個溫度及角度聯合掃描最能區分聲子散射與遷移率不均造成的線性磁阻？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13249866/>) [4](<https://doi.org/10.1126/science.1137201>)

## 重現研究設計：局部核算與敏感度檢查

輸入：300 K、39 meV、展寬上界 3.8 meV，圖 4 兩個場強的比例。

1. 對照公開全文。圖 2 磁阻、圖 3 散射、圖 4 佔據分布及補表 S5。39 meV 是 15 T 下文中討論的最低激發尺度下界。
2. 核對輸入。300 K、39 meV、展寬上界 3.8 meV，圖 4 兩個場強的比例。
3. 執行 python3 check.py，逐項對照上述推導。
4. 進一步改變假設。增加具有不同有效質量的連續子帶並固定總濃度。

基線：15 T 對照只採等簡併二能階。20 T 僅核對原文比例差。

診斷：
- 簡化模型的偏差無法單獨認定散射機制。
- 增加具有不同有效質量的連續子帶並固定總濃度。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：熱能約 25.85 meV。二能階給出約 81.9%，比 15 T 的原文多約 18.8 個百分點。原文兩場相差 7.52 個百分點。

## 已執行的數值核對

熱能約 25.85 meV。二能階給出約 81.9%，比 15 T 的原文多約 18.8 個百分點。原文兩場相差 7.52 個百分點。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-051/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-051/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13249866/>) 圖 2 磁阻、圖 3 散射、圖 4 佔據分布及補表 S5。39 meV 是 15 T 下文中討論的最低激發尺度下界。
- [4](<https://doi.org/10.1126/science.1137201>) 延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
- [1](<https://doi.org/10.1038/s41467-026-71665-9>) 引用時查核正式出版版本。
- [6](<https://doi.org/10.6084/m9.figshare.30751175>) 碲磁輸運圖表資料。依文章的資料或程式可用性聲明定位，未執行該外部資料包。

## 參考文獻

[1] Tang N, Li S, Liu Y 等. Phonon-scattering-induced linear magnetoresistance in the quantum limit up to room temperature. 2026. Nature Communications. https://doi.org/10.1038/s41467-026-71665-9
DOI: 10.1038/s41467-026-71665-9
查核範圍：原始研究，出版版本與正文圖表對讀。

[2] Tang N, Li S, Liu Y 等. Phonon-scattering-induced linear magnetoresistance in the quantum limit up to room temperature（公開全文）. 2026. PubMed Central. https://pmc.ncbi.nlm.nih.gov/articles/PMC13249866/
DOI: 未提供
查核範圍：圖 2 磁阻、圖 3 散射、圖 4 佔據分布及補表 S5。39 meV 是 15 T 下文中討論的最低激發尺度下界。

[3] Tang N, Li S, Liu Y 等. 北京大學｜原文署名與機構. 2026. PubMed 作者單位. https://pubmed.ncbi.nlm.nih.gov/41980978/
DOI: 未提供
查核範圍：原文作者列有 International Center for Quantum Materials, School of Physics, Peking University, Beijing, China。此處按共同署名歸類。

[4] K. S. Novoselov, Z. Jiang, Y. Zhang 等. Room-Temperature Quantum Hall Effect in Graphene. 2007. Science. https://doi.org/10.1126/science.1137201
DOI: 10.1126/science.1137201
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。

[5] Nana Shumiya, Md Shafayat Hossain, Jia-Xin Yin 等. Evidence of a room-temperature quantum spin Hall edge state in a higher-order topological insulator. 2022. Nature Materials. https://doi.org/10.1038/s41563-022-01304-3
DOI: 10.1038/s41563-022-01304-3
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。

[6] 原論文所列研究團隊. 碲磁輸運圖表資料. 頁面未標年份. 研究材料. https://doi.org/10.6084/m9.figshare.30751175
DOI: 未提供
查核範圍：依文章的資料或程式可用性聲明定位，未執行該外部資料包。


---

# 冰川末端接湖或入海，如何把對數迴歸讀回流速？

Global-scale variability of glacier velocity and mass loss across terminus environments

學門：X04, E03, M06
機構：蘇黎世聯邦理工學院
關係：原文作者列有 Laboratory of Hydraulics, Hydrology and Glaciology (VAW), ETH Zurich, Zurich, Switzerland。此處按共同署名歸類。
機構 ni2026-022：原文作者列有 Laboratory of Hydraulics, Hydrology and Glaciology (VAW), ETH Zurich, Zurich, Switzerland。此處按共同署名歸類。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13694695/>) [3](<https://pubmed.ncbi.nlm.nih.gov/42919840/>)
狀態：已從公開逐冰川資料重算圖 1，圖 4a 獨立重擬有差距。
查核：2026-12-06

## 研究問題

論文報告接湖快約一成、入海快約四成，兩個百分比可直接相減來比較嗎？

作者在控制氣候、厚度、坡度與海拔等因素後，估計接湖和入海冰川的流速較高。單位面積質量變化另用不同模型。 兩者都以陸地末端為基準。要比較入海與接湖，先在對數尺度相減再取十次方，或將兩個速度比相除。 以 19 區、183,742 筆完整觀測獨立重擬，接湖與入海相對陸地的對數係數為 0.036881、0.163310，對應快 8.86%、45.65%。原文係數為 0.042、0.158。

## 前沿意義

這是調整後的關聯。不同組殘差變異若不相同，幾何平均比和算術平均比會分離。末端類別也可能隨退縮改變。 同一冰川由陸地轉接湖前後的速度變化，與跨冰川條件差異是否一致？

## 先備理論

- 混合效應模型
- 對數轉換
- 條件期望

## 形式系統

```text
R=10ᵇ，百分比=100(R−1)
```

- v 是正流速
- b 是末端類別係數
- u 是群組隨機效應
- X 是控制變數

假設：
- 簡寫模型，殘差條件均值為零
- 底數是十

指數反轉得到條件幾何平均比。

## 核心理論推導

### 1. 建立條件比較

```text
log₁₀v=α+Xβ+u+b類別+ε
```

把陸地末端設為參照，分離固定差異與群組偏移。 [1](<https://doi.org/10.1038/s41467-026-78654-y>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13694695/>)

成立條件：簡寫模型，殘差條件均值為零

### 2. 相減消去背景

```text
ΔE[log₁₀v]=b類別
```

比較相同控制條件與隨機效應下的預測。 [1](<https://doi.org/10.1038/s41467-026-78654-y>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13694695/>)

成立條件：對比點有資料支持

### 3. 回到倍率

```text
R=10ᵇ，百分比=100(R−1)
```

指數反轉得到條件幾何平均比。 [1](<https://doi.org/10.1038/s41467-026-78654-y>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13694695/>)

成立條件：底數是十

### 4. 改換參照

```text
R海對湖=10^(b海−b湖)
```

對數對比的差對應原尺度的商。 [1](<https://doi.org/10.1038/s41467-026-78654-y>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13694695/>)

成立條件：取自同一模型

### 5. 計算對比誤差

```text
Var(b海−b湖)=V海+V湖−2Cov(海,湖)
```

共享陸地參照使兩估計相關，僅憑兩個點估計不能建立區間。 [1](<https://doi.org/10.1038/s41467-026-78654-y>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13694695/>)

成立條件：V 指估計量變異數

### 6. 按區域消去隨機截距

```text
V_g/σ²=I+r11ᵀ，r=τ²/σ²
```

同區觀測共享變異數 τ²。區塊逆矩陣為 I−r11ᵀ/(1+n_g r)，只需每區的欄總和與交叉乘積。 [1](<https://doi.org/10.1038/s41467-026-78654-y>) [6](<https://doi.org/10.5281/zenodo.22712528>) [7](<https://doi.org/10.5281/zenodo.22738485>)

成立條件：各區截距獨立，區內條件殘差等變異。

### 7. 對變異數比做一維搜尋

```text
Q(r)=Σ log(1+n_g r)+log det(XᵀW X)+(n−p)log[RSS_W/(n−p)]
```

W 是去除 σ² 後的逆協方差。固定 r 先解加權最小平方法，再最小化省略常數的負二倍限制對數概似。 [1](<https://doi.org/10.1038/s41467-026-78654-y>) [6](<https://doi.org/10.5281/zenodo.22712528>) [7](<https://doi.org/10.5281/zenodo.22738485>)

成立條件：設計矩陣 X 滿秩，有 p 欄。區域截距和殘差採高斯模型。

## 證據與結果

作者在控制氣候、厚度、坡度與海拔等因素後，估計接湖和入海冰川的流速較高。單位面積質量變化另用不同模型。 [1](<https://doi.org/10.1038/s41467-026-78654-y>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13694695/>)

證據閱讀範圍：full-text
限制：這是調整後的關聯。不同組殘差變異若不相同，幾何平均比和算術平均比會分離。末端類別也可能隨退縮改變。

重算得到接湖快約 10.2%、入海快約 43.9%。改以接湖為基準，入海快約 30.6%。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13694695/>)

證據閱讀範圍：full-text
限制：此處直接換算原文取整係數。下列另列從公開資料重擬的結果。

圖 1 的 216,502 條冰川中，陸地、接湖、入海、冰架末端各有 209,563、3,548、3,222、169 條。四組數量和面積占比均符合正文精度。非陸地末端只佔約 3.2% 的條數，合計約佔 53.8% 面積。 [1](<https://doi.org/10.1038/s41467-026-78654-y>) [6](<https://doi.org/10.5281/zenodo.22712528>) [7](<https://doi.org/10.5281/zenodo.22738485>)

證據閱讀範圍：full-text
限制：以各組淨質量變化除以全球總和，入海和冰架分別是 22.7477% 與 3.8467%。直接取一位小數為 22.7%、3.8%。依作者程式先算到兩位，再以一般四捨五入取一位，得到正文 22.8%、3.9%。這能解釋差異，無法證實最後排版時的取整操作。

以 19 區、183,742 筆完整觀測獨立重擬，接湖與入海相對陸地的對數係數為 0.036881、0.163310，對應快 8.86%、45.65%。原文係數為 0.042、0.158。 [1](<https://doi.org/10.1038/s41467-026-78654-y>) [6](<https://doi.org/10.5281/zenodo.22712528>) [7](<https://doi.org/10.5281/zenodo.22738485>)

證據閱讀範圍：full-text
限制：圖 4a 的流速係數未完全重現。公開 CSV 缺少作者用於排除少於三個像素的 glacier.vel.count 與 glacier.thick.count。其他篩選後有流速的冰川為 188,569 條，原文為 181,603 條。樣本不同，尚無法將差距全部歸因於這兩欄。

重擬的入海對接湖倍率為 1.338，近似 95% 區間為 1.267 至 1.413。 [1](<https://doi.org/10.1038/s41467-026-78654-y>) [6](<https://doi.org/10.5281/zenodo.22712528>) [7](<https://doi.org/10.5281/zenodo.22738485>)

證據閱讀範圍：full-text
限制：這是重擬資料的固定效應 Wald 區間，未納入篩選方式與資料修訂的不確定性。

## 方法

- 按末端類別整理速度並排除冰架組，依原分析製作氣候與形態主成分。
- 以區域隨機截距擬合對數速度，保持陸地為參照。
- 用完整係數協方差計算海對湖的對比，再將區間轉回倍率。

## 未解問題

- 同一冰川由陸地轉接湖前後的速度變化，與跨冰川條件差異是否一致？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13694695/>)
- 若按地區留一驗證及按面積加權，海對湖的排序是否穩定？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13694695/>) [4](<https://doi.org/10.1038/s41586-019-1822-y>)

## 重現研究設計：圖 1 全清冊重算與圖 4a 流速模型比對

輸入：Zenodo 22712528 的逐冰川 CSV，MD5 為 6f68059b95bf4200ebd154d92f9ff98a。模型參照 Zenodo 22738485 的 LMM1a。

1. 執行 python3 check.py 反轉已刊係數，保留原文精度。
2. 執行 Rscript refit.R。先確認清冊識別碼唯一，再檢查四組數量、面積和淨質量變化占比。
3. 依可取得欄位篩選，以 Box–Cox 厚度和坡度組成形態主成分，另用氣溫及對數降水組成氣候主成分。
4. 排除冰架並取完整觀測，以區域隨機截距重擬。比較原文係數、差值和是否在末位精度內。
5. 若已安裝 nlme，程式另用 lme 核對同一樣本。此次兩種求解的固定效應最大絕對差小於 2×10⁻¹⁰。

基線：圖 1 各類占比及補表 4 的兩個對數係數。

診斷：
- 以各組淨質量變化除以全球總和，入海和冰架分別是 22.7477% 與 3.8467%。直接取一位小數為 22.7%、3.8%。依作者程式先算到兩位，再以一般四捨五入取一位，得到正文 22.8%、3.9%。這能解釋差異，無法證實最後排版時的取整操作。
- 同一資料的兩種求解一致，仍需補齊像素遮罩後逐項核對樣本。

交付：
- check.py 的係數換算
- refit.R 的清冊比例、模型對比、區間與論文差值

計算資源：Python 3 與 R。逐筆重擬需公開 CSV，nlme 為可選交叉核對。
範圍：圖 4a 的流速係數未完全重現。公開 CSV 缺少作者用於排除少於三個像素的 glacier.vel.count 與 glacier.thick.count。其他篩選後有流速的冰川為 188,569 條，原文為 181,603 條。樣本不同，尚無法將差距全部歸因於這兩欄。
預期用途：圖 1 的 216,502 條冰川中，陸地、接湖、入海、冰架末端各有 209,563、3,548、3,222、169 條。四組數量和面積占比均符合正文精度。非陸地末端只佔約 3.2% 的條數，合計約佔 53.8% 面積。 以 19 區、183,742 筆完整觀測獨立重擬，接湖與入海相對陸地的對數係數為 0.036881、0.163310，對應快 8.86%、45.65%。原文係數為 0.042、0.158。

## 已執行的數值核對

重算得到接湖快約 10.2%、入海快約 43.9%。改以接湖為基準，入海快約 30.6%。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-052/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-052/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13694695/>) 圖 4a 與補表 4 的流速係數，對照圖 4b 與補表 5 的質量變化單位。兩個結果變數的尺度不同。
- [4](<https://doi.org/10.1038/s41586-019-1822-y>) 延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
- [1](<https://doi.org/10.1038/s41467-026-78654-y>) 引用時查核正式出版版本。
- [6](<https://doi.org/10.5281/zenodo.22712528>) 全球冰川末端、動力與氣候資料，RGI 6.0。已下載 Zenodo 定版，核對檔案 MD5 並查閱內容。
- [7](<https://doi.org/10.5281/zenodo.22738485>) Mallalieu 等的原始 R 分析 v1.0.1。已下載 Zenodo 定版，核對檔案 MD5 並查閱內容。

## 參考文獻

[1] Mallalieu J, Carrivick JL, Huss M 等. Global-scale variability of glacier velocity and mass loss across terminus environments. 2026. Nature Communications. https://doi.org/10.1038/s41467-026-78654-y
DOI: 10.1038/s41467-026-78654-y
查核範圍：原始研究，出版版本與正文圖表對讀。

[2] Mallalieu J, Carrivick JL, Huss M 等. Global-scale variability of glacier velocity and mass loss across terminus environments（公開全文）. 2026. PubMed Central. https://pmc.ncbi.nlm.nih.gov/articles/PMC13694695/
DOI: 未提供
查核範圍：圖 4a 與補表 4 的流速係數，對照圖 4b 與補表 5 的質量變化單位。兩個結果變數的尺度不同。

[3] Mallalieu J, Carrivick JL, Huss M 等. 蘇黎世聯邦理工學院｜原文署名與機構. 2026. PubMed 作者單位. https://pubmed.ncbi.nlm.nih.gov/42919840/
DOI: 未提供
查核範圍：原文作者列有 Laboratory of Hydraulics, Hydrology and Glaciology (VAW), ETH Zurich, Zurich, Switzerland。此處按共同署名歸類。

[4] W. W. Immerzeel, A. F. Lutz, M. Andrade 等. Importance and vulnerability of the world’s water towers. 2019. Nature. https://doi.org/10.1038/s41586-019-1822-y
DOI: 10.1038/s41586-019-1822-y
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。

[5] Sarah C. Fell, Jonathan L. Carrivick, Lee E. Brown. The Multitrophic Effects of Climate Change and Glacier Retreat in Mountain Rivers. 2017. BioScience. https://doi.org/10.1093/biosci/bix107
DOI: 10.1093/biosci/bix107
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。

[6] J. Mallalieu 等. 全球冰川末端、動力與氣候資料，RGI 6.0. 2026. 研究材料. https://doi.org/10.5281/zenodo.22712528
DOI: 未提供
查核範圍：已下載 Zenodo 定版，核對檔案 MD5 並查閱內容。

[7] J. Mallalieu 等. Mallalieu 等的原始 R 分析 v1.0.1. 2026. 研究材料. https://doi.org/10.5281/zenodo.22738485
DOI: 未提供
查核範圍：已下載 Zenodo 定版，核對檔案 MD5 並查閱內容。


---

# 量子點可以循環散射幾百次，連續讀出百次還剩多少自旋？

Coherent control of quantum-dot spins with cyclic optical transitions

學門：X05, P03
機構：劍橋大學
關係：原文作者列有 Cavendish Laboratory, University of Cambridge, Cambridge, United Kingdom。此處按共同署名歸類。
機構 ni2026-027：原文作者列有 Cavendish Laboratory, University of Cambridge, Cambridge, United Kingdom。此處按共同署名歸類。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13444142/>) [3](<https://pubmed.ncbi.nlm.nih.gov/42343074/>)
狀態：查讀公開全文指定段落，已執行局部數值核對。
查核：2026-12-06

## 研究問題

循環度達 471，是否意味能保證連續散射 471 次而不翻轉？

劍橋等團隊以不對稱拉曼耦合操控自旋並補償差分 Stark 位移。GaAs 與 InGaAs 的循環度分別約 471(50)、291(28)。 循環度描述平均尺度。每次都有微小翻轉機率，連續存活率會相乘。光子收集效率又決定實際能讀到多少訊號。

## 前沿意義

計算假定每次散射有相同分支比，忽略暗計數、再泵浦與頻譜漂移。π 脈衝對比、讀出保真度及循環度是三個不同量。 若收集效率與暗計數已知，哪個停止規則可最小化單次判態錯誤？

## 先備理論

- 光學選擇定則
- 幾何分布
- 誤差傳播

## 形式系統

```text
C=E[N]=Σₙ≥₀(1−p)ⁿ=1/p
```

- C 是首次翻轉所需散射次數的平均值，含終止事件
- p 是每次翻轉機率
- Sₙ 是 n 次後仍未翻轉的機率

假設：
- 兩通道競爭
- p>0

用尾端總和計算平均，若只計成功保持的次數則少一。

## 核心理論推導

### 1. 正規化速率

```text
p=γ翻/(γ守+γ翻)
```

以總散射率為分母，得到單次分支機率。 [1](<https://doi.org/10.1038/s41467-026-74590-z>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13444142/>)

成立條件：兩通道競爭

### 2. 計算首次翻轉

```text
P(N=n)=(1−p)ⁿ⁻¹p
```

前 n−1 次保持自旋，第 n 次翻轉。 [1](<https://doi.org/10.1038/s41467-026-74590-z>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13444142/>)

成立條件：獨立同分布

### 3. 反推分支比

```text
C=E[N]=Σₙ≥₀(1−p)ⁿ=1/p
```

用尾端總和計算平均，若只計成功保持的次數則少一。 [1](<https://doi.org/10.1038/s41467-026-74590-z>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13444142/>)

成立條件：p>0

### 4. 傳播讀值誤差

```text
σp≈σC/C²
```

對倒數做一階展開，可與文中百分比誤差核對。 [1](<https://doi.org/10.1038/s41467-026-74590-z>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13444142/>)

成立條件：相對不確定度小

### 5. 累積讀出風險

```text
Sₙ=(1−1/C)ⁿ
```

將 n 次保持機率相乘，在 n 接近 C 時約為 exp(−1)。 [1](<https://doi.org/10.1038/s41467-026-74590-z>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13444142/>)

成立條件：尚未翻轉且沒有重新初始化

## 證據與結果

劍橋等團隊以不對稱拉曼耦合操控自旋並補償差分 Stark 位移。GaAs 與 InGaAs 的循環度分別約 471(50)、291(28)。 [1](<https://doi.org/10.1038/s41467-026-74590-z>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13444142/>)

證據閱讀範圍：full-text
限制：計算假定每次散射有相同分支比，忽略暗計數、再泵浦與頻譜漂移。π 脈衝對比、讀出保真度及循環度是三個不同量。

GaAs 與 InGaAs 的百次未翻轉機率約 0.809 和 0.709，單次分支誤差約 0.023 和 0.033 個百分點。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13444142/>)

證據閱讀範圍：full-text
限制：學院依列出的條件獨立計算。百次存活率是固定分支模型的預測。

## 方法

- 依材料對齊兩組循環度與誤差。
- 從散射分支比計算首次翻轉分布，檢查平均值的計數慣例。
- 將循環讀出與補償差分 Stark 位移後的相干操控分開評估。

## 未解問題

- 若收集效率與暗計數已知，哪個停止規則可最小化單次判態錯誤？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13444142/>)
- 若 p 隨核自旋環境緩慢漂移，存活曲線會如何偏離單一幾何分布？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13444142/>) [4](<https://doi.org/10.1038/nature07127>)

## 重現研究設計：局部核算與敏感度檢查

輸入：圖 1 附近的 C 與誤差，另取 n=100。

1. 對照公開全文。圖 1 的散射分支與循環度、圖 2 的共振位移、圖 3 的相干控制。先分清兩種材料的對應順序。
2. 核對輸入。圖 1 附近的 C 與誤差，另取 n=100。
3. 執行 python3 check.py，逐項對照上述推導。
4. 進一步改變假設。讓 p 在不同脈衝列間隨機變化，對比平均後的尾端。

基線：核對文中翻轉分支約 0.21% 和 0.34%。

診斷：
- 百次存活率是固定分支模型的預測。
- 讓 p 在不同脈衝列間隨機變化，對比平均後的尾端。

交付：
- check.py 與計算輸出
- 延伸實作可記錄各組假設與偏差

計算資源：Python 3 標準函式庫。
範圍：已執行範圍限於程式中列出的數值或教學算例。
預期用途：GaAs 與 InGaAs 的百次未翻轉機率約 0.809 和 0.709，單次分支誤差約 0.023 和 0.033 個百分點。

## 已執行的數值核對

GaAs 與 InGaAs 的百次未翻轉機率約 0.809 和 0.709，單次分支誤差約 0.023 和 0.033 個百分點。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-053/check.py)

## 本機來源材料

材料清單：sources/global-frontier/G10-053/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13444142/>) 圖 1 的散射分支與循環度、圖 2 的共振位移、圖 3 的相干控制。先分清兩種材料的對應順序。
- [4](<https://doi.org/10.1038/nature07127>) 延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
- [1](<https://doi.org/10.1038/s41467-026-74590-z>) 引用時查核正式出版版本。

## 參考文獻

[1] Koong ZX, Haeusler U, Kaspari JM 等. Coherent control of quantum-dot spins with cyclic optical transitions. 2026. Nature Communications. https://doi.org/10.1038/s41467-026-74590-z
DOI: 10.1038/s41467-026-74590-z
查核範圍：原始研究，出版版本與正文圖表對讀。

[2] Koong ZX, Haeusler U, Kaspari JM 等. Coherent control of quantum-dot spins with cyclic optical transitions（公開全文）. 2026. PubMed Central. https://pmc.ncbi.nlm.nih.gov/articles/PMC13444142/
DOI: 未提供
查核範圍：圖 1 的散射分支與循環度、圖 2 的共振位移、圖 3 的相干控制。先分清兩種材料的對應順序。

[3] Koong ZX, Haeusler U, Kaspari JM 等. 劍橋大學｜原文署名與機構. 2026. PubMed 作者單位. https://pubmed.ncbi.nlm.nih.gov/42343074/
DOI: 未提供
查核範圍：原文作者列有 Cavendish Laboratory, University of Cambridge, Cambridge, United Kingdom。此處按共同署名歸類。

[4] H. J. Kimble. The quantum internet. 2008. Nature. https://doi.org/10.1038/nature07127
DOI: 10.1038/nature07127
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。

[5] Stephan Ritter, Christian Nölleke, Carolin Hahn 等. An elementary quantum network of single atoms in optical cavities. 2012. Nature. https://doi.org/10.1038/nature11023
DOI: 10.1038/nature11023
查核範圍：延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。


---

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


---

# TRAPPIST-1 b 的日面亮溫約 500 K，怎樣檢驗它是否有大氣？

From a secondary eclipse to atmospheric constraints on TRAPPIST-1 b

學門：E06, E05, P03, M06
機構：美國 NASA 艾姆斯研究中心與 JWST 觀測團隊
關係：首位作者 Thomas P. Greene 署名美國 NASA 艾姆斯研究中心，領銜 JWST GTO 1177 的 15 μm 觀測。後續兩波段研究由 Elsa Ducrot 等人執行，相位曲線由 Michaël Gillon 等人分析。
機構 ni2026-119：Greene 的作者署名與論文收錄單位均是 NASA Ames Research Center。 [1](<https://doi.org/10.1038/s41586-023-05951-7>) [2](<https://ntrs.nasa.gov/citations/20230004235>)
狀態：已核算 2023 年採用的次食深度，並以 3,238 筆公開光變資料重擬合兩個波段。
查核：2026-12-03

## 研究問題

如何從比恆星微弱千倍的光通量推算行星亮溫？要區分暗色岩面與高空氣膠造成的光譜，還需要哪一類觀測？

行星躲到恆星後方時，望遠鏡少收到一小部分中紅外線。這道次食讓研究者量到系外岩質行星日面朝向地球的輻射。從單一波段延伸到兩個波段，再沿整段軌道追蹤亮度，可以逐步檢驗地表發射、大氣吸收與晝夜輸熱。

## 前沿意義

次食只在日面轉向地球時取樣，讓幾何尺度、波段亮溫和大氣循環同時進入解釋。日後加入新濾鏡與夜面取樣，使早期觀測提出的預測有機會被檢驗。

## 先備理論

- 軌道相位、凌日與次食幾何
- 普朗克輻射定律與光譜通量密度
- 加權最小平方法與共同系統誤差

## 形式系統

```text
yᵢ=b−d qᵢ+εᵢ，Fₚ/F★=d/(b−d)，Fν,ₚ=π(Rₚ/D)²Bν(Tᴮ)
```

- qᵢ 是日面發光圓盤當時被恆星遮住的比例。b 是食外相對通量，d 是模型全食時的降幅。
- Rₚ 是行星半徑，D 是觀測距離，Bν 是每單位頻率的比強度，Tᴮ 是對應到所選波段的亮溫。

假設：
- 這次重擬合採固定圓軌道、中點相位 0.5、梯形食形與點誤差權重。亮溫換算採指定有效波長及均勻黑體圓盤的定義。

光度測量先給兩個光源的相對亮度。需要恆星的絕對定標與行星角面積才能換算亮溫，大氣熱輸運還需要夜面或不同波段的資料。

## 核心理論推導

### 1. 從星加行星的總光得到次食對比

```text
y外=b，y內=b−d ⇒ Fₚ/F★=d/(b−d)
```

當行星在恆星後方，食內留下的光可用來定義恆星亮度。若以食外光作分母會得到 d/b，在千分之一深度下兩者雖接近，定義仍要一致。 [1](<https://doi.org/10.1038/s41586-023-05951-7>) [3](<https://doi.org/10.1038/s41550-024-02428-z>) [8](<https://joss.theoj.org/papers/10.21105/joss.04503>)

成立條件：恆星與探測器基線在觀測窗內已校正且沒有其他同時遮掩。

### 2. 固定食形，從逐點光度估計降幅

```text
d̂=−Σwᵢ(qᵢ−q̄)(yᵢ−ȳ)/Σwᵢ(qᵢ−q̄)²，b̂=ȳ+d̂q̄
```

用 36.06 分鐘總長與 2.889 分鐘進入時長畫出梯形。食外取零、全食取一、進出食線性內插。以誤差倒平方為權重，同時估計食外基線與降幅。 [6](<https://doi.org/10.3847/PSJ/abd022>) [3](<https://doi.org/10.1038/s41550-024-02428-z>) [4](<https://zenodo.org/records/13385020>)

成立條件：取 Agol 的凌日時長近似圓軌道次食，並固定食中心與形狀。資料已由作者移除儀器趨勢，點誤差當作互相獨立。

### 3. 用相同方法重擬合兩個波段

```text
12.8 μm 得 452.40±79.12 ppm，15 μm 得 860.67±91.93 ppm
```

兩個資料檔分別有 1,425、1,813 筆。前者離十次觀測聯合擬合的 452 ppm 只有 0.40 ppm；後者比 775 ppm 高 85.67 ppm。這組差值量出換成固定食形與單一基線後，結果能改變多少。 [6](<https://doi.org/10.3847/PSJ/abd022>) [3](<https://doi.org/10.1038/s41550-024-02428-z>) [4](<https://zenodo.org/records/13385020>)

成立條件：兩個誤差是給定已去趨勢資料與固定幾何下的條件標準誤。兩套分析共用資料，差值不能用獨立樣本檢定解釋。

### 4. 結合同一批影像的兩個分析

```text
δ=(899+823)/2=861 ppm，σδ=√(91²+38²)=98.62 ppm
```

2023 年兩種聯合擬合相差 76 ppm。Greene 團隊以半差 38 ppm 估計方法間散布，與較大的隨機誤差 91 ppm 合成。兩種方法各自用到同五次次食。 [1](<https://doi.org/10.1038/s41586-023-05951-7>) [2](<https://ntrs.nasa.gov/citations/20230004235>)

成立條件：採作者指定的系統誤差模型，未將兩組結果視為獨立觀測而把隨機誤差除以 √2。

### 5. 把光通量反演成波段亮溫

```text
Fν,ₚ=861×10⁻⁶×2.589 mJy=2.2291 μJy；Tᴮ=(hν/k)/ln[1+2hν³Ω/(c²Fν,ₚ)]
```

取 Ω=π(Rₚ/D)²、Rₚ=7.119×10⁶ m、D=12.43 pc、有效波長 14.79 μm，得到 501.31 K。與作者的 503 K 相差 1.69 K。固定幾何只改變通量一個標準差，可得 474.68 至 527.14 K。 [1](<https://doi.org/10.1038/s41586-023-05951-7>) [2](<https://ntrs.nasa.gov/citations/20230004235>) [6](<https://doi.org/10.3847/PSJ/abd022>) [7](<https://exo.mast.stsci.edu/exomast_planet.html?planet=TRAPPIST-1b>)

成立條件：此為每單位頻率的通量，1 μJy=10⁻³² W m⁻² Hz⁻¹；單波長逆算只定義波段亮溫。

### 6. 檢查亮溫與晝夜輸熱之間的物理假設

```text
T日⁴=(2/3)(1−A)T₀⁴，T均⁴=(1−A)T₀⁴/4
```

對無輸熱、局部平衡的朗伯日面，局部 T⁴ 隨照射餘弦 μ 變化，觀測投影再乘 μ，於盤面積分得 2∫₀¹μ²dμ=2/3。若全行星均勻輻射，受光截面與球面面積比給 1/4。跨波段加上相位曲線才能檢查這兩個極限之外的解。 [1](<https://doi.org/10.1038/s41586-023-05951-7>) [3](<https://doi.org/10.1038/s41550-024-02428-z>) [5](<https://doi.org/10.1038/s41550-026-02806-9>)

成立條件：圓軌道、忽略內熱；A 是邦德反照率，T₀=T★√(R★/a)。這是總輻射能量關係，僅在適合的光譜模型下才可與單波段亮溫相比。

## 證據與結果

2023 年五次 15 μm 次食合計採用 861±99 ppm，對應約 2.229 μJy 的日面通量與 503 K 亮溫。獨立重算通量為 2.2291 μJy，以指定幾何常數反演得 501.31 K。 [1](<https://doi.org/10.1038/s41586-023-05951-7>) [2](<https://ntrs.nasa.gov/citations/20230004235>) [6](<https://doi.org/10.3847/PSJ/abd022>) [7](<https://exo.mast.stsci.edu/exomast_planet.html?planet=TRAPPIST-1b>)

證據閱讀範圍：full-text
限制：五次次食觀測同一顆行星的受光面。亮溫是波段內的等效黑體溫度，多種地表或大氣可有相似日面通量。

從 Ducrot 公開的 3,238 點重擬合得到 452.40 與 860.67 ppm。原文十次聯合分析報告 452±86 與 775±90 ppm。2026 年相位觀測又把 15 μm 日面亮溫限制為 490±17 K，夜面未獲顯著偵測，未見顯著峰值偏移。 [3](<https://doi.org/10.1038/s41550-024-02428-z>) [4](<https://zenodo.org/records/13385020>) [5](<https://doi.org/10.1038/s41550-026-02806-9>)

證據閱讀範圍：full-text
限制：較暗的夜面與小偏移不利於高效熱輸運的厚大氣。微薄大氣以及某些需特定高空氣膠分布的模式，仍須其他證據檢驗。

## 方法

- 兩種聯合擬合之間的系統誤差估計
- 校正恆星通量與單色普朗克反演
- 以固定食形對兩份逐點光變資料獨立做加權回歸
- 比較不同相位的大氣熱輸運預測

## 未解問題

- 若用同一批次食逐次留出一次觀測，兩波段對比度對選擇探測器基線、食中心和噪聲共變異的敏感度，哪一項最大？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-023-05951-7>) [3](<https://doi.org/10.1038/s41550-024-02428-z>) [4](<https://zenodo.org/records/13385020>)
- 哪些新增波段的日夜亮度差，最能區分新鮮超鎂鐵質岩面與高空氣膠熱逆溫，而對恆星耀斑和反照率較不敏感？（編輯延伸提案）[3](<https://doi.org/10.1038/s41550-024-02428-z>) [5](<https://doi.org/10.1038/s41550-026-02806-9>)

## 重現研究設計：從 3,238 筆逐點光度及兩套聯合擬合核對次食

輸入：Ducrot 圖 1 的 Fig1a_raw_data.csv 與 Fig1b_raw_data.csv；Greene 的 899、823 與 91 ppm；Agol 的行星幾何量與 STScI 的距離。

1. 下載兩個 CSV 與 check_eclipse.py 到同一資料夾。
2. 執行 python3 check_eclipse.py，先重建 2023 年的誤差預算與通量。
3. 以 14.79 μm、半徑與距離反演亮溫及通量誤差區間。
4. 用固定幾何對每一列產生被遮蔽分率，分別為兩個濾鏡做加權回歸，核對兩個深度及差值。

基線：Greene 2023 採用 861±99 ppm 與 503 K；Ducrot 兩波段正式解分別為 452±86、775±90 ppm。

診斷：
- 核對 CSV 欄位、各自點數、相位範圍和正誤差。
- 同時擬合食外基線，並列本地深度與作者深度的有號殘差。
- 固定幾何下分開傳遞絕對通量誤差，避免把模型差異混為重複曝光的統計誤差。

交付：
- 兩個作者原始發布的 CSV，附授權、網址及 SHA-256。
- 獨立 Python 核算程式，輸出通量、亮溫、兩波段深度與差值。

計算資源：Python 3 標準函式庫，3,238 筆資料，可離線重跑。
範圍：從作者個別管線的聯合結果核算 2023 年的數值。兩條未分箱光變來自後續作者發表的去趨勢分析產品。此處以固定食形重擬合，完整探測器影像校正與兩篇論文的後驗採樣均未重跑。
預期用途：861±98.62 ppm，2.2291 μJy，501.31 K。兩個波段重擬合為 452.40 與 860.67 ppm，距十次次食的聯合解分別為 +0.40 與 +85.67 ppm。

## 已執行的數值核對

重得 861±99 ppm 與 2.2291 μJy。對 3,238 筆去趨勢光度重擬合，12.8 與 15 μm 深度分別為 452.40、860.67 ppm，較十次觀測的聯合解高 0.40、85.67 ppm。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G08-001/check_eclipse.py)

## 本機來源材料

材料清單：sources/global-frontier/G08-001/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://ntrs.nasa.gov/citations/20230004235>) 從接受稿圖 1 及 Adopted Eclipse Depth and Noise 重建兩個管線共用數據時的誤差。
- [6](<https://doi.org/10.3847/PSJ/abd022>) 查食長、進入時長、行星半徑，先畫出固定梯形。
- [4](<https://zenodo.org/records/13385020>) 對兩份未分箱逐點資料各估基線與次食深度。
- [3](<https://doi.org/10.1038/s41550-024-02428-z>) 比對圖 1 與論文十次觀測聯合分析。
- [5](<https://doi.org/10.1038/s41550-026-02806-9>) 讀相位曲線的日面、夜面、峰值偏移，以及仍相容的模型。

## 參考文獻

[1] Thomas P. Greene, Taylor J. Bell, Elsa Ducrot, Achrène Dyrek, Pierre-Olivier Lagage, Jonathan J. Fortney. Thermal emission from the Earth-sized exoplanet TRAPPIST-1 b using JWST. 2023. Nature 618, 39–42. https://doi.org/10.1038/s41586-023-05951-7
DOI: 10.1038/s41586-023-05951-7
查核範圍：對讀 NASA 保存的接受稿與期刊書目，核對五次觀測、兩套聯合擬合、誤差預算、恆星通量及亮溫換算。

[2] NASA Ames Research Center. Thermal Emission from the Earth-sized Exoplanet TRAPPIST-1 b using JWST — NASA Technical Reports Server. 2023. NASA NTRS 20230004235，附接受稿全文. https://ntrs.nasa.gov/citations/20230004235
DOI: 未提供
查核範圍：核對作者隸屬、NASA 中心與期刊。接受稿方法中的 899、823、91、38 ppm 為本站核算輸入。

[3] Elsa Ducrot, Pierre-Olivier Lagage, Michiel Min 等. Combined analysis of the 12.8 and 15 μm JWST/MIRI eclipse observations of TRAPPIST-1 b. 2025. Nature Astronomy 9, 358–369（2024 年 12 月線上發表）. https://doi.org/10.1038/s41550-024-02428-z
DOI: 10.1038/s41550-024-02428-z
查核範圍：核對圖 1、不同資料處理與十次觀測的共同擬合、兩種表面與大氣解釋。

[4] Elsa Ducrot. Products of “Combined analysis of the 12.8 and 15 μm JWST/MIRI eclipse observations of TRAPPIST-1 b”. 2024. Zenodo 13385020，CC BY 4.0. https://zenodo.org/records/13385020
DOI: 10.5281/zenodo.13385020
查核範圍：下載圖 1a、1b 的未分箱光變，逐檔比對 Zenodo MD5，保留作者的 phase、relative_flux 與 err_relative_flux。

[5] Michaël Gillon, Elsa Ducrot, Taylor J. Bell 等. No thick atmosphere around TRAPPIST-1 b and c from JWST thermal phase curves. 2026. Nature Astronomy 10, 674–694. https://doi.org/10.1038/s41550-026-02806-9
DOI: 10.1038/s41550-026-02806-9
查核範圍：核對 15 μm 的日面亮溫、夜面訊號與峰值相位，並讀取大氣模式對熱輸運與氣膠高度的依賴。

[6] Eric Agol, Caroline Dorn, Simon L. Grimm 等. Refining the Transit-timing and Photometric Analysis of TRAPPIST-1: Masses, Radii, Densities, Dynamics, and Ephemerides. 2021. The Planetary Science Journal 2, 1. https://doi.org/10.3847/PSJ/abd022
DOI: 10.3847/PSJ/abd022
查核範圍：取 b 的食總長 36.06 分鐘、進入時長 2.889 分鐘、近似週期及半徑 7.119×10⁶ m，作為獨立食形與立體角計算輸入。

[7] Space Telescope Science Institute. TRAPPIST-1 b — exo.MAST. 頁面未標年份. STScI 系外行星觀測檔案. https://exo.mast.stsci.edu/exomast_planet.html?planet=TRAPPIST-1b
DOI: 未提供
查核範圍：核對系統距離 12.43 pc 與觀測目標。

[8] Taylor J. Bell, Eva-Maria Ahrer, Jonathan Brande 等. Eureka!: An End-to-End Pipeline for JWST Time-Series Observations. 2022. Journal of Open Source Software 7(79), 4503，附公開程式. https://joss.theoj.org/papers/10.21105/joss.04503
DOI: 10.21105/joss.04503
查核範圍：確認上游 MIRI 光度萃取與時序分析流程。本站從作者已去趨勢的光變開始。


---

# 花蓮外海五次測量，怎麼推得地震讓海床抬升約 53 公分？

Complex Rupture of the 2024 Mw 7.3 Hualien Earthquake from Onshore and Seafloor Geodesy and Its Tectonic Implications

學門：E02, M02
機構：中央研究院、國立臺灣大學與日本東北大學
關係：中央研究院地球科學研究所是通訊作者許雅儒以及 Hsin Tung、Yunung Nina Lin、Hsin-Hua Huang、Horng-Yue Chen 的論文署名單位。臺大與日本東北大學的合作者同列原文首頁。
機構 ni2026-232：中央研究院地球科學研究所是通訊作者許雅儒以及 Hsin Tung、Yunung Nina Lin、Hsin-Hua Huang、Horng-Yue Chen 的論文署名單位。 [1](<https://doi.org/10.1785/0220250365>) [5](<https://www.earth.sinica.edu.tw/en/member/detail/61>)
機構 ni2026-158：Yu Wang、Hsin-Hua Huang、J. Bruce H. Shyu 於原文署名國立臺灣大學地質科學系。 [1](<https://doi.org/10.1785/0220250365>)
機構 ni2026-077：Chi-Hsien Tang 於原文署名日本東北大學災害科學國際研究所。 [1](<https://doi.org/10.1785/0220250365>)
狀態：已由原論文圖 6 的五次 GNSS-A 測期獨立擬合三分量。觀測階躍與原文的差值均小於 0.24 cm，另核對模型的震矩總和與 ORY2 殘差。
查核：2026-12-03

## 研究問題

海底長期垂直運動與震時抬升方向相反，如何從五個測期分開估計兩者？加入這個海上測點後，哪些斷層幾何仍難區分？

2024 年花蓮地震後，震央東方約 40 公里的海底測站 ORY2 出現向上的位移。許雅儒等人結合五次海上測量、96 座陸上衛星定位站、兩條衛星雷達軌道與餘震分布，比較單一斷層與共軛斷層。由論文圖 6 獨立數位化三方向的位置和誤差棒，可重建作者報告的位移階躍。

## 前沿意義

臺灣東岸外海缺少連續地面站。當兩個斷層模型對同一測站預測幾乎相同，即使測得顯著位移，辨認深部破裂幾何仍要依靠不同位置、不同方向的變形與餘震深度。

## 先備理論

- GNSS 與海底聲學往返測距
- 分組迴歸、逆變異數加權與參數可識別性
- 彈性半空間位錯、震矩與矩震級

## 形式系統

```text
yᵢ = a + v(tᵢ−t₀) + δHᵢ + εᵢ
```

- yᵢ 為某方向的位置（cm），tᵢ 為測期（年）。Hᵢ 在震前取 0、震後取 1。
- a 是震前趨勢在參考時刻 t₀ 的截距，v 為兩段共用斜率（cm/年），δ 是在同一時刻比較兩條直線的高度差。

假設：
- 五次測量共享參考框架，震前後有共同線性趨勢。圖面重算對每一分量使用測期誤差的逆變異數權重。

時間不重疊的兩組平均同時含有測期差造成的背景運動與地震位移。把兩段投影到同一時刻才得到階躍。

## 核心理論推導

### 1. 從聲波傳播時間定位海床基樁

```text
T ≈ ∫去程 ds/c(x,t) + ∫回程 ds/c(x,t)
```

GNSS 提供船上天線的位置。把天線與水下換能器的相對位置、基樁的回應時間和水中聲速納入測距模型，從不同方位重複測量，可解海床基樁陣列的位置。 [1](<https://doi.org/10.1785/0220250365>) [3](<https://doi.org/10.1029/2022GL098218>)

成立條件：船移動使收發時的位置略有差別。聲速若隨深度或方位改變，固定聲速乘上半程時間只給近似距離。

### 2. 把五個測期的背景速度與階躍拆開

```text
yᵢ = a + v(tᵢ−t₀) + δHᵢ + εᵢ
```

圖 6 震前三次與震後兩次測量之間隔著地震。若把兩段的截距分開、斜率設成一個共同參數，就可利用每一組內的時間差估算背景速度。 [1](<https://doi.org/10.1785/0220250365>) [2](<https://meetingorganizer.copernicus.org/EGU26/EGU26-2883.html>)

成立條件：2022–2024 年內的運動可用線性背景和一次瞬時位移近似。觀測空窗內的其他暫態形變會混入估計的階躍。

### 3. 先以組內時間起伏估速度，再由截距差求階躍

```text
v̂ = Σᵢwᵢ(tᵢ−t̄g)(yᵢ−ȳg) / Σᵢwᵢ(tᵢ−t̄g)²，δ̂ = (ȳ後−ȳ前) − v̂(t̄後−t̄前)
```

由最小化 Σᵢwᵢ(yᵢ−ag−vtᵢ)² 的組別截距條件得 âg = ȳg−vt̄g。代回目標式，斜率只依賴各組內的離均差，兩截距相減即為階躍。 [1](<https://doi.org/10.1785/0220250365>)

成立條件：g 為震前或震後，橫線表示該組加權平均。圖面重算採 wᵢ = 1/σᵢ²，測期相關誤差未建模。

### 4. 量化忽略背景運動所造成的差異

```text
Δȳ等權 = +0.631 cm，δ̂等權 = +50.660 cm，δ̂加權 = +52.663 cm
```

垂直分量的兩組算術平均高度近乎相等。但在這段短時間序列內，圖面加權擬合的共同趨勢為每年 −31.127 cm，與震時抬升相抵。即使不改變權重，加入時間項已使估計從 0.63 變為 50.66 cm。 [1](<https://doi.org/10.1785/0220250365>) [2](<https://meetingorganizer.copernicus.org/EGU26/EGU26-2883.html>)

成立條件：這個斜率屬於五個有限測期及所用參考框架，不能外推為臺灣東岸長期沉降率。

### 5. 用彈性位錯模型比較不同傾向的斷層

```text
d ≈ G(θ)m，J(m|θ) = ‖W(d−Gm)‖² + λ²‖Lm‖²
```

對固定的幾何 θ，矩陣 G 將每一小塊的滑移 m 映至各站的位移。把模型位移投影到衛星視線即可併入雷達資料。以 L 抑制相鄰小塊的不合理跳動，再比較候選幾何的殘差空間分布。 [1](<https://doi.org/10.1785/0220250365>) [4](<https://doi.org/10.1785/BSSA0750041135>)

成立條件：論文每個斷層面分 30 塊，限制滑移角 45°–135°、頂邊以外的邊界滑移為零。聯合反演設定 ORY2 不確定度乘 0.1 以調整影響力，原測站報告的測量誤差仍是 13.5 cm（垂直）。

### 6. 檢查一座海底站可辨識哪些模型差異

```text
|u共軛−u西傾| = |33.95−33.84| = 0.11 cm
```

作者三種模型給 ORY2 的抬升為東傾 15.21、西傾 33.84、共軛 33.95 cm。後兩種在此點的差距比垂直測量誤差 13.5 cm 小得多。辨別其幾何要再看陸地、衛星視線殘差和餘震分布。 [1](<https://doi.org/10.1785/0220250365>)

成立條件：ORY2 也是模型輸入。單站殘差和 13.5 cm 的比較只說明解析尺度，無法代替模型選擇檢定或留站預測。

### 7. 從兩面斷層的震矩求全事件矩震級

```text
M₀ = 5.80×10¹⁹ + 6.47×10¹⁹ = 1.227×10²⁰ N·m，Mw = (log₁₀ M₀ − 9.1)/1.5 = 7.326
```

滑移量乘上斷層面積和剪切模數給出每一小塊的純量震矩。面積積分後將兩個斷層的純量震矩加總，再轉成對數尺度，核對出原文的 Mw 7.33。 [1](<https://doi.org/10.1785/0220250365>)

成立條件：依原文採剪切模數 30 GPa，並採其兩斷層純量震矩合計的慣例。

## 證據與結果

由圖 6 五測期的圓點和誤差棒重算，東向 +9.054、北向 −12.284、向上 +52.663 cm。論文報東向 +9.1 ± 12.1、北向 −12.3 ± 11.4、向上 +52.9 ± 13.5 cm。 [1](<https://doi.org/10.1785/0220250365>) [2](<https://meetingorganizer.copernicus.org/EGU26/EGU26-2883.html>)

證據閱讀範圍：full-text
限制：數位化與作者報告的三個點估計最大差 0.237 cm。± 為作者報告的不確定度，這次圖面重算沒有估測期之間的協方差。

作者偏好的共軛模型含一條東傾 70° 的縱谷斷層與一條西傾 35° 的外海斷層。聯合模型的 GNSS、衛星視線平均殘差為 1.31、2.31 cm。在 ORY2 的預測抬升仍比觀測低 18.95 cm。 [1](<https://doi.org/10.1785/0220250365>) [4](<https://doi.org/10.1785/BSSA0750041135>)

證據閱讀範圍：full-text
限制：幾何受餘震與地質約束，滑移量分布受斷層頂部深度、平滑條件及測點權重影響。只比較一站的垂直位移，西傾與共軛模型幾乎等價。

## 方法

- GNSS 船位與海床基樁的聲學往返測距
- 同斜率、分截距的加權最小平方估計
- 在候選斷層面上以平滑約束聯合反演陸地、海床及雷達視線位移

## 未解問題

- 若在模型預測位移相差最大的海域增加測站，並在反演中保留一站作盲測，哪一種配置最能區分單一西傾與共軛斷層？（編輯延伸提案）[1](<https://doi.org/10.1785/0220250365>) [4](<https://doi.org/10.1785/BSSA0750041135>)
- 若震後頭幾週有緩慢滑移，五個離散測期能把它和瞬時階躍分開到什麼程度？新增哪個時段的海上觀測最能降低兩個參數的相關？（編輯延伸提案）[1](<https://doi.org/10.1785/0220250365>) [3](<https://doi.org/10.1029/2022GL098218>)

## 重現研究設計：從原圖五個測期重建花蓮地震的海床三分量階躍

輸入：原版圖 6 JPEG、圖中位置與誤差棒半長的像素 CSV，以及 Python 3 標準庫程式 check_ory2.py。

1. 在附件原圖對照黑色圓點和誤差棒。CSV 原點在左上，位置欄為圓心，誤差欄為垂直棒的半長。
2. 由座標軸格線換算測期與公分，把五筆分為震前三筆與震後兩筆。
3. 在附件目錄執行 python3 check_ory2.py。程式在每組內做加權中心化，再由共同斜率還原兩截距之差。
4. 比較直接取算術平均、加入趨勢的等權擬合及按圖面誤差加權擬合。再核對原文三個模型的垂直殘差及共軛斷層的震矩總和。

基線：論文圖 6 報東 +9.1、北 −12.3、上 +52.9 cm。全事件的純量震矩約 1.23×10²⁰ N·m，Mw 7.33。

診斷：
- 各分量的圖面階躍與發表值允差 0.5 cm，用以涵蓋像素讀取精度。作者的科學不確定度另列。
- 同時列印不處理趨勢及等權處理的結果，核對分量正負方向、時序與圖面權重的影響。

交付：
- 具授權與來源的原圖及可讀取像素座標表。
- 獨立的加權最小平方、震矩及模型殘差核算程式。

計算資源：已執行離線 Python 3 標準庫程式。
範圍：從作者公開圖上的航次位置與誤差棒重新擬合三個點估計。原始聲波脈衝、船位、誤差協方差與全區斷層滑移反演位於此核算之前或之外。
預期用途：加權階躍東 +9.054、北 −12.284、上 +52.663 cm。兩面斷層合計 Mw 7.3259。

## 已執行的數值核對

重擬合原圖五次測期，三分量階躍分別為東 +9.054、北 −12.284、上 +52.663 cm。程式另核對共軛斷層的總震矩。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G08-002/check_ory2.py)

## 本機來源材料

材料清單：sources/global-frontier/G08-002/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [3](<https://doi.org/10.1029/2022GL098218>) 從船隻位置、聲速與基樁陣列讀起，區分單次往返時間和一整次觀測航次的位置解。
- [1](<https://doi.org/10.1785/0220250365>) 沿圖 6 的東、北、垂直三欄追蹤五次測期，再讀第 8–9 頁單一東傾、西傾與共軛模型的預測。
- [4](<https://doi.org/10.1785/BSSA0750041135>) 比較點源與有限矩形斷層的前向解，思考臺灣東岸地質複雜度如何限制均勻半空間近似。

## 參考文獻

[1] Ya-Ju Hsu, Yu Wang, Hsin Tung, Yunung Nina Lin, Chi-Hsien Tang, Hsin-Hua Huang, Horng-Yue Chen, J. Bruce H. Shyu. Complex Rupture of the 2024 Mw 7.3 Hualien Earthquake from Onshore and Seafloor Geodesy and Its Tectonic Implications. 2026. Seismological Research Letters 原始論文，2026 年 7 月 2 日線上發表. https://doi.org/10.1785/0220250365
DOI: 10.1785/0220250365
查核範圍：閱讀論文全文，核對首頁署名、第 6–9 頁的海底測期、圖 6、權重設定、模型殘差與震矩。

[2] Ya-Ju Hsu, Hsin Tung, Chi-Hsien Tang, Horng-Yue Chen, Ryoya Ikuta, Motoyuki Kido. Seafloor deformation in Taiwan revealed by GNSS-acoustic measurements. 2026. EGU 2026 作者會議摘要 EGU26-2883. https://meetingorganizer.copernicus.org/EGU26/EGU26-2883.html
DOI: 10.5194/egusphere-egu26-2883
查核範圍：查核相同團隊在會議報告的 ORY2 位置、三分量位移與不確定度，與期刊原文相符。

[3] Horng-Yue Chen, Ya-Ju Hsu, Ryoya Ikuta, Hsin Tung, Chi-Hsien Tang, Chin-Shang Ku, Hsuan-Han Su, Pei-Ru Jian, Masataka Ando, Toshiaki Tsujii. Strain Partitioning in the Southern Ryukyu Margin Revealed by Seafloor Geodetic and Seismological Observations. 2022. Geophysical Research Letters 49，e2022GL098218. https://doi.org/10.1029/2022GL098218
DOI: 10.1029/2022GL098218
查核範圍：作者 2026 年論文所引 GNSS-A 前作，核對船上衛星定位結合海底基樁聲學測距的方法。

[4] Yoshimitsu Okada. Surface deformation due to shear and tensile faults in a half-space. 1985. Bulletin of the Seismological Society of America 75，1135–1154. https://doi.org/10.1785/BSSA0750041135
DOI: 10.1785/BSSA0750041135
查核範圍：查核均勻彈性半空間中點源及矩形斷層的地表位移解析解，作為 2026 年論文的前向模型依據。

[5] Institute of Earth Sciences, Academia Sinica. Hsu, Ya-Ju | Institute of Earth Sciences, Academia Sinica. 頁面未標年份. 中央研究院地球科學研究所許雅儒研究員資料. https://www.earth.sinica.edu.tw/en/member/detail/61
DOI: 未提供
查核範圍：核對研究員署名、所屬單位與地震週期形變、測地學研究方向。


---

# 導電快近四倍，為什麼全固態鈉電池反而衰退得更快？

Bulk conduction and capacity retention in amorphous sodium oxychloride electrolytes

學門：C05, C03, P07
機構：加拿大西安大略大學（Western University）與勞倫斯柏克萊國家實驗室
關係：西安大略大學的 Xiaoting Lin 設計並執行實驗，Xueliang Sun 督導研究。勞倫斯柏克萊國家實驗室 Advanced Light Source 的 Feipeng Yang、Jinghua Guo 參與同步輻射量測及分析。
機構 ni2026-410：通訊作者 Xueliang Sun 與第一作者 Xiaoting Lin 署名該校機械與材料工程系，校方亦收錄本文。 [1](<https://doi.org/10.1038/s41563-024-02011-x>) [4](<https://www.eng.uwo.ca/mies/Publications/2025/index.html>)
機構 ni2026-093：研究使用 Advanced Light Source 取得鈉與氧 K 邊吸收光譜，作者 Yang 與 Guo 署名該設施。 [1](<https://doi.org/10.1038/s41563-024-02011-x>) [5](<https://als.lbl.gov/beamlines/8-0-1/>)
狀態：已讀取作者圖 1b、1g、3g 的公開工作表並重算導電率比、活化能與 700 圈容量保持率。
查核：2026-12-03

## 研究問題

如何從同一研究分別估計鈉離子穿過電解質的難易、工作電池每圈的電荷收支，以及經多圈後還能放出多少電量？

三種非晶氯氧化物在室溫都能傳導鈉離子。含鉭材料導電最快，含鉿材料組成的電池卻展現較好的循環表現。沿著阻抗、溫度序列及逐圈容量，可以定位材料尺度上的證據何時需要電極界面的資訊補足。

## 前沿意義

非晶結構缺少可直接讀取的週期晶格。結合局部結構光譜、原子模擬與整顆電池測試，才能檢驗一種材料能否同時提供低阻力的離子通道與長時間穩定的接觸面。

## 先備理論

- 複阻抗、電導率與幾何歸一化
- 熱活化輸運與自然對數回歸
- 恆電流比容量、庫侖效率與容量保持率

## 形式系統

```text
σ=L/(RA)，ln(σT)=ln σ₀−Eₐ/(kᴮT)，rₙ=Q放,n/Q放,1
```

- L 為電解質厚度，A 為截面積，R 為穿過電解質的等效電阻。
- T 以 K 表示，Eₐ 的單位為 eV，kᴮ=8.617333262145×10⁻⁵ eV/K。
- Q放,n 為第 n 圈每克活性正極的放電容量，rₙ 無因次。

假設：
- 在所選溫區採單一有效活化能。跨材料比較體相電導率時須先校正厚度與面積。

電導率描述電解質內的傳輸，容量還取決於接觸面、可逆反應與充放電電壓上下限。

## 核心理論推導

### 1. 把阻抗換回材料參數

```text
R=L/(σA)，ΔV體相=IL/(σA)
```

相同電流通過相同幾何的均勻電解質，體相電壓損耗與電導率成反比。阻擋電極的低頻極化也會產生阻抗，故應先分清作者指派給電解質的有效電阻。 [1](<https://doi.org/10.1038/s41563-024-02011-x>) [2](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41563-024-02011-x/MediaObjects/41563_2024_2011_MOESM3_ESM.xlsx>)

成立條件：單一等效傳輸厚度，截面積與電流密度可定義。圖表工作簿給出已處理的電導率。

### 2. 比較室溫下的三種陽離子骨架

```text
σTa/σHf=2.049142091/0.521341=3.93052
```

圖 1g 的工作表單位為 S/cm。換成 mS/cm 後，含鋯、含鉿、含鉭分別為 0.42463、0.52134、2.04914。同樣尺寸下，含鉭材料的體相電阻約是含鉿的四分之一。 [2](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41563-024-02011-x/MediaObjects/41563_2024_2011_MOESM3_ESM.xlsx>) [1](<https://doi.org/10.1038/s41563-024-02011-x>)

成立條件：使用作者所列 25 °C 壓片結果，只改變單位。

### 3. 從遷移與熱擴散得到迴歸的縱軸

```text
σ≈nq²D/(kᴮT)，D=D₀ exp[−Eₐ/(kᴮT)]
```

在有效載子數與擴散前因子近似固定時，把兩式相乘整理為 σT=σ₀ exp[−Eₐ/(kᴮT)]。這說明為什麼作者的方法使用 ln(σT)；遷移相依性與載子濃度變化都會改變表觀斜率。 [1](<https://doi.org/10.1038/s41563-024-02011-x>) [2](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41563-024-02011-x/MediaObjects/41563_2024_2011_MOESM3_ESM.xlsx>)

成立條件：將集體相關效應及其溫度依賴吸收到有效前因子的近似內。

### 4. 用十個溫度點重算表觀能障

```text
x=1000/T，y=ln(σT)，Eₐ=−1000 kᴮ Cov(x,y)/Var(x)
```

擷取圖 1b A、D 欄內 10 個量測點，約為 258 至 348 K，排除另列的擬合線。等權直線回歸得 0.36711 eV，比作者所述 0.36 eV 高 0.00711 eV；若改擬 ln σ，會降至 0.34138 eV。 [2](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41563-024-02011-x/MediaObjects/41563_2024_2011_MOESM3_ESM.xlsx>) [1](<https://doi.org/10.1038/s41563-024-02011-x>)

成立條件：自然對數，電導率以 S/cm、T 以 K 代入。作者擬合的完整權重與原始阻抗點未重建。

### 5. 把每圈效率與跨圈保持率放進兩個比值

```text
ηₙ=Q放,n/Q充,n；r₇₀₀=Q放,700/Q放,1
```

圖 3g 共有 700 筆，首圈放出 111.7 mAh/g，末圈放出 87.3 mAh/g，因此保持率為 78.1558%。逐圈庫侖效率欄的算術平均則有 99.9639%。兩者分母不同，即使後期充放電容量一起減少，每一圈的效率仍可接近一。 [3](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41563-024-02011-x/MediaObjects/41563_2024_2011_MOESM5_ESM.xlsx>) [1](<https://doi.org/10.1038/s41563-024-02011-x>)

成立條件：同一顆室溫含鉿電解質電池，0.2 C；作者定義 1 C = 120 mA/g。分子分母均取相同正極活性物質質量歸一化。

### 6. 辨識受限於電極界面的工作區域

```text
V放≈V平衡−I(R體相+R界面)−η傳質
```

較低的體相電阻只縮小串聯損耗的一項。在給定電壓截止點下，副反應、界面阻抗增加或活性物質失聯，都可能使較早到達截止電壓。作者還用同步輻射光譜與結構模擬分析局部氧配位。 [1](<https://doi.org/10.1038/s41563-024-02011-x>) [3](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41563-024-02011-x/MediaObjects/41563_2024_2011_MOESM5_ESM.xlsx>) [5](<https://als.lbl.gov/beamlines/8-0-1/>)

成立條件：電壓式為對各種損耗的分解。要分開估計每一項，仍需獨立的界面或電極觀測。

## 證據與結果

含鉭 NTOC 的室溫電導率是含鉿 NHOC 的 3.93052 倍。作者報告以含鉿材料組成的電池在第 700 圈仍有 78% 放電容量，本次從首末圈得到 78.1558%。 [1](<https://doi.org/10.1038/s41563-024-02011-x>) [2](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41563-024-02011-x/MediaObjects/41563_2024_2011_MOESM3_ESM.xlsx>) [3](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41563-024-02011-x/MediaObjects/41563_2024_2011_MOESM5_ESM.xlsx>)

證據閱讀範圍：full-text
限制：電導率取自獨立壓片。700 圈資料僅對應含鉿電池的室溫 0.2 C 測試。

含鉿樣本按作者方法式做無權重回歸，十個溫度點得表觀活化能 0.36711 eV。若忽略縱軸的 T，結果為 0.34138 eV。 [1](<https://doi.org/10.1038/s41563-024-02011-x>) [2](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41563-024-02011-x/MediaObjects/41563_2024_2011_MOESM3_ESM.xlsx>)

證據閱讀範圍：full-text
限制：兩次回歸共用相同資料。與正文 0.36 eV 的差異保留，斜率也不能單獨指定某一次微觀跳躍的能障。

原文將橋氧連接金屬多面體、非橋氧與較開放結構的關聯，列為促進傳輸的可能途徑。作者並報告含鉭電池在 0.2 C 下至第 400 圈容量僅剩 43%。 [1](<https://doi.org/10.1038/s41563-024-02011-x>) [5](<https://als.lbl.gov/beamlines/8-0-1/>)

證據閱讀範圍：full-text
限制：含鉭循環百分比取自正文對補充圖 33 的解釋，此次未重算。不同循環數與電壓窗需要分列，無法由三個室溫電導率定量分攤容量衰退原因。

## 方法

- 以官方圖表工作簿的 SHA-256 固定數據版本，讀取圖 1b 量測欄，避開已擬合的曲線欄。
- 由圖 1g 的三筆室溫導電率做單位換算與比值，再以兩種縱軸做回歸比較。
- 核對圖 3g 的圈數連續性、首末圈放電容量，以及全部 700 筆已列庫侖效率的算術平均。

## 未解問題

- 若把三種材料做成相同厚度、相同面密度的電池，再於相同荷電狀態追蹤阻抗，體相與界面的電阻演化各能解釋多少截止容量損失？（編輯延伸提案）[1](<https://doi.org/10.1038/s41563-024-02011-x>) [2](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41563-024-02011-x/MediaObjects/41563_2024_2011_MOESM3_ESM.xlsx>) [3](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41563-024-02011-x/MediaObjects/41563_2024_2011_MOESM5_ESM.xlsx>)
- 控制壓片密度及 NaCl 雜相比例後，能否用 Na 核磁共振的獨立擴散時間尺度與溫度依賴，辨識橋氧附近的局部躍遷是否主導長程輸運？（編輯延伸提案）[1](<https://doi.org/10.1038/s41563-024-02011-x>) [2](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41563-024-02011-x/MediaObjects/41563_2024_2011_MOESM3_ESM.xlsx>) [5](<https://als.lbl.gov/beamlines/8-0-1/>)

## 重現研究設計：從兩份圖表工作簿比較電導、活化能與保持率

輸入：Lin 等的 Source Data Fig. 1、Source Data Fig. 3。本站附上可離線使用的傳輸與循環數值摘要。

1. 將 check_sodium.py、transport_summary.json、cycle_summary.json 放在同一資料夾。
2. 執行 python3 check_sodium.py，分別檢查室溫比值、兩種迴歸及跨圈保持率。
3. 若要從作者表格重跑，下載本題兩個數據來源，執行 python3 check_sodium.py --workbooks 圖一.xlsx 圖三.xlsx。
4. 程式先驗兩份原表雜湊，再讀取 Figure 1b、1g、3g，逐項比對摘要並輸出結果。

基線：圖 1g、圖 3g 及正文報告之 NHOC 0.52 mS/cm、NTOC 2.0 mS/cm、含鉿電池 700 圈後保有 78%。

診斷：
- 要求 10 個不同溫度，避免把作者的擬合線當作額外觀測。
- 讀原表時核對圈數 1 至 700 完整連續，效率欄單位為百分數。

交付：
- 可離線執行的 Python 與兩份獨立計算摘要
- 與原文保持率及表觀活化能的比較數值

計算資源：僅需 Python 3 標準函式庫。
範圍：重算兩個工作表檔內的指定數值。輸入從已求得的電導率與循環容量起算，未重新擬合原始阻抗頻譜或執行原子動力學。
預期用途：室溫含鉭／含鉿比 3.93052，含鉿 700 圈保持率 78.1558%，ln(σT) 回歸得 0.36711 eV。

## 已執行的數值核對

已以原工作簿及離線摘要各執行一次。室溫含鉭／含鉿電導率比 3.93052，含鉿材料 10 個溫度點重擬 0.36711 eV（原文 0.36 eV），含鉿電池 700 圈剩 78.1558%。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G08-003/check_sodium.py)

## 本機來源材料

材料清單：sources/global-frontier/G08-003/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41563-024-02011-x>) 先比對正文明列的三種材料與各自電池測試條件。
- [2](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41563-024-02011-x/MediaObjects/41563_2024_2011_MOESM3_ESM.xlsx>) 讀圖 1b 的 A、D 欄及圖 1g，辨識量測與擬合的差異。
- [3](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41563-024-02011-x/MediaObjects/41563_2024_2011_MOESM5_ESM.xlsx>) 按圈號讀圖 3g，分別找出保持率和效率的分母。

## 參考文獻

[1] Xiaoting Lin, Shumin Zhang, Menghao Yang, Biwei Xiao, Yang Zhao, Jing Luo, Jiamin Fu, Changhong Wang, Xiaona Li, Weihan Li, Feipeng Yang, Hui Duan, Jianwen Liang, Bolin Fu, Hamidreza Abdolvand, Jinghua Guo, Graham King, Xueliang Sun. A family of dual-anion-based sodium superionic conductors for all-solid-state sodium-ion batteries. 2025. Nature Materials 24, 83–91（2025 年卷期，2024-10-01 線上發表）. https://doi.org/10.1038/s41563-024-02011-x
DOI: 10.1038/s41563-024-02011-x
查核範圍：核對圖 1–3、導電率及同步輻射方法、作者分工、不同電解質的材料與電池結果。

[2] Xiaoting Lin, Shumin Zhang, Menghao Yang, Biwei Xiao, Yang Zhao, Jing Luo, Jiamin Fu, Changhong Wang, Xiaona Li, Weihan Li, Feipeng Yang, Hui Duan, Jianwen Liang, Bolin Fu, Hamidreza Abdolvand, Jinghua Guo, Graham King, Xueliang Sun. Source Data Fig. 1 — synthesis and conductivity. 2024. 作者隨論文公開之原始繪圖工作簿. https://static-content.springer.com/esm/art%3A10.1038%2Fs41563-024-02011-x/MediaObjects/41563_2024_2011_MOESM3_ESM.xlsx
DOI: 未提供
查核範圍：直接讀取 Figure 1b 的溫度、x=1.0 的電導率以及 Figure 1g 的三種室溫數據；檢查擬合欄與量測欄。

[3] Xiaoting Lin, Shumin Zhang, Menghao Yang, Biwei Xiao, Yang Zhao, Jing Luo, Jiamin Fu, Changhong Wang, Xiaona Li, Weihan Li, Feipeng Yang, Hui Duan, Jianwen Liang, Bolin Fu, Hamidreza Abdolvand, Jinghua Guo, Graham King, Xueliang Sun. Source Data Fig. 3 — cell electrochemistry. 2024. 作者隨論文公開之原始繪圖工作簿. https://static-content.springer.com/esm/art%3A10.1038%2Fs41563-024-02011-x/MediaObjects/41563_2024_2011_MOESM5_ESM.xlsx
DOI: 未提供
查核範圍：讀取 Figure 3g 全部 700 筆圈號、充放電比容量與已列效率。

[4] Western University. Western University — 2025 publications. 2025. 西安大略大學工程學院著作目錄. https://www.eng.uwo.ca/mies/Publications/2025/index.html
DOI: 未提供
查核範圍：核對研究題名、團隊與發表卷期。

[5] Lawrence Berkeley National Laboratory, Advanced Light Source. Advanced Light Source — Beamline 8.0.1. 頁面未標年份. 勞倫斯柏克萊國家實驗室官方光束線資料. https://als.lbl.gov/beamlines/8-0-1/
DOI: 未提供
查核範圍：核對軟 X 光吸收光譜設施與 Jinghua Guo 的光束線關係。論文方法另列本研究使用的兩條線站。


---

# 同樣四十顆鄰球、同樣多的接觸邊，如何證明四種五維排列彼此不同？

Antipodal pairs and orthogonal symmetries in four five-dimensional kissing configurations

學門：M04, M02, M08
機構：麻省理工學院數學系與微軟新英格蘭研究院
關係：期刊列兩位作者 Henry Cohn、Isaac Rajagopal 均隸屬 MIT 數學系，Cohn 亦列 Microsoft Research New England。作者在 MIT 典藏公開座標與驗證程式。
機構 ni2026-019：期刊作者隸屬與 MIT 典藏的作者名單交叉核對。 [1](<https://doi.org/10.1007/s00454-026-00841-x>) [3](<https://hdl.handle.net/1721.1/157699>)
狀態：已從作者規則重建四組座標，與 MIT 原檔逐組比對，獨立重算完整內積分布及四個對稱群的階。
查核：2026-12-03

## 研究問題

五維空間中，鄰球數與鄰球之間的接觸總數相同，怎樣找到剛好足以區分這四個球面碼的幾何量？

同樣能圍住一顆球的排列，幾何形狀可以不同。Cohn 與 Rajagopal 將既有排列沿斜切面分層，替換整層而保留最小夾角，得到第四種 40 點構形。只要數出穿過球心的點對，就能證明它和另三種都不全等。

## 前沿意義

極值幾何同時關心「最多容納多少」與「哪些排列能容納這麼多」。構造能推翻關於排列種類的猜想，即使已知的可達點數絲毫未變。

## 先備理論

- 歐氏內積、正交映射與超平面反射
- 球面碼、根系及夾角限制
- 有限群作用、軌道與點對不變量

## 形式系統

```text
‖u‖=‖v‖=1；‖u−v‖²=2−2⟨u,v⟩；⟨u,v⟩≤1/2
```

- u、v 是兩顆外球中心相對中央球心的單位方向。
- 原文座標 x 的長度是 √2，u=x/√2。實作儲存整數 X=10x，故 ⟨u,v⟩=X·Y/200。

假設：
- 所有球半徑同為 1，外球均與中央球相切，外球間內部互不重疊。

外球中心是 2u、2v，距離至少 2 等價於方向夾角至少 60°。內積等於 1/2 的點對對應兩顆外球也彼此接觸。

## 核心理論推導

### 1. 以根系給出第一個 40 點構形

```text
|D₅ 的根|=4×C(5,2)=40
```

從五軸選兩個位置放入 ±1，其餘為零，使平方範數固定為 2。不同向量的內積最多是 1。除以 √2 後，最小夾角至少為 60°。 [1](<https://doi.org/10.1007/s00454-026-00841-x>) [2](<https://arxiv.org/html/2412.00937v3>)

成立條件：同一支向量只算一次，兩個非零位置各有兩種符號。

### 2. 替換頂層的八個點

```text
x₅=1 的新層為 (±1/2,±1/2,±1/2,±1/2,1)
```

前四個座標只取負號數為奇數的八組。保留第五座標為 0、−1 的兩層即可形成 L₅。新點的平方範數仍是 2，跨新舊兩層的角距要另外檢查。 [1](<https://doi.org/10.1007/s00454-026-00841-x>) [2](<https://arxiv.org/html/2412.00937v3>)

成立條件：使用作者選定的奇負號與頂層方向。任意更換八點並無同樣保證。

### 3. 沿斜超平面反射另一層

```text
H(x)=x−(2s/5)(1,1,1,1,1)，s=Σxᵢ
```

D₅ 與 L₅ 依 s 分成 10、20、10 點。把 s=+2 的整層移除，換上 s=−2 層的鏡像，各座標加 4/5，分別得到 Q₅、R₅。反射是等距映射，因此新層內距離直接保留。 [1](<https://doi.org/10.1007/s00454-026-00841-x>) [2](<https://arxiv.org/html/2412.00937v3>) [4](<https://dspace.mit.edu/bitstreams/f16936c7-70cb-46cf-8767-647495a01c15/download>)

成立條件：只有一層被替換，所以新層與保留各層間的距離仍需驗算。

### 4. 用整數列舉所有跨層與同層點對

```text
X·X=200，max(X·Y)=100，C(40,2)=780
```

各座標乘十後全為整數。對每一組的 780 對取內積，最大值恰為 100，恰好取到 100 的有 240 對。每組都通過外球互不重疊的檢查。 [1](<https://doi.org/10.1007/s00454-026-00841-x>) [4](<https://dspace.mit.edu/bitstreams/f16936c7-70cb-46cf-8767-647495a01c15/download>) [3](<https://hdl.handle.net/1721.1/157699>)

成立條件：只遍歷不同點的無序對，不把 x=y 的對角線列入最大值。

### 5. 用穿過中心的點對辨認構形

```text
X·Y=−200 ⇔ X=−Y
```

全等變換須對應中央球，對方向向量便是正交映射，必然保留對蹠關係。D₅、L₅、Q₅、R₅ 的無序對蹠對數依序為 20、12、10、6，彼此不同。 [1](<https://doi.org/10.1007/s00454-026-00841-x>) [2](<https://arxiv.org/html/2412.00937v3>) [4](<https://dspace.mit.edu/bitstreams/f16936c7-70cb-46cf-8767-647495a01c15/download>)

成立條件：數的是點對。R₅ 有 12 個點有對蹠點，組成 6 對。

### 6. 從可行的基底像計算全部對稱

```text
OᵀO=I；⟨Obᵢ,Obⱼ⟩=⟨bᵢ,bⱼ⟩
```

選出五個線性獨立的點，枚舉保留基底 Gram 矩陣的有序像。再把全體點對基底的五個內積組成簽名，檢查像基底的簽名集合完全相同。基底張成全空間時，這兩關足以判定該映射是整組排列的對稱。 [1](<https://doi.org/10.1007/s00454-026-00841-x>) [4](<https://dspace.mit.edu/bitstreams/f16936c7-70cb-46cf-8767-647495a01c15/download>)

成立條件：候選像取自同一構形，計入反射；同一有序基底像對應唯一正交變換。

## 證據與結果

四組各 40 點，對每組的 780 個無序點對驗證所有角距。各組都恰有 240 對外球相切，對蹠對數卻為 20、12、10、6。全部九種內積的重數與期刊表一相符。 [1](<https://doi.org/10.1007/s00454-026-00841-x>) [2](<https://arxiv.org/html/2412.00937v3>) [4](<https://dspace.mit.edu/bitstreams/f16936c7-70cb-46cf-8767-647495a01c15/download>)

證據閱讀範圍：full-text
限制：這證明至少存在四種互不全等的可行排列，也給出五維接吻數至少 40。證明 41 顆不可能需要對所有可能排列給出上界。

由點集獨立枚舉出的正交對稱群階依序為 3840、384、240、48，與原文第 2 節一致。R₅ 的對稱群階是 D₅ 的 1/80。 [1](<https://doi.org/10.1007/s00454-026-00841-x>) [4](<https://dspace.mit.edu/bitstreams/f16936c7-70cb-46cf-8767-647495a01c15/download>)

證據閱讀範圍：full-text
限制：對稱群階是有限 40 點構形的性質。本次沒有驗證無窮填充的密度或週期分類。

## 方法

- 從兩次不同的分層與替換規則獨立重建 160 個標記座標。
- 以精確有理數對讀作者的四份座標檔，並在整數刻度下完整列舉內積。
- 用精確消去選取基底，對基底的候選像做深度優先搜尋。

## 未解問題

- 作者在猜想 3.1 問，以 Q₅ 或 R₅ 為中央截面的六維接吻構形，能否達到 72 點？可先研究既有深洞分層為何無法達標。（來源提出）[1](<https://doi.org/10.1007/s00454-026-00841-x>) [2](<https://arxiv.org/html/2412.00937v3>)
- 若只保存 240 條外球接觸邊，能否單從這個抽象圖恢復四個構形各自的對蹠關係？如何檢查只保接觸的置換是否也保留全部距離？（編輯延伸提案）[1](<https://doi.org/10.1007/s00454-026-00841-x>) [4](<https://dspace.mit.edu/bitstreams/f16936c7-70cb-46cf-8767-647495a01c15/download>)

## 重現研究設計：精確重建四個 40 點構形及其對稱群

輸入：本頁整數座標表及核對程式。MIT 原始座標使用未放大的有理數，每個向量一列。

1. 將 coordinates.csv 與 check_kissing.py 放在同一資料夾。
2. 執行 python3 check_kissing.py。程式從分層規則產生點集，再與隨附表逐組比較。
3. 核對各組平方範數、780 個無序內積的分布、240 對外球接觸及對蹠數。
4. 以選定的五個獨立向量搜尋基底像，逐一核對整個點集的對稱。
5. 若要直接對讀作者原檔，下載 D5.txt、L5.txt、Q5.txt、R5.txt 到同一個資料夾，再以 --author-dir 指定該資料夾。

基線：期刊定理 2.1、表一及第 2 節對稱群階，作者稿的表編號為 2.1。

診斷：
- 正規化除數是 200。若誤除以 100，接觸內積會錯成 1。
- 每組檢查所有重數總和為 780，並區分對蹠點與對蹠點對。

交付：
- 160 筆整數座標與四個構形標籤
- 可獨立計算群階並覆核作者座標的標準庫程式

計算資源：Python 3 標準函式庫，只使用整數與 fractions.Fraction。
範圍：實際比對四個 MIT 原始座標檔，重算五維內積分布與對稱群階。六維延伸及九維構造只在問題脈絡中討論。
預期用途：四組的外球接觸數都為 240。對蹠對數與群階分別是 (20,3840)、(12,384)、(10,240)、(6,48)。

## 已執行的數值核對

逐一比對四組作者座標，每組掃描 780 對。相切的外球均為 240 對，對蹠對依序為 20、12、10、6 對，正交對稱群階為 3840、384、240、48。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G08-004/check_kissing.py)

## 本機來源材料

材料清單：sources/global-frontier/G08-004/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [5](<https://arxiv.org/abs/2301.08272>) 先理解為何相同點數仍可構成新發現。
- [1](<https://doi.org/10.1007/s00454-026-00841-x>) 從 D₅ 沿兩種超平面分層到 R₅，讀定理 2.1。
- [3](<https://hdl.handle.net/1721.1/157699>) 取得四個原始座標檔，核對對蹠對數。
- [4](<https://dspace.mit.edu/bitstreams/f16936c7-70cb-46cf-8767-647495a01c15/download>) 對照作者如何列出精確的內積分布。

## 參考文獻

[1] Henry Cohn, Isaac Rajagopal. Variations on Five-Dimensional Sphere Packings. 2026. Discrete & Computational Geometry 76, 1660–1678. https://doi.org/10.1007/s00454-026-00841-x
DOI: 10.1007/s00454-026-00841-x
查核範圍：查讀作者隸屬、第 2 節的構形、反射式、定理 2.1、表一及第 3 節猜想。

[2] Henry Cohn, Isaac Rajagopal. Variations on five-dimensional sphere packings. 2026. arXiv v3 作者稿. https://arxiv.org/html/2412.00937v3
DOI: 10.48550/arXiv.2412.00937
查核範圍：對讀表 2.1 的九欄完整重數與第 2 節分層構造，對照第 3 節延伸條件。

[3] Henry Cohn, Isaac Rajagopal. Data for “Variations on five-dimensional sphere packings”. 2024. MIT Open Scholarship 資料典藏. https://hdl.handle.net/1721.1/157699
DOI: 未提供
查核範圍：核對典藏作者、發行日、固定識別碼及說明文件的座標與程式清單。

[4] Henry Cohn, Isaac Rajagopal. verify.jl — author verification of the kissing configurations. 2024. MIT 典藏所附作者 Julia 程式. https://dspace.mit.edu/bitstreams/f16936c7-70cb-46cf-8767-647495a01c15/download
DOI: 未提供
查核範圍：查讀有理數解析、範數與內積界、兩兩重數。本站使用獨立撰寫的 Python 交叉計算。

[5] Ferenc Szöllősi. A note on five dimensional kissing arrangements. 2023. Q₅ 原始發現報告. https://arxiv.org/abs/2301.08272
DOI: 10.48550/arXiv.2301.08272
查核範圍：核對摘要所述的 40 球構形與已有排列分類的關係。


---

# 巴納德星的三日訊號：從恆星速度推回行星最低質量

Barnard b: time-differenced velocities, activity and minimum mass

學門：E06, E05, P01, X06
機構：日內瓦大學與 ESPRESSO 研究團隊
關係：研究由加那利群島天體物理研究所 J. I. González Hernández 領銜。共同作者 F. Pepe、C. Lovis 和 X. Dumusque 的署名單位為日內瓦大學天文系日內瓦天文臺。
機構 ni2026-161：研究由加那利群島天體物理研究所 J. I. González Hernández 領銜。共同作者 F. Pepe、C. Lovis 和 X. Dumusque 的署名單位為日內瓦大學天文系日內瓦天文臺。 [1](<https://doi.org/10.1051/0004-6361/202451311>) [3](<https://www.eso.org/public/news/eso2414/>)
狀態：已由 149 筆作者速度重算窄窗週期，另由原文振幅重算最低質量
查核：2026-12-01

## 研究問題

如何判斷次公尺每秒的訊號是否來自行星，並把軌道週期與速度振幅換算為質量限制？

巴納德星本身的轉動會改變譜線形狀。團隊將線寬與徑向速度聯合建模，辨認出週期 3.1533 日的行星。使用公開的 149 筆速度做短間隔差分，可以找回該週期，也能觀察到簡化的恆星活動模型如何影響估出的振幅。

## 前沿意義

恆星活動可與地球質量以下行星造成相近的速度變化。觀測的相位一致性、不同儀器的重測，以及恆星活動的共變異模型，對最低質量的判讀各提供不同層次的證據。

## 先備理論

- 克卜勒二體軌道
- 加權最小平方法
- 不規則取樣與相關雜訊

## 形式系統

```text
K=(2πG/P)⅓ mₚ sin i / [(M★+mₚ)⅔ √(1−e²)]
```

- K 是恆星反射運動的速度半振幅。i 為軌道角動量向量與視線的夾角；i=90° 時從側面看軌道。
- P 為週期，e 為偏心率，M★ 與 mₚ 分別為恆星與行星質量。

假設：
- 行星遠輕於主星；採作者單行星解及近圓軌道。

徑向速度只量到視線投影。因此相同的週期與半振幅，可以對應不同傾角及真實質量。

## 核心理論推導

### 1. 從光譜波長位移到恆星速度

```text
Δλ/λ ≈ vᵣ/c
```

將光譜與高訊雜比模板配對，跨譜線估計位移。表內的相對速度含兩個儀器時期的零點；線寬則記錄譜線形狀隨恆星活動的變化。 [1](<https://doi.org/10.1051/0004-6361/202451311>) [5](<https://github.com/iastro-pt/sBART>) [2](<https://doi.org/10.26093/cds/vizier.36900079>)

成立條件：非相對論性速度，先校正地球觀測運動及儀器漂移。

### 2. 用時間差分削弱緩慢的活動

```text
Δv ≈ Δvₚ + a′(t)Δt + Δε
```

在同一儀器時期內配對相近觀測，常數零點消失，緩慢活動只留下局部斜率。本站依時序貪婪選出 40 組互不共用觀測的配對。 [1](<https://doi.org/10.1051/0004-6361/202451311>) [2](<https://doi.org/10.26093/cds/vizier.36900079>)

成立條件：0.1<Δt<2.1 日。上百日轉動訊號在此區間相對緩慢，短期活動仍可能殘留。

### 3. 在每個試探週期解線性系統

```text
Xⱼ=(Δcos ωt, Δsin ωt)，β̂=(XᵀWX)⁻¹XᵀWΔv
```

把圓軌道拆成正弦及餘弦，直接解兩個係數。各配對權重取兩筆量測變異數與兩份額外速度散布之和的倒數。 [1](<https://doi.org/10.1051/0004-6361/202451311>) [2](<https://doi.org/10.26093/cds/vizier.36900079>)

成立條件：ω=2π/P，附加散布固定 0.7 m/s；這裡採對角權重，原論文用相關活動模型。

### 4. 從殘差曲線檢查週期與振幅

```text
Q(P)=Σwⱼ(Δvⱼ−Xⱼβ̂)²，K̂=√(β̂₁²+β̂₂²)
```

在 3.10 到 3.20 日每隔 0.00002 日計算 Q。最低點 3.15298 日與原文差 −0.00032 日，對應半振幅卻高出 0.17626 m/s。 [1](<https://doi.org/10.1051/0004-6361/202451311>) [2](<https://doi.org/10.26093/cds/vizier.36900079>)

成立條件：已知候選週期後才選窗口；配對、權重及其他行星都會影響振幅。

### 5. 由質心關係導出最低質量

```text
a★=a mₚ/(M★+mₚ)，K=2πa★ sin i/[P√(1−e²)]
```

將 a³=G(M★+mₚ)P²/(4π²) 代入。取 M★=0.162 M☉、P=3.1533 日、K=0.55 m/s，得 mₚ sin i=0.37481 M⊕、a=0.02294 au。 [1](<https://doi.org/10.1051/0004-6361/202451311>)

成立條件：取 e=0 且 mₚ≪M★；使用作者半振幅計算，以免把差分模型的偏差帶入質量。

### 6. 用另一儀器測試週期是否再現

```text
vⱼ(t)=γⱼ+K sin(2πt/P+φ)+aⱼ(t)+εⱼ
```

若兩台儀器的零點不同，軌道相位仍應跨儀器保持一致。後續 MAROON-X 的 112 筆速度獨立確認 b 的約 3.154 日訊號。 [1](<https://doi.org/10.1051/0004-6361/202451311>) [4](<https://arxiv.org/abs/2503.08095>)

成立條件：兩批觀測獨立取得，仍面對同一顆恆星的物理活動。

## 證據與結果

原作者單行星模型給 P=3.1533±0.0006 日，K=0.55±0.07 m/s，最低質量 0.37±0.05 M⊕。2025 年 MAROON-X 資料獨立確認 b、c、d，與 ESPRESSO 合用確認第四顆行星。 [1](<https://doi.org/10.1051/0004-6361/202451311>) [4](<https://arxiv.org/abs/2503.08095>)

證據閱讀範圍：full-text
限制：四行星聯合模型會改變個別振幅。引用最低質量時，應註明採用哪一組資料及幾顆行星的軌道模型。

本站以 149 筆速度中的 40 組相鄰配對重算，週期為 3.15298 日，半振幅為 0.72626 m/s。用作者的振幅回算最低質量為 0.37481 M⊕。 [1](<https://doi.org/10.1051/0004-6361/202451311>) [2](<https://doi.org/10.26093/cds/vizier.36900079>)

證據閱讀範圍：full-text
限制：配對檢查包含候選週期的先驗知識；最低點本身無法提供全頻域虛警率，也無法重建作者的後驗不確定度。

## 方法

- 光譜模板配對與徑向速度
- 線寬與速度的高斯過程聯合建模
- 不重疊時間差分與窄窗週期搜尋

## 未解問題

- 在固定四個候選週期下，將不同觀測季節輪流留作檢驗，單行星與四行星模型對留出季節的振幅和相位預測，各偏離多少？（編輯延伸提案）[1](<https://doi.org/10.1051/0004-6361/202451311>) [2](<https://doi.org/10.26093/cds/vizier.36900079>) [4](<https://arxiv.org/abs/2503.08095>)
- 若讓兩台儀器共享恆星轉動週期，卻使用各自的活動振幅與衰減時間尺度，b 的最低質量對這個選擇有多敏感？（編輯延伸提案）[1](<https://doi.org/10.1051/0004-6361/202451311>) [4](<https://arxiv.org/abs/2503.08095>)

## 重現研究設計：在作者徑向速度上重找局部週期，另核算軌道質量

輸入：固定 CDS/VizieR J/A+A/690/A79/table5（149 筆，E18 9 筆及 E19 140 筆）。封裝本站由全部資料算出的週期剖面節選與物理常數。

1. 先執行 python3 check_barnard.py，從附帶的剖面找回窗口最低點並驗算質量。
2. 要從測量開始，下載來源清單所列 table5 的 TSV；選 all columns，保留 recno、BJD、RV、e_RV、Subset 的欄名及表頭。
3. 執行 python3 check_barnard.py --rv-table barnard.tsv，以 40 對差分重算完整的 5001 個網格點，逐項比對所附剖面。
4. 比較 P、K 與作者值，再使用其單行星 K 換算 mₚ sin i。

基線：原文 P=3.1533±0.0006 日、K=0.55±0.07 m/s、mₚ sin i=0.37±0.05 M⊕。

診斷：
- 已檢查兩儀器時期、1532.713637 日基線與配對不重複。
- 原始資料模式逐一核對封存剖面；分列週期差及振幅差。

交付：
- 本站週期剖面 CSV 及可離線讀取的程式。
- 完整重算的 5001 個試探週期及與原文數值的差異。

計算資源：Python 3 標準函式庫；兩種模式均已實跑。
範圍：局部週期與二體運動核算。原作者的多輸出高斯過程、模型證據與光譜提取需要更多資料及計算。
預期用途：P=3.15298 日；K=0.72626 m/s；使用作者振幅推算最低質量 0.37481 M⊕ 及軌道半長軸 0.02294 au。

## 已執行的數值核對

從 149 筆速度重算局部週期 3.15298 日，從原文振幅重算 0.37481 個地球質量。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G07-001/check_barnard.py)

## 本機來源材料

材料清單：sources/global-frontier/G07-001/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1051/0004-6361/202451311>) 從單行星解找出週期、振幅及 m sin i 三者的關係。
- [2](<https://doi.org/10.26093/cds/vizier.36900079>) 依觀測日期與 E18／E19 分組檢查取樣。
- [3](<https://www.eso.org/public/news/eso2414/>) 核對合作單位與各儀器的觀測角色。
- [4](<https://arxiv.org/abs/2503.08095>) 讀獨立觀測對短週期訊號的確認，區分單儀器與跨儀器推論。
- [5](<https://github.com/iastro-pt/sBART>) 檢視速度表前一道光譜量測流程。

## 參考文獻

[1] J. I. González Hernández, A. Suárez Mascareño, A. M. Silva, ESPRESSO 研究團隊. A sub-Earth-mass planet orbiting Barnard’s star. 2024. Astronomy & Astrophysics 690, A79. https://doi.org/10.1051/0004-6361/202451311
DOI: 10.1051/0004-6361/202451311
查核範圍：查對主星質量、單行星軌道解、活動模型與作者署名。

[2] J. I. González Hernández 等, CDS/VizieR. Barnard’s star radial velocity curves: ESPRESSO template-matching velocities and FWHM. 2025. CDS/VizieR J/A+A/690/A79，table5，2025 年編目. https://doi.org/10.26093/cds/vizier.36900079
DOI: 10.26093/cds/vizier.36900079
查核範圍：下載 149 筆，核對 BJD、RV、e_RV、Subset、FWHM 及計量單位。

[3] European Southern Observatory. Scientists discover planet orbiting closest single star to our Sun. 2024. ESO 官方研究發布 eso2414. https://www.eso.org/public/news/eso2414/
DOI: 未提供
查核範圍：核對計畫領銜機構、日內瓦共同作者及採用的光譜儀。

[4] Ritvik Basant, Rafael Luque, Jacob L. Bean 等. Four Sub-Earth Planets Orbiting Barnard’s Star from MAROON-X and ESPRESSO. 2025. The Astrophysical Journal Letters 982, L1；連至作者全文. https://arxiv.org/abs/2503.08095
DOI: 10.3847/2041-8213/adb8d5
查核範圍：核對 MAROON-X 的 112 筆獨立速度，以及 b、c、d 與第四顆行星所需的不同資料組合。

[5] Instituto de Astrofísica e Ciências do Espaço, s-BART 開發者. s-BART: A semi-Bayesian implementation of template matching for precise radial velocities. 頁面未標年份. 原論文引註的公開光譜模板配對程式. https://github.com/iastro-pt/sBART
DOI: 未提供
查核範圍：查核作者取得模板配對徑向速度所用的公開軟體；本站重算從輸出速度表開始。


---

# 大型強子對撞機的 W 與 Z 截面：相除之後，哪些誤差消失？

From CMS fiducial W and Z yields to total cross-section ratios at 13.6 TeV

學門：P08, X06, X01
機構：威斯康辛大學麥迪遜分校與 CMS 合作組
關係：CMS 發表此集體署名研究。論文作者名單在威斯康辛大學麥迪遜分校列出 K. Black、T. Bose、S. Dasu、M. Herndon 等成員。公開來源支持其共同作者身分，分析由整個合作組署名。
機構 ni2026-063：CMS 發表此集體署名研究。論文作者名單在威斯康辛大學麥迪遜分校列出 K. Black、T. Bose、S. Dasu、M. Herndon 等成員。公開來源支持其共同作者身分，分析由整個合作組署名。 [1](<https://doi.org/10.1007/JHEP01(2026)047>) [2](<https://cms-results.web.cern.ch/cms-results/public-results/publications/SMP-22-017/>)
狀態：已重算四種通道的總截面與四組比值，並從 HEPData 反推共同亮度誤差
查核：2026-12-01

## 研究問題

如何從 μ 子的可見範圍推得玻色子總產率，又如何判斷截面比的誤差是否真的縮小？

CMS 在 13.6 TeV 的質子碰撞中用 μ 子重建 W 與 Z 的產額。相同資料集的亮度誤差會在截面比中消去，但兩種玻色子的接受度不同。作者的論文表和 HEPData 可以分別檢驗這兩個效應。

## 前沿意義

百分之一以下的截面比能區分質子內不同夸克的動量分布。要做到這個精度，必須把實驗的選取效率、共同亮度與理論接受度分開處理。

## 先備理論

- 散射截面與積分亮度
- 概似函數的干擾參數
- 微擾量子色動力學與部分子分布函數

## 形式系統

```text
Sᶠⁱᵈᵢ = Nᵢˢⁱᵍ/(L εᵢ)，Sᵗᵒᵗᵢ = Sᶠⁱᵈᵢ/Aᵢ，Rᵗᵒᵗᵢⱼ=Rᶠⁱᵈᵢⱼ Aⱼ/Aᵢ
```

- S=σ×B 包含衰變到指定 μ 子終態的分支比，單位為 nb。
- L 為積分亮度，ε 為可見範圍內的重建及選取效率，A 為從指定總相空間進入可見範圍的比例。

假設：
- 使用同一批 5.01 fb⁻¹ 資料，W 與 Z 分別採各自的接受度。
- Z 的總相空間仍限雙 μ 子質量 60–120 GeV，W 的理論計算限 mW>20 GeV。

同批資料使亮度在比值中代數消去；要外推至出射角及動量未涵蓋的區域，仍須對兩通道採用理論模型。

## 核心理論推導

### 1. 用末態形狀區分訊號與背景

```text
mT²=2pT(μ)pT(miss)[1−cos Δφ]，mμμ²=(pμ⁺+pμ⁻)²
```

W 衰變帶走一個不可見中微子，因此以橫向質量擬合；Z 以兩個 μ 子重建不變質量。各區間的訊號及背景期望進入計數概似。 [1](<https://doi.org/10.1007/JHEP01(2026)047>) [2](<https://cms-results.web.cern.ch/cms-results/public-results/publications/SMP-22-017/>)

成立條件：缺失橫動量依靠整個事件的校準；背景形狀及規模要納入擬合。

### 2. 把產額轉成可見範圍內的截面

```text
E[Nᵢ]=L εᵢ Sᶠⁱᵈᵢ+Nᵇᵏᵍᵢ
```

移除擬合背景後，以亮度與效率校正。論文在生成層以 μ 子 pT>25 GeV、|η|<2.4 定義相應範圍。此處 S 已乘上 μ 子衰變分支比。 [1](<https://doi.org/10.1007/JHEP01(2026)047>)

成立條件：簡式以有效效率表示整個通道，作者用多個區間及共同干擾參數聯合擬合。

### 3. 將可見截面外推到指定的總相空間

```text
Aᵢ=Sᶠⁱᵈ,ᵖʳᵉᵈᵢ/Sᵗᵒᵗ,ᵖʳᵉᵈᵢ，Sᵗᵒᵗᵢ=Sᶠⁱᵈᵢ/Aᵢ
```

W⁺ 的可見截面 5.428 nb 除以 0.4548 得 11.93492 nb。W⁻ 及 Z 的接受度分別是 0.4706 及 0.3780，同一個校正因子無法套用全部通道。 [1](<https://doi.org/10.1007/JHEP01(2026)047>) [4](<https://doi.org/10.1140/epjc/s10052-020-7757-5>) [5](<https://github.com/stefano-camarda/DYTurbo>)

成立條件：原分析使用 DYTurbo、NNPDF3.1，以及 NNLO 與 NNLL 預測計算接受度。

### 4. 取比值後辨認能抵消的共同參數

```text
ln Rᶠⁱᵈ = ln N⁺−ln N⁻−ln ε⁺+ln ε⁻，∂ln R/∂ln L=0
```

兩通道使用相同積分亮度，亮度誤差抵消。電荷相關效率、QCD 背景及接受度未必同向變化，部分抵消的程度要看協方差。 [1](<https://doi.org/10.1007/JHEP01(2026)047>) [2](<https://cms-results.web.cern.ch/cms-results/public-results/publications/SMP-22-017/>)

成立條件：N⁺、N⁻ 在此表示背景扣除後的訊號產額；亮度對兩通道是同一乘法因子。

### 5. 傳播比值的協方差並檢核 HEPData

```text
Var(ln R)=V₁₁+V₂₂−2V₁₂，uL=√(u含亮度²−u不含亮度²)
```

V 是對數截面的協方差。在單一通道，若亮度與其餘誤差獨立，可用圖 5a 的兩欄反推亮度分量。四通道得到 1.347% 至 1.444%，與報告的 1.4% 在表格取位精度一致。 [1](<https://doi.org/10.1007/JHEP01(2026)047>) [3](<https://doi.org/10.17182/hepdata.157226.v1/t13>)

成立條件：後式使用機讀表的對稱相對標準誤，不把它當作跨通道的完整協方差。

### 6. 定量比較 W 電荷不對稱與接受度

```text
Rᵗᵒᵗ₊₋=(5.428/4.167)×(0.4706/0.4548)=1.34787
```

可見比值為 1.30262。外推後 W⁺ 與 W⁻ 產率差距增加；在質子質子碰撞中，u、d 價夸克分布與反夸克海共同影響此比。 [1](<https://doi.org/10.1007/JHEP01(2026)047>) [4](<https://doi.org/10.1140/epjc/s10052-020-7757-5>)

成立條件：此一標量未能單獨決定特定動量分率的 u/d；定量抽取須納入輻射修正及 PDF 擬合。

## 證據與結果

由表 7 的可見截面及接受度推得 W⁺ 與 Z 的總截面乘 μ 子分支比分別為 11.93492 與 2.02116 nb。W⁺/W⁻ 總比為 1.34787，原文表 8 為 1.348。 [1](<https://doi.org/10.1007/JHEP01(2026)047>)

證據閱讀範圍：full-text
限制：本文測量對應既定衰變終態及質量範圍。截面及比值皆由已取位欄位回推，末位可能與作者聯合擬合的值不同。

作者公開的 HEPData 圖 5a 中，Z 的誤差為 0.0042 與 0.015（已對中心值規一化）。以平方差反推 Z 的亮度分量 1.440%；四個通道皆與 1.4% 相容於表列精度。 [1](<https://doi.org/10.1007/JHEP01(2026)047>) [3](<https://doi.org/10.17182/hepdata.157226.v1/t13>)

證據閱讀範圍：full-text
限制：平方差只分離已標明包含或排除的一個共同量，無法反推出其他系統誤差項的相關係數。

## 方法

- W 橫向質量與 Z 雙 μ 子不變質量擬合
- DYTurbo 的 NNLO QCD 與 NNLL 橫向動量重求和
- 利用共變異傳播比較截面比

## 未解問題

- 若按 μ 子贗快度分箱，哪個區間的 W⁺/W⁻ 對 u/d 分布最敏感？這項敏感度是否大於帶電粒子重建效率的跨電荷差異？（編輯延伸提案）[1](<https://doi.org/10.1007/JHEP01(2026)047>) [4](<https://doi.org/10.1140/epjc/s10052-020-7757-5>)
- 改用不同部分子分布函數組並保留各組內的通道相關性後，W/Z 總截面比的外推誤差改變多少？可見區域的比值能否提供更穩定的比較？（編輯延伸提案）[1](<https://doi.org/10.1007/JHEP01(2026)047>) [4](<https://doi.org/10.1140/epjc/s10052-020-7757-5>) [3](<https://doi.org/10.17182/hepdata.157226.v1/t13>)

## 重現研究設計：用作者的數表重建 W/Z 截面比並分離亮度誤差

輸入：表 7 的四組可見截面及接受度、表 8 的比值，以及原版 CC0 HEPData Fig. 5a JSON。

1. 同時下載 check_wz.py 與同目錄的 hepdata_fig5a_v1.json，執行 python3 check_wz.py。
2. 將接受度的百分數換成比例，逐通道除回總截面乘分支比。
3. 重算四個可見與總比值；再將亮度共同移動 1.4%，檢驗比值保持固定。
4. 讀取 HEPData 的兩個 Measured 欄位，使用平方差分離亮度誤差。

基線：論文表 7（四個總截面）、表 8（四個比值）與亮度校準精度 1.4%。

診斷：
- 四通道及四組比值容許相對差小於 0.1%，反映表列取位。
- 比較共同亮度變動前後的比值，並逐通道檢查平方差回推結果與 1.4% 的距離。

交付：
- 四通道可見區至總相空間的數值核算及作者對照。
- CC0 原表、誤差傳播腳本及四組亮度診斷。

計算資源：Python 3 標準函式庫；含機讀原表，已離線執行。
範圍：重現已擬合截面的代數校正及機讀圖表的誤差分解。事件重建、概似擬合及 DYTurbo 接受度積分超出這項核算。
預期用途：W⁺/W⁻ 的可見比為 1.30262、總比為 1.34787；回推亮度誤差介於 1.347% 與 1.444%。

## 已執行的數值核對

由表 7、8 重算 W⁺/W⁻ 總比 1.34787；從 HEPData 圖 5a 反推 1.347%–1.444% 的亮度誤差。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G07-002/check_wz.py)

## 本機來源材料

材料清單：sources/global-frontier/G07-002/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1007/JHEP01(2026)047>) 先逐欄讀表 7、8，識別可見截面、接受度及全相空間截面。
- [2](<https://cms-results.web.cern.ch/cms-results/public-results/publications/SMP-22-017/>) 對照實驗頁圖 5、6 的測量及理論比較，再回到作者名單。
- [3](<https://doi.org/10.17182/hepdata.157226.v1/t13>) 使用 Measured 的兩個誤差欄反推亮度。
- [4](<https://doi.org/10.1140/epjc/s10052-020-7757-5>) 閱讀運動學選取如何讓部分子分布及輻射修正進入接受度。
- [5](<https://github.com/stefano-camarda/DYTurbo>) 對照理論程式的積分方式與測量端的擬合。

## 參考文獻

[1] CMS Collaboration. Measurement of the inclusive W and Z boson production cross sections and their ratios in proton-proton collisions at √s = 13.6 TeV. 2026. Journal of High Energy Physics 01 (2026) 047；預印本 arXiv:2503.09742. https://doi.org/10.1007/JHEP01(2026)047
DOI: 10.1007/JHEP01(2026)047
查核範圍：交叉核對表 7、8、方程式 2–4、亮度誤差及 Wisconsin–Madison 共同作者。

[2] CMS Collaboration, CERN. CMS-SMP-22-017: public analysis results and figures. 2026. CMS 官方分析頁，SMP-22-017. https://cms-results.web.cern.ch/cms-results/public-results/publications/SMP-22-017/
DOI: 未提供
查核範圍：核對出版識別碼、正式期刊、圖表與 HEPData 連結。

[3] CMS Collaboration. HEPData for CMS SMP-22-017, Figure 5a: fiducial cross sections normalized to the measurement. 2026. HEPData 157226，第 1 版，表 13，CC0. https://doi.org/10.17182/hepdata.157226.v1/t13
DOI: 10.17182/hepdata.157226.v1/t13
查核範圍：讀取 fig5a 機讀表中四種通道的量測誤差（計入及排除亮度）；核對 table_license。

[4] Stefano Camarda, Maarten Boonekamp, Giuseppe Bozzi 等. DYTurbo: fast predictions for Drell–Yan processes. 2020. European Physical Journal C 80, 251. https://doi.org/10.1140/epjc/s10052-020-7757-5
DOI: 10.1140/epjc/s10052-020-7757-5
查核範圍：確認固定階數與低橫向動量重求和的角色，以及對 Drell–Yan 產率作數值積分的方法。

[5] Stefano Camarda, DYTurbo 開發者. DYTurbo: fast predictions of Drell–Yan processes with transverse-momentum resummation. 頁面未標年份. 作者公開程式庫；CMS 報告採用 1.3.2. https://github.com/stefano-camarda/DYTurbo
DOI: 未提供
查核範圍：核對公開數值積分程式與作者所用方法的關係。本實作用論文提供的接受度。


---

# 點測與衛星看見不同的冰，如何估出全球冰川一年少了多少？

Community estimate of global glacier mass changes from 2000 to 2023

學門：E03, E04, E02
機構：蘇黎世大學與 GlaMBIE 國際研究團隊
關係：設於蘇黎世大學的世界冰川監測服務（WGMS）統籌本研究。該校地理系 Michael Zemp 主導研究，Inés Dussaillant、Samuel U. Nussbaumer 等參與資料整合，全球觀測由多國團隊提供。
機構 ni2026-146：設於蘇黎世大學的世界冰川監測服務（WGMS）統籌本研究。該校地理系 Michael Zemp 主導研究，Inés Dussaillant、Samuel U. Nussbaumer 等參與資料整合，全球觀測由多國團隊提供。 [1](<https://doi.org/10.1038/s41586-024-08545-z>) [4](<https://news.uzh.ch/en/articles/media/2025/Glacier-loss.html>)
狀態：已離線重算公開逐年資料的兩期平均、相對增幅、累積量、海平面當量及整段誤差平方和。
查核：2026-12-01

## 研究問題

冰樁有密集時間紀錄，數值高程模型有廣域的多年變動。怎樣組合兩者，又不讓少數容易抵達的冰川決定全球趨勢？

GlaMBIE 彙整 35 個團隊對 19 個冰川區的 233 份估計，把冰樁觀測、重複地形測繪、高度計與重力衛星的時空尺度對齊。利用公開的 24 年全球序列，可以重建質量損失如何轉為海平面貢獻，也能檢查兩個十二年期的差異。

## 前沿意義

冰川對海平面的貢獻是多區域的質量總和。方法差異可能來自空間取樣、冰體動力或密度假設，這些差異直接影響用觀測校準世紀尺度預測的方式。

## 先備理論

- 冰川質量平衡與水當量
- 測高、重力反演與足跡覆蓋
- 協方差矩陣與誤差傳播

## 形式系統

```text
M = ΣₜΣᵣ ΔMᵣₜ，H = −M/362.5，g = L₂/L₁ − 1
```

- ΔMᵣₜ 是區域 r 在第 t 個公曆年的有號質量改變（Gt）。L₁、L₂ 為兩個十二年期的正值年均流失量。
- H 是全球海洋平均的毫米水當量，362.5 Gt 的水鋪在 3.625 億平方公里海面上約厚 1 mm。

假設：
- 將區域與年份對準相同邊界。海平面換算採論文的全球海洋面積。

冰川質量減少使 H 增加。變化率比值回答流失速度如何改變，與初始存冰有多少是不同的問題。

## 核心理論推導

### 1. 分別估計年際起伏與多年平均

```text
bₜ ≈ (sₜ − s̄) + b̄_DEM
```

冰樁序列 sₜ 可辨每年增減，取中心化後的異常並以地形差分取得的平均改變率校準，可保留時間結構。這個簡式說明同一方法組合中的資訊分工。 [1](<https://doi.org/10.1038/s41586-024-08545-z>) [3](<https://zenodo.org/records/14186227>)

成立條件：示意式適用於已對齊的共同期間。實際流程還處理不同觀測起訖、缺年與區域代表性。

### 2. 把單位面積變化放回冰川面積

```text
ΔMᵣₜ [Gt] = 10⁻³ × bᵣₜ [m w.e.] × Aᵣₜ [km²]
```

一公尺水當量是一平方公尺上一千公斤的水。面積乘上比質量變化才能把每一區換成可加總的質量，面積不同的區域對全球總量影響不同。 [1](<https://doi.org/10.1038/s41586-024-08545-z>) [2](<https://wgms.ch/data_glambie/>)

成立條件：b 與 A 都要對應該區該時間。以 DEM 高程差估算 b 還要處理體積轉質量的密度。

### 3. 對公曆年積分

```text
M₂₄ = Σₜ ΔMₜ = −6542.4706 Gt；M₂₄/24 = −272.6029 Gt/年
```

作者已將區域估計整合為全球年度表。從 2000–2001 邊界讀到 2023–2024 邊界，每個公曆年恰計一次，重建主文中的總量與年均。 [1](<https://doi.org/10.1038/s41586-024-08545-z>) [2](<https://wgms.ch/data_glambie/>)

成立條件：以全球 combined_gt 欄按年求和，區域水文年需先轉到公曆年才能另行加總。

### 4. 以相等時間窗口比較流失速度

```text
g = (314.4812/230.7247 − 1) × 100% = 36.3015%
```

把負號的質量改變轉成正值流失量，再分別取 2000–2011 和 2012–2023 的算術平均。所得分母是早期每年的流失量。 [1](<https://doi.org/10.1038/s41586-024-08545-z>) [2](<https://wgms.ch/data_glambie/>)

成立條件：兩個窗口各含十二個完整公曆年，均以 Gt/年表示。

### 5. 把冰體質量折算為海平面高度

```text
H = −M₂₄/362.5 = 18.0482 mm
```

全海洋表面升高 1 mm 約需 362.5 Gt 的水。取負號把陸地冰體流失轉為正的海平面貢獻，得到表 1 的 18.05 mm。 [1](<https://doi.org/10.1038/s41586-024-08545-z>) [2](<https://wgms.ch/data_glambie/>)

成立條件：代表全球平均當量，地方海岸的相對海平面還受垂直地動、海流及重力場變化影響。

### 6. 檢驗跨年度誤差的加總方式

```text
Var(M₂₄) = Σₜ σₜ² + 2Σᵢ<ⱼ Cov(ΔMᵢ,ΔMⱼ)
```

將年度 combined_gt_errors 平方加總再開根號得到 387.0162 Gt，除以 24 得 16.1257 Gt/年，與主文兩個誤差值在列印精度一致。共同的密度換算若有偏差，會影響年際協方差。 [1](<https://doi.org/10.1038/s41586-024-08545-z>) [2](<https://wgms.ch/data_glambie/>) [3](<https://zenodo.org/records/14186227>)

成立條件：此數值核對設定跨年協方差項為零，年度表本身無法獨立估出這些項。

## 證據與結果

從 24 個已整合年值重算，總改變為 −6542.4706 Gt，年均 −272.6029 Gt。總量換算 18.0482 mm，與論文表 1 的 18.05 mm 一致。 [1](<https://doi.org/10.1038/s41586-024-08545-z>) [2](<https://wgms.ch/data_glambie/>)

證據閱讀範圍：full-text
限制：資料涵蓋全球冰川，兩大冰蓋本體另計；全球當量並非各地潮位站會量到的相同升幅。

前後兩期年平均分別為 −230.7247 與 −314.4812 Gt，流失速率增加 36.3015%。作者公布 36 ± 10%。 [1](<https://doi.org/10.1038/s41586-024-08545-z>) [2](<https://wgms.ch/data_glambie/>) [4](<https://news.uzh.ch/en/articles/media/2025/Glacier-loss.html>)

證據閱讀範圍：full-text
限制：實作核算增幅點估計，並對全期累積與均值驗收平方和誤差。兩期間增幅的不確定度需要獨立傳播。

## 方法

- 結合冰樁年際異常與廣域測繪長期趨勢
- 依觀測途徑檢查區域間的系統差
- 按公曆年合計全球質量並傳播誤差

## 未解問題

- 若按冰川高程帶與是否終止於海洋做空間留一驗證，冰樁年際異常在哪些區域仍足以代表整個區域？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-024-08545-z>) [3](<https://zenodo.org/records/14186227>)
- 跨任務共享 DEM、冰川邊界或密度模型，會使哪些年度誤差同向？若估計這些協方差，兩個十二年期差異的區間會如何變化？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-024-08545-z>) [2](<https://wgms.ch/data_glambie/>) [3](<https://zenodo.org/records/14186227>)

## 重現研究設計：從 24 個公曆年的全球冰川餘額重算論文表 1

輸入：同目錄下的 0_global.csv 與 glacier_budget.py。CSV 為 WGMS 原封存內檔案。

1. 執行 python3 glacier_budget.py。
2. 檢查區域、年份排序、24 個連續的一年區間。
3. 加總 combined_gt，拆成兩組各十二年，再算流失速率增幅。
4. 對照總量、年均、海平面當量，並將年度誤差平方和與主文對齊。

基線：主文全期 −6542 ± 387 Gt，年均 −273 ± 16 Gt，增幅 36%，表 1 全球海平面當量 18.05 mm。

診斷：
- 時段及區域唯一性、累積與變化率的方向。
- 針對表 1 與主文的出版精度檢查，誤差加總另列假設。

交付：
- WGMS 原格式全球年度 CSV。
- 可重跑的水當量、誤差與時段比較程式。

計算資源：已執行 Python 3 標準庫程式，資料和程式可離線使用。
範圍：由已整合的全球年表重現統計，未由個別衛星軌道、冰樁原測或 233 個區域估計重建全球年表。
預期用途：−6542.4706 Gt、−272.6029 Gt/年、36.3015%、18.0482 mm，累積平方和誤差 387.0162 Gt。

## 已執行的數值核對

24 個年值重現年均 −273 Gt、速率增加 36%、海平面 18.05 mm 與主文累積誤差 387 Gt。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G07-003/glacier_budget.py)

## 本機來源材料

材料清單：sources/global-frontier/G07-003/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41586-024-08545-z>) 先分辨圖 1 的累積量與表 1 的年均量，查方法中四種觀測的取樣差異。
- [2](<https://wgms.ch/data_glambie/>) 打開全球公曆年檔，逐列核對時間邊界、負號及誤差欄位。
- [3](<https://zenodo.org/records/14186227>) 沿封存版本閱讀時域對齊與區域合併步驟，追溯年度結果之前的處理。

## 參考文獻

[1] The GlaMBIE Team. Community estimate of global glacier mass changes from 2000 to 2023. 2025. Nature 原始研究，639 卷 382–388 頁. https://doi.org/10.1038/s41586-024-08545-z
DOI: 10.1038/s41586-024-08545-z
查核範圍：核對 233 份估計、19 區、兩期損失率、表 1 的全球海平面量及方法。

[2] The GlaMBIE Team, World Glacier Monitoring Service. Glacier Mass Balance Intercomparison Exercise (GlaMBIE) Dataset 1.0.0. 2024. WGMS 版本化輸入與整合結果. https://wgms.ch/data_glambie/
DOI: 10.5904/wgms-glambie-2024-07
查核範圍：下載 2024-07-16 版本，讀取全球公曆年資料、欄位及附引用的開放存取條款。

[3] Livia Jakob, Sophie Dubber, Tristan Goss, Alex Horton, Inés Dussaillant, Samuel Nussbaumer, Noel Gourmelen, Michael Zemp. Glacier Mass Balance Intercomparison Exercise (GlaMBIE) code v1.0.118. 2024. 團隊封存的整合軟體版本. https://zenodo.org/records/14186227
DOI: 10.5281/zenodo.14186227
查核範圍：核對論文引用的程式版本、程式庫及作者所屬單位。

[4] University of Zurich. Melting Glaciers Increase Loss of Freshwater Resources and Rise Global Sea Levels. 2025. 蘇黎世大學研究團隊說明. https://news.uzh.ch/en/articles/media/2025/Glacier-loss.html
DOI: 未提供
查核範圍：核對 WGMS 統籌、Michael Zemp 領導及兩個十二年期的定義。


---

# 地球振動九天，衛星四次過境如何辨認峽灣駐波？

Observations of the seiche that shook the world

學門：E04, E02
機構：牛津大學工程科學系
關係：Thomas Monahan、Tianning Tang、Stephen Roberts 與 Thomas A. A. Adcock 均列牛津大學工程科學系。Monahan 等人將 SWOT 水面剖面與遠端地震站時間序列連結，並公開分析筆記本。
機構 ni2026-029：Thomas Monahan、Tianning Tang、Stephen Roberts 與 Thomas A. A. Adcock 均列牛津大學工程科學系。Monahan 等人將 SWOT 水面剖面與遠端地震站時間序列連結，並公開分析筆記本。 [1](<https://doi.org/10.1038/s41467-025-59851-7>) [3](<https://eng.ox.ac.uk/news/first-direct-observation-of-the-trapped-waves-that-shook-the-world>)
狀態：已從期刊圖 3 的觀測摘要數值離線重算兩次坡度估計，並核對已發表的坡度與寬度換算。
查核：2026-12-01

## 研究問題

衛星兩次過境之間已經振盪了數千次。如何分辨單次測得的水面坡度，是接近最大振幅，還是恰巧拍到近乎平坦的相位？

2023 年格陵蘭 Dickson 峽灣崩塌後，全球地震站記下持續九天的窄頻訊號。牛津團隊用 SWOT 取得橫切峽灣的瞬時水面，在相隔數天的過境資料中檢驗波面是否隨地震訊號換向，並估算最初駐波的跨岸高度。

## 前沿意義

一個感測器給出空間形狀，另一個給出連續相位。把兩套觀測接起來，需要同時評估波在地球內的傳播延遲、衛星空間取樣與估計量的病態條件。

## 先備理論

- 線性淺水波與封閉盆地駐波
- 瑞利波相速度與源站傳播時差
- 貝氏線性迴歸與參數不確定度

## 形式系統

```text
s(t) ≈ S × z(t+τ)，Ŝ = s/z，Δη ≈ W × Ŝ
```

- s 是 SWOT 過境時刻的跨岸坡度（m/km），z 是補償傳播時差後、相對於事件初期峰值的有號地面垂直位移，無單位。
- S 表示事件最大跨岸坡度，τ 表示源到站的傳播時間，W 是選用的代表峽灣寬度。

假設：
- 主要訊號來自同一個橫向模態，且從源到測站的傳遞在比較時穩定。

從已知相位的快照可估初始坡度。當地震訊號接近零，微小時間差或水面雜訊都會放大成很大的反演誤差。

## 核心理論推導

### 1. 把觀測頻率與駐波模型接起來

```text
T = 1/f = 1/(0.01088 s⁻¹) ≈ 91.9 s
```

最簡單的封閉等深水槽中，兩岸是反向升降的腹點，中線是節點。其基本橫向模態可寫成 η(x,t) ∝ cos(πx/W) cos(ωt)，全寬平均會互相抵消。 [1](<https://doi.org/10.1038/s41467-025-59851-7>) [4](<https://doi.org/10.1126/science.adm9247>)

成立條件：理想等深水槽僅解釋空間訊號的方向與平均抵消。真實水深、岸線及耗散影響週期與坡度。

### 2. 保留衛星剖面的方向

```text
hᵢ = a + s·xᵢ + εᵢ
```

在固定的 X₁→X₂ 橫剖面上，以公尺記錄水高 h、公里記錄橫向距離 x。截距可吸收共同水位偏移，斜率 s 保留兩岸高低方向；沿剖面有結構的誤差仍會傳到斜率。 [1](<https://doi.org/10.1038/s41467-025-59851-7>) [2](<https://zenodo.org/records/15166491>)

成立條件：使用作者選定的像素範圍、地球物理修正與貝氏線性模型。

### 3. 對齊源時刻與到站時刻

```text
t站 = t源 + τ，z = Z(t站)/Zₘₐₓ
```

圖 3 在 II.ALE 使用 10–13 mHz 的垂直位移。把衛星的源時刻移到預期到站時刻，再取有號的相對位移，日期不同的快照才可互相比較。 [1](<https://doi.org/10.1038/s41467-025-59851-7>) [2](<https://zenodo.org/records/15166491>)

成立條件：τ 取決於源位置與地球結構；時間差 δt 在此頻段造成的相位差為 2πfδt。

### 4. 由同一事件內的快照訂出最大坡度

```text
Ŝ₉ = 0.31/0.169 = 1.8343；Ŝ₁₀ = (−0.76)/(−0.553) = 1.3743 m/km
```

9 月 17 日斜率與地面位移同為正值，10 月 12 日兩者同為負值。將當時的坡度除以該事件的相對位移，可在比例模型下估各事件的最大坡度。 [1](<https://doi.org/10.1038/s41467-025-59851-7>) [2](<https://zenodo.org/records/15166491>)

成立條件：分別採作者選取的兩次過境，使用圖 3 列印精度。兩次對應不同事件，需各用各的正規化。

### 5. 檢查接近節點時的不穩定

```text
若 z 固定，σ(Ŝ) = σ(s)/|z|；∂Ŝ/∂z = −s/z²
```

9 月 17 日條件誤差為 0.10/0.169 = 0.592 m/km。9 月 21 日 z 僅 0.002，反演極受相位誤差影響。9 月 18 日的剖面迴歸 R² 僅 0.05，作者亦未將其用於定量振幅。 [1](<https://doi.org/10.1038/s41467-025-59851-7>) [2](<https://zenodo.org/records/15166491>)

成立條件：這個傳播式固定 z，未含地震波路徑、時間誤差與正規化的不確定性。

### 6. 從跨岸坡度換算初始水面高差

```text
Δη = W·S，2.88 km × 2.74 m/km = 7.8912 m
```

論文另利用兩次事件的相對地震量級，報告 9 月的間接最大坡度 2.74 ± 0.26 m/km。乘上選用的平均峽灣寬度，得到文中 7.9 m 的初始駐波尺度。 [1](<https://doi.org/10.1038/s41467-025-59851-7>) [4](<https://doi.org/10.1126/science.adm9247>)

成立條件：採原文的坡度和寬度。這是兩岸間的水面高差，單岸相對平衡面的振幅與最初海嘯爬高另有定義。

## 證據與結果

圖 3 的九月直接估計為 1.83 ± 0.59 m/km，十月為 1.37 ± 0.13 m/km。衛星快照的坡向與經傳播校正的垂直地動大致相符。 [1](<https://doi.org/10.1038/s41467-025-59851-7>) [2](<https://zenodo.org/records/15166491>)

證據閱讀範圍：full-text
限制：九月後兩次過境的剖面或相位約束較差。圖 3 數值只提供已完成迴歸的斜率和正規化地動。

論文另報九月間接坡度 2.74 ± 0.26 m/km，以寬 2.88 km 得 7.9 m。程式驗收這一步的幾何換算。 [1](<https://doi.org/10.1038/s41467-025-59851-7>) [4](<https://doi.org/10.1126/science.adm9247>)

證據閱讀範圍：full-text
限制：原文 PDF 第 1 頁前言稱十月訊號約為九月一半，第 4 頁 Discussion 首段亦稱十月較小；第 5 頁圖 3 後談 II.ALE 的段落卻稱十月約為九月兩倍（3 與 1.5 μm）。此處保留作者報告的坡度，跨事件倍率的方向與大小仍需重核兩站波形。

## 方法

- 對 SWOT 像素水面橫剖面做貝氏直線迴歸
- 以 II.ALE 地震波形及傳播延遲估相位與相對大小
- 檢驗潮汐解釋，並和崩塌事件的地球物理模型交叉比對

## 未解問題

- 若以每次地震振幅正規化的原始波形、儀器響應與同站同期校準分別重算，兩次事件的最大水平力之比是多少？哪部分誤差會沿用到 7.9 m？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-025-59851-7>) [2](<https://zenodo.org/records/15166491>) [4](<https://doi.org/10.1126/science.adm9247>)
- 若在峽灣兩岸各放置能解析 92 秒週期的壓力計，可否分離基本與高階橫向模態，並測試 SWOT 單一剖面何時會把局部坡面當作整體傾斜？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-025-59851-7>) [4](<https://doi.org/10.1126/science.adm9247>)

## 重現研究設計：從圖 3 的四筆已發表觀測摘要核對兩次單事件反演

輸入：同目錄的 figure3_observations.csv 與 seiche_height.py。CSV 依圖 3 數值轉錄。

1. 執行 python3 seiche_height.py。
2. 檢查四次過境日期及圖 3 各欄單位。
3. 依原文取 9 月 17 日和 10 月 12 日，各以當日的坡度除以當日相對地動，誤差欄按地動絕對值換算。
4. 另外用論文間接坡度 2.74 m/km 乘上 2.88 km，並與報告的一位小數精度比對。

基線：兩次單事件最大坡度分別為 1.83 ± 0.59 與 1.37 ± 0.13 m/km。間接估算對應跨岸高差 7.9 m。

診斷：
- 驗證有號量相除的方向、兩次條件誤差及論文的捨入精度。
- 列出另外兩次過境的 R²，演示為何對近零相對地動直接相除會失穩。

交付：
- CC BY 4.0 圖 3 數字的 CSV 轉錄及來源標註。
- 可重算兩次坡度與間接高差的獨立程式。

計算資源：已實跑 Python 3 標準庫程式。四筆圖上觀測摘要在本機，可離線重算。
範圍：從已發表剖面估值與正規化地動核算。全流程還需要 SWOT 像素雲、原始地震波形、儀器校正與貝氏迴歸；本實作亦未重估兩次事件的相對力。
預期用途：九月 1.8343 ± 0.5917、十月 1.3743 ± 0.1266 m/km。已報坡度換得 7.8912 m。

## 已執行的數值核對

由圖 3 觀測摘要核算兩次單事件最大坡度；另以發表的間接坡度及寬度核對 7.9 m。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G07-004/seiche_height.py)

## 本機來源材料

材料清單：sources/global-frontier/G07-004/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [4](<https://doi.org/10.1126/science.adm9247>) 先看原始地震紀錄與橫向力模型怎樣限制訊號的起源。
- [1](<https://doi.org/10.1038/s41467-025-59851-7>) 把圖 3C–F 的有號地動對到 G–J 的同日坡度，再比較兩種九月估計。
- [2](<https://zenodo.org/records/15166491>) 對照 seismic_attribution.ipynb 中到站延遲與各事件的正規化方式。

## 參考文獻

[1] Thomas Monahan, Tianning Tang, Stephen Roberts, Thomas A. A. Adcock. Observations of the seiche that shook the world. 2025. Nature Communications 16，4777，CC BY 4.0. https://doi.org/10.1038/s41467-025-59851-7
DOI: 10.1038/s41467-025-59851-7
查核範圍：核對圖 3C–J 的正規化位移與剖面坡度，以及 PDF 第 1 頁前言、第 4 頁 Discussion 首段與第 5 頁圖 3 後關於相對地震振幅的敘述。

[2] Thomas Monahan. Observations of the seiche that shook the world (replication materials). 2025. 作者封存的 SWOT 與地震處理資料、程式筆記本 v1. https://zenodo.org/records/15166491
DOI: 10.5281/zenodo.15166491
查核範圍：查閱 seismic_attribution.ipynb 的圖 3 波形對時、相對訊號、剖面迴歸與資料篩選程式。

[3] University of Oxford, Department of Engineering Science. First direct observation of the trapped waves that shook the world. 2025. 牛津大學工程科學系研究說明. https://eng.ox.ac.uk/news/first-direct-observation-of-the-trapped-waves-that-shook-the-world
DOI: 未提供
查核範圍：核對作者所屬研究單位，以及團隊如何使用衛星水面影像驗證峽灣振盪。

[4] Kristian Svennevig 等. A rockslide-generated tsunami in a Greenland fjord rang Earth for 9 days. 2024. Science 多團隊地球物理觀測與模擬. https://doi.org/10.1126/science.adm9247
DOI: 10.1126/science.adm9247
查核範圍：核對 2023 年九天窄頻訊號、初始崩塌及以橫向力重現地震訊號的前作。


---

# 相隔 30 公尺的超導電路，如何以百萬次測量檢驗局域性？

Reconstructing a loophole-free superconducting-circuit Bell test

學門：P05, P06, P07
機構：蘇黎世聯邦理工學院（ETH Zurich）
關係：Simon Storz、Andreas Wallraff 等在 ETH Zurich 物理系使用低溫微波連線與超導量子位元進行實驗。
機構 ni2026-022：Simon Storz、Andreas Wallraff 等在 ETH Zurich 物理系使用低溫微波連線與超導量子位元進行實驗。 [1](<https://www.nature.com/articles/s41586-023-05885-0>) [3](<https://ethz.ch/en/news-and-events/eth-news/news/2023/05/entangled-quantum-circuits.html>)
狀態：已由完整 1,048,576 筆事件重算 CHSH 中央值及描述性標準誤
查核：2026-12-01

## 研究問題

如何從四種量測設定各自的同號與異號次數得到 CHSH 統計量？如何把標準誤、允許記憶效應的假設檢定及實驗的因果條件區分開來？

兩端各自由亂數選擇量測基底，所有輪次都保留。從作者公開的百萬筆四欄紀錄，可以重建一個局域模型必須滿足的不等式，並辨明哪些結論還需要時序校準及亂數品質的資訊。

## 前沿意義

以低溫微波將兩個巨觀電路上的量子位元糾纏後，兩端必須在光訊號來得及橫越之前各自選基、完成讀出。此架構亦成為團隊 2026 年實現隨機性放大的實驗基礎。

## 先備理論

- 張量積與二本徵值觀測量
- 條件期望值、抽樣變異數與假設檢定
- 類空分隔及事件時間窗

## 形式系統

```text
S=E₀₀−E₀₁+E₁₀+E₁₁，Eₐᵦ=⟨xy⟩ₐᵦ
```

- a、b∈{0,1} 是兩端各自選擇的測量基底，x、y∈{−1,+1} 是兩端的結果。
- Eₐᵦ 是在給定 a、b 後的相關，S 無單位。

假設：
- 局域虛無模型中，給定共同歷史 λ 後，Alice 的結果不依賴 Bob 的當輪設定，反之亦然。結合設定獨立性才能以同一個 λ 分布比較四項期望值。

四種設定的正負組合讓每組預先指定的局域答案只得 +2 或 −2。量子相關可跨越這個界限。

## 核心理論推導

### 1. 為局域反應指定兩套答案

```text
A₀,A₁,B₀,B₁∈{−1,+1}
```

把共同歷史與局部隨機性都放進 λ。對固定 λ，每端便可列出若本端選 0 或 1 會回傳的兩個答案。 [1](<https://www.nature.com/articles/s41586-023-05885-0>) [4](<https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.23.880>)

成立條件：此表是局域模型的數學表示，每輪實際只測量其中一對。

### 2. 推得局域界限

```text
K=A₀(B₀−B₁)+A₁(B₀+B₁)，|⟨K⟩|≤2
```

B₀ 與 B₁ 若相同，第一項為零。若相反，第二項為零。另一項的絕對值均為 2，取平均仍受 2 約束。 [4](<https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.23.880>) [1](<https://www.nature.com/articles/s41586-023-05885-0>)

成立條件：各設定的 λ 分布相同；若亂數可被預測，需將它納入另一套檢定。

### 3. 說明量子觀測能超過 2 的條件

```text
ℬ²=4I+[A₀,A₁]⊗[B₀,B₁]，‖ℬ‖≤2√2
```

將 K 的變數改為 ±1 的厄米算符並展開平方。每個對易子的算符範數至多為 2。選適合的非對易量測及糾纏態才能逼近量子上界。 [1](<https://www.nature.com/articles/s41586-023-05885-0>) [4](<https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.23.880>)

成立條件：依本文採用的負號位置展開，異端算符作用於不同張量因子。

### 4. 從四種條件計數估計相關

```text
Êₐᵦ=(n₊−n₋)/(n₊+n₋)
```

依 a、b 分組，逐輪相乘 x、y。四組 Ê 依 00、01、10、11 排序為 0.529321、−0.512661、0.499947、0.532795。 [2](<https://doi.org/10.3929/ethz-b-000624026>) [1](<https://www.nature.com/articles/s41586-023-05885-0>)

成立條件：每一輪都有確定的二元輸出，保留所有同號與異號結果。

### 5. 等權加總設定並核算描述性誤差

```text
Ŝ=ΣsₐᵦÊₐᵦ，SE²≈Σ(1−Êₐᵦ²)/(nₐᵦ−1)
```

分別計算每組的樣本均值變異數，再加總四組。每一組設定在 S 中佔相同權重，即使四組出現的次數略有不同。 [2](<https://doi.org/10.3929/ethz-b-000624026>) [1](<https://www.nature.com/articles/s41586-023-05885-0>)

成立條件：這個抽樣標準誤條件於各組樣本數，採組內獨立及組間無共變的近似。

### 6. 把局域界限變成逐輪的獲勝條件

```text
win ⇔ xy=sₐᵦ；均勻、獨立設定下 p_win=1/2+S/8
```

四種設定至少有一種會使局域預設答案落敗，所以理想局域成功率至多 3/4。逐輪累計能用來建立容許設備記憶的尾端界限。 [2](<https://doi.org/10.3929/ethz-b-000624026>) [1](<https://www.nature.com/articles/s41586-023-05885-0>)

成立條件：實際嚴格 p 值還需納入設定可預測性的上限；不能把描述性 SE 的倍數當成這個尾機率。

## 證據與結果

1,048,576 輪共有 796,228 次滿足獲勝條件。依四組設定等權加總得 S=2.074724469，標準誤 0.003339334，取到論文位數為 2.0747±0.0033。 [1](<https://www.nature.com/articles/s41586-023-05885-0>) [2](<https://doi.org/10.3929/ethz-b-000624026>)

證據閱讀範圍：full-text
限制：與論文圓整中央值相差 +0.000024469，標準誤相差 +0.000039334。本項使用的是主測試整批逐輪紀錄。

作者另以容許設備記住過去輪次的檢定，報告局域虛無假設下 p<10⁻¹⁰⁸。 [1](<https://www.nature.com/articles/s41586-023-05885-0>) [3](<https://ethz.ch/en/news-and-events/eth-news/news/2023/05/entangled-quantum-circuits.html>)

證據閱讀範圍：full-text
限制：本地程式核算獲勝次數與 S。因果分隔與亂數校準依賴獨立的硬體證據，此處未重作嚴格 p 值的校準。

## 方法

- 低溫微波波導傳遞糾纏
- 兩端快速亂數選基與單次讀出
- 依設定分層的 CHSH 統計與逐輪遊戲表示

## 未解問題

- 若把逐輪資料依取得順序分塊，如何在預先指定的檢定中區分慢速讀出漂移和真正的設定依賴？若看過資料才選分塊位置，檢定須如何校正？（編輯延伸提案）[2](<https://doi.org/10.3929/ethz-b-000624026>) [1](<https://www.nature.com/articles/s41586-023-05885-0>)
- 在設備記憶與偏置亂數源都可存在時，提高每秒試次或提高每輪違反量，何者對有限樣本的可認證隨機位元數更有效？可對照團隊 2026 年的放大實驗。（編輯延伸提案）[5](<https://www.nature.com/articles/s41586-026-10521-8>) [1](<https://www.nature.com/articles/s41586-023-05885-0>)

## 重現研究設計：從超導貝爾實驗的逐輪四欄資料重建 S

輸入：ETH Research Collection 原始 ZIP 內的 main_dataset_all_events.txt。原欄序為 a,x,b,y。

1. 下載材料清單中的原始 ZIP 與 check_bell.py，放在同一資料夾。
2. 執行 python3 check_bell.py。程式直接逐行讀取壓縮檔，驗證兩個輸入與兩個輸出的合法取值。
3. 依兩端設定分組，以每輪結果乘積的符號分別累計，檢查 4 組合計等於 2²⁰。
4. 從四個比值求 S 與標準誤，檢查論文呈現位數，另記錄不分組的獲勝總數。

基線：Nature 主文最終固定角度的 2.0747±0.0033。

診斷：
- 負號放在 (a,b)=(0,1)，其異號結果是勝局。
- 先在各設定內正規化。直接將所有勝局的觀測比率套入 8p−4，有限樣本時與四組等權估計會有小差異。

交付：
- 每組同號、異號及相關係數
- 總輪數、總勝數、S 與標準誤對論文的差值

計算資源：Python 3 標準函式庫，已離線執行。
範圍：重現主實驗最終統計量與描述性標準誤。光傳播時序、設定的物理隨機性及作者嚴格尾機率另有證據要求。
預期用途：S=2.074724469，SE=0.003339334，796,228 勝。

## 已執行的數值核對

以 Python 3 標準庫從原始 ZIP 重算 1,048,576 筆。S=2.074724469、SE=0.003339334、796,228 勝。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G07-005/check_bell.py)

## 本機來源材料

材料清單：sources/global-frontier/G07-005/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [4](<https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.23.880>) 用四組 ±1 答案親自導出局域界限。
- [1](<https://www.nature.com/articles/s41586-023-05885-0>) 核對本文的符號與實際量測事件的時空定義。
- [2](<https://doi.org/10.3929/ethz-b-000624026>) 逐輪重建統計量，再比較贏局比率。
- [5](<https://www.nature.com/articles/s41586-026-10521-8>) 比較證明非局域性與認證輸出隨機性所需要的假設。

## 參考文獻

[1] Simon Storz, Josua Schär, Anatoly Kulikov, Andreas Wallraff 等. Loophole-free Bell inequality violation with superconducting circuits. 2023. Nature 617, 265–270. https://www.nature.com/articles/s41586-023-05885-0
DOI: 10.1038/s41586-023-05885-0
查核範圍：核對主實驗、基底的符號慣例、讀出事件定義、統計量與尾端檢定。

[2] Simon Storz. Loophole-free Bell inequality violation with superconducting circuits — experimental data. 2023. ETH Research Collection，CC BY 4.0. https://doi.org/10.3929/ethz-b-000624026
DOI: 10.3929/ethz-b-000624026
查核範圍：核對 ETH API 的授權與原始 ZIP 雜湊，由所有事件重新計數。

[3] Felix Würsten, ETH Zurich. Entangled quantum circuits. 2023. ETH Zurich 機構報導. https://ethz.ch/en/news-and-events/eth-news/news/2023/05/entangled-quantum-circuits.html
DOI: 未提供
查核範圍：確認 ETH 團隊、兩端超導電路與 30 公尺低溫連線。

[4] John F. Clauser, Michael A. Horne, Abner Shimony, Richard A. Holt. Proposed Experiment to Test Local Hidden-Variable Theories. 1969. Physical Review Letters 23, 880. https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.23.880
DOI: 10.1103/PhysRevLett.23.880
查核範圍：CHSH 原始提案，用於對照二選一測量與局域相關的界限。

[5] Anatoly Kulikov, Simon Storz, Josua D. Schär 等. Experimental randomness amplification. 2026. Nature 653, 1033–1038. https://www.nature.com/articles/s41586-026-10521-8
DOI: 10.1038/s41586-026-10521-8
查核範圍：團隊後續實驗，確認有偏亂數模型、超導貝爾試驗及隨機性提取三者的關係。


---

# 室溫振動的薄膜，如何讓一束光的噪聲低於散粒噪聲？

Ponderomotive squeezing from a room-temperature membrane in an ultralow-noise cavity

學門：P03, P05, P04
機構：洛桑聯邦理工學院（EPFL）
關係：Guanhao Huang、Alberto Beccari、Nils Johan Engelsen、Tobias Kippenberg 在 EPFL 參與此研究，四人亦署名發布原始量測與分析筆記本。
機構 ni2026-074：Guanhao Huang、Alberto Beccari、Nils Johan Engelsen、Tobias Kippenberg 在 EPFL 參與此研究，四人亦署名發布原始量測與分析筆記本。 [1](<https://www.nature.com/articles/s41586-023-06997-3>) [3](<https://news.epfl.ch/news/a-quantum-leap-at-room-temperature/>)
狀態：已由三條原始光譜重現圖 3d 的壓縮深度，另量出自由衰減核算與圖 1d 標值的差距
查核：2026-12-01

## 研究問題

如何由機械響應生成出射光兩個正交分量的相關，又如何由校準資料判斷實測頻帶的方差低於真空參考？

幾百萬個熱聲子可以與量子光學量測同時存在。研究團隊把薄膜放入低噪聲光腔，利用輻射壓反作用在出射光上建立相關。可從儀器的訊號、散粒噪聲與暗噪聲三條實測頻譜直接算出光學壓縮深度。

## 前沿意義

在室溫的繫結薄膜上，其他機械模態可使熱位移經非線性混頻，污染待測頻帶。團隊利用聲子晶體鏡、薄膜局域模態、特定失諧及單探測器同調量測，同時控制機械損耗、光腔頻率噪聲及非線性讀出。

## 先備理論

- 阻尼諧振子、品質因數與頻域響應
- 光場正交分量與對稱化功率頻譜
- 散粒噪聲、量測反作用與光電流校準

## 形式系統

```text
χₘ(Ω)=[m(Ωₘ²−Ω²−iΓₘΩ)]⁻¹，Sθ=SXX cos²θ+SYY sin²θ+2 Re(SXY) sinθ cosθ
```

- χₘ 將力轉為位移。Ω、Ωₘ、Γₘ 使用角頻率慣例，m 是模態有效質量。
- X、Y 是出射光的振幅與相位正交分量，以散粒噪聲的功率譜為 1；θ 依所選參考軸定義。

假設：
- 工作點附近可線性化；在每個窄頻點使用定態、對稱化頻譜。比較光電流時須使用相容的帶寬、增益與基準。

機械位移把入射振幅漲落寫回光相位；兩個光場分量因此相關。投影到選定角度時，共變項可抵銷部分噪聲。

## 核心理論推導

### 1. 由自由衰減分開能量與振幅

```text
x(t)≈A₀ exp(−Γₘt/2)cos(Ωₘt+φ)，Q=Ωₘ/Γₘ=π fₘτA
```

令外力為零，解弱阻尼運動方程。包絡振幅下降到 1/e 需要 τA=2/Γₘ。若從能量衰減取時間常數，會比振幅壽命短一半。 [1](<https://www.nature.com/articles/s41586-023-06997-3>) [2](<https://zenodo.org/records/10040032>)

成立條件：振幅正比於偵測電壓，該段窗內可用單一指數。

### 2. 估計室溫熱聲子的尺度

```text
n̄th=[exp(ℏΩₘ/kBT)−1]⁻¹≈kBT/(hfₘ)
```

用 293 K、1.16 MHz 得約 5.3×10⁶ 個熱聲子。因此僅僅看見窄共振峰，並不足以推知機械振子接近基態。 [1](<https://www.nature.com/articles/s41586-023-06997-3>)

成立條件：此近似針對與室溫熱浴平衡的模態；條件量測後的占據數需另估。

### 3. 由輻射壓建立振幅與相位的相關

```text
x(Ω)=χₘ(Ω)[Fth(Ω)+Fba(Ω)]，Fba∝Xin，Yout⊃Gx
```

入射光的振幅漲落改變輻射壓，推動薄膜。位移改變光腔共振頻率，進而調變出射光相位。因為同一個 Xin 經過兩條傳遞路徑，產生交叉譜。 [1](<https://www.nature.com/articles/s41586-023-06997-3>)

成立條件：線性化的示意傳遞式；G 含腔響應。在光學彈簧效應顯著時，需使用有效機械響應。

### 4. 找出方差最小的正交分量

```text
Smin=(SXX+SYY)/2−√[((SXX−SYY)/2)²+(Re SXY)²]
```

將兩正交分量的實對稱譜矩陣做正交旋轉。其較小本徵值就是最佳投影的噪聲；低於校準的散粒噪聲 1 即為光學壓縮。 [1](<https://www.nature.com/articles/s41586-023-06997-3>) [2](<https://zenodo.org/records/10040032>)

成立條件：同一個頻率、相同功率譜正規化。不同頻率的最佳角度可以不同。

### 5. 把儀器頻譜換成無單位比值

```text
R(f)=[P訊號(f)−P暗(f)](1+δ)/⟨P散粒−P暗⟩參考窗
```

作者公開筆記本以 1.10–1.20 MHz 的散粒譜扣除探測器背景後取均值，再套用功率依賴校準 δ。選取 1270 mV 設定，以相同頻格逐點扣除暗噪聲。 [1](<https://www.nature.com/articles/s41586-023-06997-3>) [2](<https://zenodo.org/records/10040032>)

成立條件：校準係數依 Fig3/sqz.ipynb；訊號、參考與背景必須對齊頻率軸。

### 6. 由頻帶平均求壓縮深度

```text
D=1−⟨R⟩，D(dB)=−10 log₁₀⟨R⟩
```

在作者程式的 1.1571<f<1.1633 MHz 窗內取 215 個點，得到 ⟨R⟩=0.778096693。先以線性功率平均，再換算百分比與分貝。 [1](<https://www.nature.com/articles/s41586-023-06997-3>) [2](<https://zenodo.org/records/10040032>)

成立條件：文中概述為約 5 kHz 的三個頻帶；這個實際窗口寬 6.2 kHz。D(dB) 取正值表達降噪幅度。

## 證據與結果

35 個量測設定與 3 個圖示頻帶的完整公開掃描中，最低平均比值是 1270 mV 設定的 0.778096693。離線重算此點得 22.190331% 或 1.089664 dB，與圖 3d 的 22.2% 及 1.09 dB 分別相差 −0.009669 個百分點及 −0.000336 dB。 [1](<https://www.nature.com/articles/s41586-023-06997-3>) [2](<https://zenodo.org/records/10040032>)

證據閱讀範圍：full-text
限制：這是特定輸出光場正交分量的功率噪聲。215 點散布給出的條件標準誤只涵蓋頻格變異；本次沒有獨立重建論文所報的不確定度。

圖 1d 的自由衰減另有可核對的差距。採作者筆記本 t<200 s 的 6,867 筆樣本擬合，振幅壽命為 52.528312 s。將標頭的驅動頻率 1,161,339.1 Hz 作為模態頻率，得 Q=1.91647×10⁸，比圖標 1.82×10⁸ 高約 5.30%。 [1](<https://www.nature.com/articles/s41586-023-06997-3>) [2](<https://zenodo.org/records/10040032>)

證據閱讀範圍：full-text
限制：作者筆記本擬合包絡，圖上的 1.82 則直接寫入文字。驅動頻率近似模態頻率是本次選擇，這份程式未說明圖標採用的頻率或另一種估計方式；差距不影響三條獨立光譜的壓縮核算。

## 方法

- 聲子晶體與軟夾持薄膜隔離局域模態
- 單探測器同調量測及散粒噪聲校準
- 自由衰減斜率擬合與多頻帶光譜平均

## 未解問題

- 以獨立的頻率追蹤紀錄配對自由衰減段，能否解釋圖示 Q 與由驅動頻率估算的 Q 相差約 5.30%？若以接近噪聲地板的後段樣本擬合，時間窗如何影響估計？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-023-06997-3>) [2](<https://zenodo.org/records/10040032>)
- 若同時量測雙同調旁帶不對稱與輸出壓縮，如何利用兩者對偵測增益、熱噪聲與光學反作用的不同依賴，辨識室溫下的機械占據數？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-023-06997-3>) [4](<https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.134.073602>)

## 重現研究設計：分別核算輸出光的壓縮深度與薄膜的機械衰減

輸入：Zenodo v1 的 Fig3/data/1270mV.txt、1270mV_SN.txt、Detector_gain3.txt 與 Fig1/mechanical ring down.txt；後者在本庫改名 ringdown.txt，內容未變。

1. 將材料清單的四份量測檔與 check_ringdown.py 放同一資料夾，執行 python3 check_ringdown.py。
2. 圖 1d 取 t<200 s，對 ln(振幅) 等權線性擬合，由負斜率取壽命並代入儀器驅動頻率。
3. 圖 3d 對齊三個檔的頻率，依作者校準係數從訊號扣除暗噪聲，再用獨立的散粒參考正規化。
4. 在 1.1571–1.1633 MHz 開區間平均 R，以 −10 log₁₀R 換算壓縮分貝，對照圖 3d。要重掃 35 個設定可從原始 ZIP 讀取 Fig3/sqz.ipynb 的設定清單及三個繪圖頻帶。

基線：圖 3d 報告 22.2(3)%、1.09(1) dB；圖 1d 標示 Q=1.82×10⁸。

診斷：
- 散粒基準和暗噪聲是不同的獨立量測；三條頻率軸與長度必須一致。
- 頻譜給的是功率密度。以 20 log₁₀R 換算會把分貝數放大一倍。
- 振幅壽命 τA 轉換為 Q 時使用 π fₘτA；程式檢查資料斜率所得數值並另列圖標差值。

交付：
- 輸出頻帶平均、分貝值及與論文的差值
- 衰減窗期、樣本數、振幅壽命及獨立 Q 估值

計算資源：Python 3 標準函式庫，已離線執行。
範圍：已由完整 ZIP 搜尋 105 組設定／頻帶組合；隨頁保留最低點使用的三條原始光譜與完整衰減軌跡。局部程式離線重算該點及 Q 的差距。
預期用途：壓縮 22.190331%、1.089664 dB。衰減 Q=191,647,152，與圖 1d 標值相差 +9,647,152。

## 已執行的數值核對

由三條頻譜的 215 個頻點重算 22.190331%（1.089664 dB）壓縮；由 6,867 個振幅點另得 Q=1.91647×10⁸，表列與圖 1d 標值之差。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G07-006/check_ringdown.py)

## 本機來源材料

材料清單：sources/global-frontier/G07-006/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://www.nature.com/articles/s41586-023-06997-3>) 先辨認圖 1d 的機械振幅及圖 3d 的光學噪聲各量到什麼。
- [2](<https://zenodo.org/records/10040032>) 逐項核對兩張圖的儀器資料、實際擬合窗與標籤。
- [4](<https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.134.073602>) 把光場方差問題連到可獨立測定機械占據的旁帶觀測量。

## 參考文獻

[1] Guanhao Huang, Alberto Beccari, Nils Johan Engelsen, Tobias J. Kippenberg. Room-temperature quantum optomechanics using an ultralow noise cavity. 2024. Nature 626, 512–516. https://www.nature.com/articles/s41586-023-06997-3
DOI: 10.1038/s41586-023-06997-3
查核範圍：核對圖 1d 與 3d、熱浴占據、噪聲校準、光場量測及機構隸屬。

[2] Guanhao Huang, Alberto Beccari, Nils Johan Engelsen, Tobias Kippenberg. Data set for “Room-temperature quantum optomechanics using an ultra-low noise cavity”. 2024. Zenodo v1，CC BY 4.0，含原始資料與處理程式. https://zenodo.org/records/10040032
DOI: 10.5281/zenodo.10040032
查核範圍：已核對整包 MD5、圖 1 與圖 3 筆記本、原始譜窗及頻率標頭。

[3] EPFL. A “quantum leap” at room temperature. 2024. EPFL 機構報導. https://news.epfl.ch/news/a-quantum-leap-at-room-temperature/
DOI: 未提供
查核範圍：核對薄膜與聲子晶體反射鏡、作者實驗室與室溫實驗背景。

[4] Yi Xia, Guanhao Huang, Alberto Beccari 等. Motional Sideband Asymmetry of a Solid-State Mechanical Resonator at Room Temperature. 2025. Physical Review Letters 134, 073602. https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.134.073602
DOI: 10.1103/PhysRevLett.134.073602
查核範圍：EPFL 後續研究，以雙同調偵測觀察運動旁帶不對稱。作為延伸研究問題的出處。


---

# 二十個紅三角形，為什麼沒有一本兩頁的紅書？

Verifying explicit critical colourings for book Ramsey numbers

學門：M08, M02
機構：加州大學聖地牙哥分校（UC San Diego）
關係：William J. Wesley 以 UC San Diego 作者身分發表書圖的 Ramsey 數研究，並公開臨界圖及求解器輸入。
機構 ni2026-038：作者稿與 CanaDAM 報告均署名 UC San Diego。 [2](<https://arxiv.org/html/2410.03625v2>) [4](<https://mathweb.ucsd.edu/~wjwesley/publications.html>) [5](<https://cs.curtisbright.com/talks/cam/Canadam_talk.pdf>)
狀態：已逐邊驗證三個下界，並完整檢查第一張圖加入一個頂點的所有延伸。
查核：2026-12-01

## 研究問題

如何從圖的鄰接矩陣驗證 R(B₂,B₈)≥21，並判斷這個染色是否能再加一個頂點？

書圖由共用同一條邊的三角形構成。Wesley 公開了三個能同時避開紅書與藍書的染色。逐條邊數共同鄰居，可以用很小的計算驗證三個存在性證明，再追問把下界變成等號還缺什麼。

## 前沿意義

Ramsey 數的精確值需要兼顧存在與必然。作者把 SAT 搜尋、對稱性與可攜的圖證書結合，讓找到例子與檢查例子成為兩個可獨立查核的數學步驟。

## 先備理論

- 無向圖的鄰接矩陣與補圖
- 子圖、同構及頂點重標記
- 存在量詞、全稱量詞與反例

## 形式系統

```text
cᵣ(u,v)=(A²)ᵤᵥ，cᵦ(u,v)=[(J−I−A)²]ᵤᵥ
```

- A 是紅邊的 0–1 鄰接矩陣，J 是全一矩陣，I 是單位矩陣。
- Bₛ 由 s 個共用一條書脊邊的三角形組成，c 是同色共同鄰居數。

假設：
- 完全圖的每條無向邊恰有紅藍一色，無自環。書圖按一般子圖嵌入，容許書頁之間另有邊。

固定書脊之後，每個同色共同鄰居正好對應一頁。在全部同色邊中取最大值，便得到染色中最大的同色書。

## 核心理論推導

### 1. 固定書脊，將嵌入改寫為共同鄰居

```text
cᵣ(u,v)=Σw Aᵤw Awᵥ
```

一個頂點 w 能成為紅頁，恰在 uw、vw 都是紅邊時成立。若 uv 本身為藍色，這個紅共同鄰居數不能當作紅書的頁數。 [1](<https://doi.org/10.1016/j.disc.2025.114913>) [2](<https://arxiv.org/html/2410.03625v2>)

成立條件：u≠v 且紅書須先選紅邊。

### 2. 對藍邊做容斥

```text
cᵦ(u,v)=N−2−dᵣ(u)−dᵣ(v)+cᵣ(u,v)
```

在其餘 N−2 個頂點中，扣除連著任一紅邊的頂點。兩端都連紅邊的頂點被扣兩次，需加回一次。 [2](<https://arxiv.org/html/2410.03625v2>)

成立條件：公式限於 uv 為藍邊，故兩個紅鄰居集合均不含 u、v。

### 3. 掃過二十頂點圖的所有書脊

```text
max cᵣ=1，max cᵦ=7，C(20,2)=190
```

公開矩陣指定 75 條紅邊與 115 條藍邊。逐邊掃描顯示沒有紅邊能作兩頁書脊，也沒有藍邊能作八頁書脊，因此 20 頂點仍可避開兩者。 [1](<https://doi.org/10.1016/j.disc.2025.114913>) [2](<https://arxiv.org/html/2410.03625v2>)

成立條件：取附錄 A 第一張顯式矩陣，1 表示紅邊。

### 4. 用三角形總數交叉核對

```text
3Tmono=Σe c色(e)；2[C(N,3)−Tmono]=Σv dᵣ(v)dᵦ(v)
```

每個單色三角形在三條邊各被數一次。每個混色三角形恰有兩個頂點同時接到一紅一藍，因此右側每次數到它兩次。20 頂點圖得到 20 個紅三角形、260 個藍三角形。 [2](<https://arxiv.org/html/2410.03625v2>) [1](<https://doi.org/10.1016/j.disc.2025.114913>)

成立條件：共同鄰居與度數各自從同一張圖獨立計數。

### 5. 檢查能否加上第二十一個頂點

```text
舊書脊已達上限 ⇒ 新點不能以同色連到它的兩端
```

新頂點共有 20 條待染色的邊。遞迴嘗試兩色，一旦使舊書脊多出禁用的一頁，就排除整支。到達葉節點時，再逐條檢查所有以新點為端點的書脊。這張圖有零種合格延伸。 [2](<https://arxiv.org/html/2410.03625v2>) [5](<https://cs.curtisbright.com/talks/cam/Canadam_talk.pdf>)

成立條件：保留舊圖所有邊的顏色，至多檢查 2²⁰ 種選擇，剪枝只丟棄已違反條件的選擇。

### 6. 釐清上界依賴的全體分類

```text
若所有 20 點可行圖同構，且其延伸數為零，則 R(B₂,B₈)≤21
```

假如有 21 點可行圖，刪去任一點便得到 20 點可行圖。作者對 20 點的同構類分類只有一類，它就必須是已檢查圖的一種延伸，產生矛盾。結合存在的 20 點圖，得到 21。 [1](<https://doi.org/10.1016/j.disc.2025.114913>) [2](<https://arxiv.org/html/2410.03625v2>) [3](<https://github.com/wjwesley/Ramsey-constructions>)

成立條件：此步使用原文的完整分類；本站只重跑單張圖的延伸測試。

## 證據與結果

附錄三個圖在 20、21、24 個頂點上的紅書都至多一頁，藍書分別至多 7、8、9 頁。因而 R(B₂,B₈)、R(B₂,B₉)、R(B₂,B₁₀) 的下界依序為 21、22、25。 [1](<https://doi.org/10.1016/j.disc.2025.114913>) [2](<https://arxiv.org/html/2410.03625v2>)

證據閱讀範圍：full-text
限制：有限證書各證明存在一種染色。原文表一另外給出三個精確值。

二十頂點的證書含 20 個紅三角形，但任兩個紅三角形不能共邊。為此圖加入一個頂點的所有合法染色數為零。 [1](<https://doi.org/10.1016/j.disc.2025.114913>) [2](<https://arxiv.org/html/2410.03625v2>)

證據閱讀範圍：full-text
限制：本次加入一點的完整搜尋僅針對這一張圖。其他 20 點圖均屬同一同構類，引用作者定理四。

## 方法

- 將附錄 A 的三個矩陣轉為 0–1 文字檔，保存原頂點順序。
- 對每條邊掃描其餘頂點，並以紅藍度數雙重計數查核。
- 新頂點逐邊染色，利用達到頁數上限的書脊剪枝。

## 未解問題

- 對 21 點 (B₂,B₉) 的 72 個臨界同構類，哪些度序列或達到上限的書脊分布最能預測延伸搜尋的成本？（編輯延伸提案）[1](<https://doi.org/10.1016/j.disc.2025.114913>) [3](<https://github.com/wjwesley/Ramsey-constructions>)
- 能否以小型、可獨立檢查的約束子集證明每個臨界類都不可延伸，並比較證書長度與完整 SAT 枚舉？（編輯延伸提案）[1](<https://doi.org/10.1016/j.disc.2025.114913>) [2](<https://arxiv.org/html/2410.03625v2>) [3](<https://github.com/wjwesley/Ramsey-constructions>)

## 重現研究設計：從作者三張鄰接矩陣逐邊驗證書圖

輸入：作者稿 v2 附錄 A 的三個顯式矩陣，依序為 20×20、21×21 與 24×24。

1. 取得本頁三個矩陣與 check_books.py，放在同一資料夾。
2. 執行 python3 check_books.py。程式先檢查尺寸、二元值、對稱及零對角線。
3. 對 190、210、276 條候選書脊求各色最大頁數，並用度數恆等式核對三角形總數。
4. 對第一個圖逐邊加入新頂點，檢查滿頁書脊與所有新增書脊，將延伸數與零比較。

基線：原文定理三表一、定理四與附錄 A 所列三個構造。

診斷：
- 對藍邊排除兩端點，防止把對角線的零當藍色自環。
- 以顏色內三角形頁數總和除三，再和度數雙重計數核對。

交付：
- 三個帶有作者、授權和 SHA-256 的矩陣
- 離線程式與每例的最大頁數、三角形數、Ramsey 下界

計算資源：Python 3 標準函式庫，可離線執行。
範圍：重算三個下界與一張圖的不可延伸性。完整同構類分類及通用上界引用原文。
預期用途：最大紅／藍頁數依序為 1／7、1／8、1／9，第一個證書的合法單點延伸數為 0。

## 已執行的數值核對

由三個原文矩陣重得下界 21、22、25。20 頂點圖含 20 個紅三角形，每條紅邊至多一頁，新增一點的合法延伸數為 0。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G07-007/check_books.py)

## 本機來源材料

材料清單：sources/global-frontier/G07-007/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [5](<https://cs.curtisbright.com/talks/cam/Canadam_talk.pdf>) 先看兩色染邊與書脊的定義。
- [2](<https://arxiv.org/html/2410.03625v2>) 在附錄 A 找到三個矩陣，逐邊核對。
- [1](<https://doi.org/10.1016/j.disc.2025.114913>) 對照定理三與四，檢查每個精確值額外用到的依據。
- [3](<https://github.com/wjwesley/Ramsey-constructions>) 比較矩陣與 graph6 表示，追查臨界圖及完整枚舉。

## 參考文獻

[1] William J. Wesley. Lower bounds for book Ramsey numbers. 2026. Discrete Mathematics 349(5), 114913，2026 年 5 月卷期. https://doi.org/10.1016/j.disc.2025.114913
DOI: 10.1016/j.disc.2025.114913
查核範圍：核對定理三表一的數值、書圖定義與定理四的同構類計數。

[2] William J. Wesley. Lower Bounds for Book Ramsey Numbers. 2025. arXiv 作者稿 v2，CC BY 4.0. https://arxiv.org/html/2410.03625v2
DOI: 10.48550/arXiv.2410.03625
查核範圍：查閱附錄 A 並擷取全部三個顯式鄰接矩陣，核對構造及上下界的區分。

[3] William J. Wesley. Ramsey constructions. 2026. 作者研究程式庫及建構資料，日期為 README 所標更新日. https://github.com/wjwesley/Ramsey-constructions
DOI: 未提供
查核範圍：核對 README 的圖編碼規則，以及 BookCriticalGraphs 與 BookCNFs+IPs 目錄。

[4] William J. Wesley. William J. Wesley — Publications. 頁面未標年份. UC San Diego 作者著作目錄. https://mathweb.ucsd.edu/~wjwesley/publications.html
DOI: 未提供
查核範圍：核對作者及研究題目。該頁列為投稿中，正式出版狀態依期刊。

[5] William J. Wesley. Computational bounds for book Ramsey numbers. 2025. CanaDAM 作者報告. https://cs.curtisbright.com/talks/cam/Canadam_talk.pdf
DOI: 未提供
查核範圍：核對簡報署名、書圖 Ramsey 數定義及上下界搜尋方式。


---

# NGC 6505 的愛因斯坦環能秤出多少暗物質？

Aperture mass and stellar–dark matter degeneracy in Euclid’s NGC 6505 lens

學門：E05, P06, X01
機構：義大利國家天文物理研究所（INAF）與 Euclid 合作團隊
關係：本論文由馬普天文物理研究所 C. M. O’Riordan 領銜。聯名作者 M. Castellano 隸屬 INAF 羅馬天文臺，G. Castignani 隸屬 INAF 波隆那天文物理與太空科學觀測站。發現者 B. Altieri 任職歐洲太空總署。
機構 ni2026-415：本論文由馬普天文物理研究所 C. M. O’Riordan 領銜。聯名作者 M. Castellano 隸屬 INAF 羅馬天文臺，G. Castignani 隸屬 INAF 波隆那天文物理與太空科學觀測站。發現者 B. Altieri 任職歐洲太空總署。 [1](<https://doi.org/10.1051/0004-6361/202453014>) [3](<https://www.media.inaf.it/2025/02/10/anello-einstein-euclid/>)
狀態：已由作者刊載的角半徑、紅移與五組模型值重算投影質量及半徑穩定度
查核：2026-12-01

## 研究問題

從環的角大小與前後景紅移，可以約束哪一個質量？如何辨認暗物質占比引入的額外模型假設？

Euclid 在一個近鄰橢圓星系中央發現背景星系的四個亮像與完整光環。改動透鏡模型的外剪切、星團與多極項後，半徑在五組擬合間僅相差千分之幾。要把圈內質量再分給恆星與暗物質，作者加入光譜測得的恆星速度彌散及星族測光。

## 前沿意義

同一角半徑同時約束總投影質量與引力場模型，中心星族的質光比、暗暈密度與軌道各向異性卻能互相補償。高訊雜比的影像可用來比較多種形狀模型的穩定程度。

## 先備理論

- 薄透鏡方程與投影質量
- 平坦宇宙中的角直徑距離
- 星族質光比與恆星動力學

## 形式系統

```text
M₂ᴰ(<R_E)=πR_E²Σcrit=(c²/4G) θ_E² D_d D_s/D_ds
```

- θ_E 以弧度計，R_E=D_d θ_E。D_d、D_s、D_ds 分別是觀測者至透鏡、觀測者至源、透鏡至源的角直徑距離。
- M₂ᴰ 是投影圓柱口徑內的總質量，Σcrit 是將背景光聚焦成環所需的臨界面密度。

假設：
- 單一透鏡平面、對準近似與圓對稱口徑。圓化角半徑用於獨立估算，實際影像模型允許橢圓與角向結構。

幾何給出總引力質量。把它拆成恆星與暗物質時，需要速度或星族光譜等額外觀測。

## 核心理論推導

### 1. 分清楚透鏡與背景源

```text
θ_E=2.500″；z_d≈0.042，z_s=0.4058
```

Euclid 可見光影像提供成像位置。Keck 的積分視場光譜用背景星系的吸收線決定源紅移，使同一視線上的兩個星系可區分。 [1](<https://doi.org/10.1051/0004-6361/202453014>) [2](<https://arxiv.org/html/2502.06505v1>)

成立條件：由跨波段資料辨識同一組多重像，前景光須先扣除。

### 2. 用幾何距離因子折算光線偏折

```text
χ(z)=(c/H₀)∫₀ᶻ[Ωₘ(1+u)³+1−Ωₘ]⁻¹ᐟ²du；D_ds=(χ_s−χ_d)/(1+z_s)
```

平坦宇宙的共動距離可相減，角直徑距離的分母則取光源端伸展因子。D_ds 直接用 D_s−D_d 取代會改變質量。 [2](<https://arxiv.org/html/2502.06505v1>) [4](<https://arxiv.org/abs/1502.01589>)

成立條件：採論文 H₀=67.8 km s⁻¹ Mpc⁻¹、Ωₘ=0.308，忽略此低紅移範圍的輻射成分。

### 3. 消去未知的偏折角

```text
β=θ−(D_ds/D_s)4GM₂ᴰ(<D_dθ)/(c²D_dθ)；β=0
```

將近同軸的源放在 β=0，角半徑平方便正比於投影圈內總質量。這一步仍容許恆星及暗物質共同產生偏折。 [1](<https://doi.org/10.1051/0004-6361/202453014>) [2](<https://arxiv.org/html/2502.06505v1>)

成立條件：單一平面與圓對稱薄透鏡。角位置用弧度，對橢圓實例採圓化估算。

### 4. 把環角度換成可檢驗的質量

```text
R_E=D_dθ_E；M_E=(c²/4G)θ_E²D_dD_s/D_ds
```

將角秒轉弧度，代入兩個紅移，以辛普森積分重算得到 2.13904 kpc 與 1.527989×10¹¹ 個太陽質量，對上原文取位的 2.1 與 1.53×10¹¹。 [1](<https://doi.org/10.1051/0004-6361/202453014>) [2](<https://arxiv.org/html/2502.06505v1>) [4](<https://arxiv.org/abs/1502.01589>)

成立條件：以摘要近似 z_d=0.042 計算，質量是投影值。

### 5. 診斷模型形狀與量測尺度的穩定性

```text
(max θ_E−min θ_E)/2.500″=(2.503−2.496)/2.500=0.0028
```

五個模型加入不同的外剪切、四階多極項或球狀星團。半徑範圍只占 0.28%，同一表內冪律斜率卻由 1.97 變至 2.33，顯示對模型細節的敏感度不同。 [2](<https://arxiv.org/html/2502.06505v1>)

成立條件：只比較文內這五個模型的最佳值。跨度不能當成完整系統誤差或統計信賴區間。

### 6. 引入恆星動力學來分配總質量

```text
f_DM=1−M★/M_E；α_IMF=M★,model/M★,Chabrier
```

作者將 DESI 口徑內的速度彌散 303±15 km/s 與透鏡約束結合，在暗暈與軌道模型下估出 M★ 約 1.36×10¹¹ 個太陽質量。除以上一步的總量，暗物質分率約 11%。 [1](<https://doi.org/10.1051/0004-6361/202453014>) [2](<https://arxiv.org/html/2502.06505v1>)

成立條件：需要恆星質光比、軌道各向異性與暗暈剖面的假設。取位後的中央值比例只作核對。

## 證據與結果

Euclid 合作團隊報告環半徑約 2.5 角秒，對應約 2.1 kpc。透鏡與恆星運動的聯合模型給出圈內暗物質分率 11.1%，下、上誤差分別為 3.5 與 5.4 個百分點。 [1](<https://doi.org/10.1051/0004-6361/202453014>) [2](<https://arxiv.org/html/2502.06505v1>)

證據閱讀範圍：full-text
限制：分率屬星系中心的投影口徑。整個暗暈質量及其他星系的分率需要另行測定。

離線積分重算圈內總量為 1.527989×10¹¹ 個太陽質量。若改用文中討論的本動修正中心值 z_d=0.041，同一角半徑下得到 1.488896×10¹¹。 [2](<https://arxiv.org/html/2502.06505v1>) [4](<https://arxiv.org/abs/1502.01589>)

證據閱讀範圍：full-text
限制：兩者是不同紅移假設的敏感度算例。作者的角向質量模型與完整後驗需要影像及光譜再擬合。

## 方法

- 廣義相對論的薄透鏡近似
- 角直徑距離數值積分
- 透鏡與口徑速度彌散的聯合約束

## 未解問題

- 以空間解析的速度彌散剖面取代單孔徑的 303 km/s 後，軌道各向異性與恆星質光比的共變異會縮小多少？（編輯延伸提案）[1](<https://doi.org/10.1051/0004-6361/202453014>) [2](<https://arxiv.org/html/2502.06505v1>)
- 若加入沿視線的額外面密度，哪些外部資料最能打破質量片退化，讓圈內暗物質分率的誤差可分項估計？（編輯延伸提案）[1](<https://doi.org/10.1051/0004-6361/202453014>) [2](<https://arxiv.org/html/2502.06505v1>)

## 重現研究設計：逐步積分幾何距離並檢查五種透鏡模型

輸入：腳本內存作者刊載的紅移、五項環半徑與模型恆星質量。

1. 將 2.500 角秒換算成弧度。
2. 數值積分得到透鏡與光源的共動距離，換算三種角直徑距離。
3. 執行 python3 check_lens.py，對照幾何總量與原文。
4. 讀出五模型跨度與本動紅移改變所產生的差額。

基線：原文表 2 與第 3.5 節的圈內質量。

診斷：
- 角單位及距離定義。
- 比較 z_d=0.042 與 0.041，保留兩結果。

交付：
- 自寫積分程式。
- 物理半徑、圓化質量與五模型跨度。

計算資源：已用 Python 3 標準函式庫離線執行。
範圍：由刊載數值重算透鏡幾何與分率。影像反演、速度光譜與 Jeans 後驗均在此核算範圍之外。
預期用途：2.13904 kpc，1.527989×10¹¹ 個太陽質量，模型角半徑全距 0.280%。

## 已執行的數值核對

依刊載的紅移與角半徑算得 2.13904 kpc 及 1.527989×10¹¹ 個太陽質量，與原文取位值一致。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G06-001/check_lens.py)

## 本機來源材料

材料清單：sources/global-frontier/G06-001/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1051/0004-6361/202453014>) 先辨認角半徑、總質量與成分分率的觀測差異。
- [2](<https://arxiv.org/html/2502.06505v1>) 閱讀表 2 與第 3.5、4.2 節。
- [4](<https://arxiv.org/abs/1502.01589>) 核對用於距離計算的宇宙學參數。
- [3](<https://www.media.inaf.it/2025/02/10/anello-einstein-euclid/>) 瞭解任務發現過程與合作機構。

## 參考文獻

[1] C. M. O’Riordan, L. J. Oldham, Euclid Collaboration. Euclid: A complete Einstein ring in NGC 6505. 2025. Astronomy & Astrophysics 694, A145. https://doi.org/10.1051/0004-6361/202453014
DOI: 10.1051/0004-6361/202453014
查核範圍：核對出版紀錄與摘要的環半徑、光譜結果與中央暗物質分率。

[2] C. M. O’Riordan, L. J. Oldham, Euclid Collaboration. Euclid: A complete Einstein ring in NGC 6505. 2025. 作者全文 v1，2025-02-10. https://arxiv.org/html/2502.06505v1
DOI: 10.48550/arXiv.2502.06505
查核範圍：查閱作者隸屬、表 2 五種透鏡模型、3.3–3.5 節與 4.2 節的距離和本動速度討論。

[3] Media INAF. Un anello perfetto per Euclid. 2025. INAF 機構報導. https://www.media.inaf.it/2025/02/10/anello-einstein-euclid/
DOI: 未提供
查核範圍：核對 Euclid 團隊、發現者及合著者 Giulia Despali 對中央暗物質分率的說明。

[4] Planck Collaboration. Planck 2015 results. XIII. Cosmological parameters. 2016. Astronomy & Astrophysics 594, A13. https://arxiv.org/abs/1502.01589
DOI: 10.1051/0004-6361/201525830
查核範圍：核對本研究採用的 H₀ 與物質密度 Ωₘ 的數值來源。


---

# 量到 3,504 個事件，為何 CUORE 仍只給出無微中子雙貝塔衰變的半衰期下限？

Reintegrating the CUORE decay-rate posterior and the signal–background distinction

學門：P08, X01, X06
機構：義大利國家核物理研究所（INFN）／CUORE 合作團隊
關係：CUORE 設於 INFN 大薩索國家實驗室。合著者 Carlo Bucci 任職該實驗室，並列為這次公開資料的作者之一。物理結果由跨國 CUORE 合作團隊發表。
機構 ni2026-056：CUORE 設於 INFN 大薩索國家實驗室。合著者 Carlo Bucci 任職該實驗室，並列為這次公開資料的作者之一。物理結果由跨國 CUORE 合作團隊發表。 [1](<https://doi.org/10.1126/science.adp6474>) [4](<https://www.infn.it/en/new-results-on-the-majorana-neutrino-thanks-to-a-noise-cancelling-algorithm/>)
狀態：從作者公開圖 4 與圖 S4 資料重現區間事件數與 90% 半衰期下限
查核：2026-12-01

## 研究問題

如何從全能量區的事件數，走到對特定衰變通道的界限？反轉衰變率時，為何上限成為半衰期下限？

兩噸年碲氧化物資料在選定能區出現 3,504 個事件。作者用連續本底、鈷背景峰與假設的碲訊號峰共同解釋能譜，將剩餘的訊號率資訊轉成單側半衰期界限。公開圖表資料讓讀者可獨立求出後驗的第 90 百分位。

## 前沿意義

極弱訊號搜索同時面對非負的物理邊界、相鄰背景峰與量熱器間的效率差異。資料支持的界限要在指定分析模型與可信度下解讀。

## 先備理論

- 指數衰變與半衰期
- 延伸卜瓦松概似與混合能譜
- 後驗分布、分位數與干擾參數

## 形式系統

```text
∫₀^Γ₉₀ p(Γ|D)dΓ=0.90，T₁/₂,lower=ln(2)/Γ₉₀
```

- Γ 為每個碲-130 核每年的假設衰變率，D 為能譜觀測。
- Γ₉₀ 為非負率後驗的 90% 分位數；T₁/₂ 表示物理半衰期。

假設：
- 後驗沿用合作組對本底、響應、校正與效率所設定的模型及先驗。公開的直方圖內採線性累積插值。

後驗的九成機率落在上界以下。半衰期與率成反比，對應同一塊機率的界限方向倒轉。

## 核心理論推導

### 1. 定義被搜索的峰

```text
¹³⁰Te → ¹³⁰Xe + 2e⁻，E₁+E₂≈Qββ=2527.5 keV
```

若此通道存在且能量全留在單顆晶體，兩電子的能量總和集中在 Q 值附近。漏出的能量與量能解析度會改變實驗看到的形狀。 [1](<https://doi.org/10.1126/science.adp6474>) [2](<https://arxiv.org/html/2404.04453v2>) [5](<https://doi.org/10.1140/epjc/s10052-026-16350-3>)

成立條件：電子動能總和近似忽略子核反衝；響應函數仍須由校正資料取得。

### 2. 把同位素曝露量換成訊號計數

```text
s=Γ ε N_A 𝓔₁₃₀/M₁₃₀
```

𝓔₁₃₀ 是碲-130 質量乘量測時間，除以摩爾質量再乘亞佛加厥常數即為可供衰變的核數年，效率 ε 把物理衰變換成可接受事件。2039.0 kg·yr 的 TeO₂ 對應 567.0 kg·yr 的碲-130。 [2](<https://arxiv.org/html/2404.04453v2>) [5](<https://doi.org/10.1140/epjc/s10052-026-16350-3>)

成立條件：各晶體與資料期實際分開處理，各自有曝露和效率。摩爾質量須與曝露的質量單位相容。

### 3. 以三種強度寫出事件能譜

```text
λ(E)=s f₀ν(E)+c f_Co(E)+b/ΔE
```

在 2465–2575 keV 的擬合能區內，連續本底與 2505.7 keV 的鈷-60 和峰皆可產生事件。三個係數分別代表各成分在選定範圍內的期望數。 [2](<https://arxiv.org/html/2404.04453v2>) [3](<https://doi.org/10.5281/zenodo.15742646>)

成立條件：峰的響應經量能校準，各 f 對所用範圍作相容的歸一化。

### 4. 同時利用總數與事件位置

```text
ℒ ∝ exp[−(s+c+b)] ∏ᵢ λ(Eᵢ)
```

若只相加 44 個圖表箱，可得 3,504 個事件，卻犧牲能量位置與所屬晶體資訊。作者的未分箱延伸概似還能判斷事件在 Q 值處或本底處較合理。 [2](<https://arxiv.org/html/2404.04453v2>) [3](<https://doi.org/10.5281/zenodo.15742646>)

成立條件：條件於模型參數，各事件服從卜瓦松點過程。完整模型依資料期及量熱器組合，再處理干擾參數。

### 5. 由公開後驗推回率的上界

```text
F(Γ₉₀)=Σⱼ<k pⱼ + t pₖ = 0.90 Σⱼpⱼ
```

讀取圖 S4 的 5,000 個等寬箱，未指定的 ROOT 箱取零。累加到第 90 百分位所在箱，再假設箱內均勻線性插值得 Γ₉₀=1.994887×10⁻²⁶ yr⁻¹。 [2](<https://arxiv.org/html/2404.04453v2>) [3](<https://doi.org/10.5281/zenodo.15742646>)

成立條件：此積分使用合作組已邊際化的後驗。箱內精細形狀不能從公開箱值恢復。

### 6. 將率的上界反轉成時間下界

```text
N(t)/N(0)=exp(−Γt)；T₁/₂=ln(2)/Γ
```

半衰期是數量降為一半的時間，因而分子帶 ln(2)。用未先行取整的第 90 百分位換算，得到 3.474618×10²⁵ 年，取兩位有效數字即 3.5×10²⁵ 年。 [1](<https://doi.org/10.1126/science.adp6474>) [2](<https://arxiv.org/html/2404.04453v2>) [3](<https://doi.org/10.5281/zenodo.15742646>)

成立條件：此為貝氏 90% 單側可信界限。轉換沿用同一率後驗，沒有另設半衰期的均勻先驗。

## 證據與結果

合作組在約 2 噸年 TeO₂ 曝露下給出碲-130 無微中子雙貝塔衰變半衰期 T₁/₂>3.5×10²⁵ 年的 90% 貝氏可信下限。 [1](<https://doi.org/10.1126/science.adp6474>) [2](<https://arxiv.org/html/2404.04453v2>)

證據閱讀範圍：full-text
限制：資料沒有給出該通道的顯著證據。這是一個特定核種與通道的限制，轉為微中子質量還要指定機制與核矩陣元素。

從作者圖 4 的 44 箱重得 3,504 件；圖 S4 的後驗箱和為 0.999999988，積分給 Γ₉₀=1.994887×10⁻²⁶ yr⁻¹ 與 T 下限 3.474618×10²⁵ 年。 [2](<https://arxiv.org/html/2404.04453v2>) [3](<https://doi.org/10.5281/zenodo.15742646>)

證據閱讀範圍：full-text
限制：已重現公開圖表可檢驗的計數與分位數。脈衝重建、晶體個別校正及未分箱模型取樣需要更早階段的輸入。

## 方法

- 低溫熱量測定與能譜校正
- 按資料期與晶體作未分箱能譜擬合
- 數值積分公開的邊際後驗

## 未解問題

- 若放寬 Q 值附近連續本底的平坦假設，哪種控制能區或獨立資料能限制斜率和訊號峰的退化？（編輯延伸提案）[2](<https://arxiv.org/html/2404.04453v2>) [5](<https://doi.org/10.1140/epjc/s10052-026-16350-3>)
- 若再降低每顆晶體的能量解析寬度，靈敏度改善將有多少來自縮小本底窗，又有多少來自鑑別鈷峰尾端？（編輯延伸提案）[2](<https://arxiv.org/html/2404.04453v2>) [3](<https://doi.org/10.5281/zenodo.15742646>)

## 重現研究設計：由 CUORE 發布的 ROOT 箱值擷取 90% 分位數

輸入：將 fig4_ROIfit.C、figS4_postDistr2.C 與 check_posterior.py 放在同一目錄。兩份巨集是作者固定版本原檔。

1. 核對兩個巨集的 SHA-256。
2. 執行 python3 check_posterior.py，讀取圖 4 第一個 TH1D 的箱寬及箱計數。
3. 重建圖 S4 首個 TH1D，對空箱補零，檢查累加質量是否接近 1。
4. 在累積達 90% 的箱內線性插值，再轉成以年為單位的半衰期。

基線：原論文圖 4 的 3504 個 ROI 事件及圖 S4 的單側限制。

診斷：
- 確認使用首個直方圖，避免把繪圖用副本重複相加。
- 後驗歸一化、橫軸 10⁻²⁶ yr⁻¹、及半衰期換算的 ln(2)。

交付：
- 作者原始圖表巨集兩份與授權出處。
- Python 積分碼、90% 所在箱界與核算數值。

計算資源：已用 Python 3 標準函式庫離線執行，無需安裝 ROOT。
範圍：重現已發布圖表的兩個結果。使用的是作者後驗及分箱能譜，沒有另作逐事件擬合。
預期用途：3504 個事件，Γ₉₀≈1.994887×10⁻²⁶ yr⁻¹，半衰期下限≈3.474618×10²⁵ 年。

## 已執行的數值核對

由已發布 44 個能量箱重算 3,504 件，再從 5,000 格後驗求得 90% 率分位 1.994887×10⁻²⁶／年與半衰期下限 3.474618×10²⁵ 年。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G06-002/check_posterior.py)

## 本機來源材料

材料清單：sources/global-frontier/G06-002/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1126/science.adp6474>) 辨認已刊發表的單側界限。
- [2](<https://arxiv.org/html/2404.04453v2>) 比對式 S6、S7、圖 4 與 S4。
- [3](<https://doi.org/10.5281/zenodo.15742646>) 開啟兩個有箱值的公開巨集。
- [5](<https://doi.org/10.1140/epjc/s10052-026-16350-3>) 追溯產生能譜前的校正與篩選。
- [4](<https://www.infn.it/en/new-results-on-the-majorana-neutrino-thanks-to-a-noise-cancelling-algorithm/>) 核對實驗室與研究團隊的關係。

## 參考文獻

[1] D. Q. Adams, CUORE Collaboration. Constraints on lepton number violation with the 2 tonne · year CUORE dataset. 2025. Science 390, 1029–1032. https://doi.org/10.1126/science.adp6474
DOI: 10.1126/science.adp6474
查核範圍：核對期刊版本與作者最終稿的 90% 半衰期界限。

[2] CUORE Collaboration. Constraints on Lepton Number Violation with the 2 tonne·yr CUORE Dataset. 2025. 作者最終稿 v2，2025-10-17，含補充資料. https://arxiv.org/html/2404.04453v2
DOI: 10.48550/arXiv.2404.04453
查核範圍：查閱圖 4、圖 S4、式 S6–S7、事件篩選與背景模型；取最終版本的 3.5×10²⁵ 年。

[3] Pranava Teja Surukuchi, Carlo Bucci, Krystal Alfonso, Alice Campani. Constraints on Lepton Number Violation with the 2 tonne·yr CUORE data set. 2025. Zenodo 固定版本，CC BY 4.0. https://doi.org/10.5281/zenodo.15742646
DOI: 10.5281/zenodo.15742646
查核範圍：下載原始 ZIP 核對 MD5，由 fig4_ROIfit.C 及 figS4_postDistr2.C 的 TH1D 箱值重算兩項結果。

[4] Istituto Nazionale di Fisica Nucleare. New results on the Majorana neutrino thanks to a “noise-cancelling” algorithm. 2025. INFN 機構報導，2025-10-16. https://www.infn.it/en/new-results-on-the-majorana-neutrino-thanks-to-a-noise-cancelling-algorithm/
DOI: 未提供
查核範圍：核對實驗地點、Carlo Bucci 的任職機構及降噪與合作組分工。

[5] CUORE Collaboration. End-to-end data analysis methods for the CUORE experiment. 2026. European Physical Journal C，方法論文. https://doi.org/10.1140/epjc/s10052-026-16350-3
DOI: 10.1140/epjc/s10052-026-16350-3
查核範圍：核對量熱脈衝處理、能量校正與資料集處理流程。此處的圖表核算直接使用 2025 年研究的公開資料。


---

# 冰芯還留著冬夏溫度，為何硫酸根已經失真？

High-altitude glacier archives lost due to climate change-related melting

學門：E03, E01, C04
機構：伯恩大學與保羅謝勒研究所（PSI）等合作機構
關係：第一作者 C. J. Huber 與通訊作者 M. Schwikowski 同列伯恩大學與 PSI。Huber 主筆、做實驗與分析，Schwikowski 設計研究並參與野外、分析與寫作。PSI 環境化學實驗室分析所有樣本。GC18 於威尼斯切割，GC20 在 PSI 冷室切割，雙方研究者共同鑽取冰芯。
機構 ni2026-266：第一作者 C. J. Huber 與通訊作者 M. Schwikowski 同列伯恩大學與 PSI。Huber 主筆、做實驗與分析，Schwikowski 設計研究並參與野外、分析與寫作。 [1](<https://doi.org/10.1038/s41561-023-01366-1>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10861377/>)
機構 ni2026-347：PSI 環境化學實驗室分析所有樣本。GC18 於威尼斯切割，GC20 在 PSI 冷室切割，雙方研究者共同鑽取冰芯。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10861377/>) [4](<https://www.psi.ch/en/news/media-releases/glacier-melting-destroys-important-climate-data-archive>)
狀態：已從作者的兩份逐層資料核對共同年代的三個離子庫存及指定年度樣本數。
查核：2026-12-01

## 研究問題

如何區分區域大氣沉降本來就少、融水在原層內重新分配溶質，以及溶質已經離開所比較的雪層？

研究者在瑞士 Corbassière 冰川相鄰位置分別於 2018、2020 年鑽取粒雪芯。選出兩支芯共同保存的年代，水的氧同位素仍呈可辨季節變化，深部可溶離子的峰值和累積量卻已改變。跨物種比較提供了辨認融水淋洗的途徑。

## 前沿意義

取芯年代晚兩年，就可能改變同一年代雪層所保存的化學證據。重新解讀高海拔環境史，需要知道每個代用指標能保存多久、受擾後又能回答哪些問題。

## 先備理論

- 氧同位素比值與年層定年
- 雪水當量與面積庫存
- 離子層析及粒雪孔隙中的融水傳輸

## 形式系統

```text
Iₛ(t₁,t₂)=Fₛ(t₁)−Fₛ(t₂)，Rₛ=Iₛ,GC20/Iₛ,GC18（t₁<t₂）
```

- Fₛ 是由上往深處累加的物種 s 單位面積質量，單位 mg/cm²；Iₛ 是兩年代界面之間的庫存。
- Rₛ 是相鄰冰芯之比。δ¹⁸O 記作千分偏差，屬水分子組成訊號。

假設：
- 兩芯的相同年份可靠對齊；比較的是共同區間，初始沉降的空間差異仍可能影響 Rₛ。

同一物種的累積值相減，可消除起始常數；三種物種的庫存比次序提供選擇性淋洗的檢查。

## 核心理論推導

### 1. 先讓兩支芯對準同一年代

```text
z₁₈(t) ≠ z₂₀(t)，δ¹⁸O=1000×[(¹⁸O/¹⁶O)樣品/(¹⁸O/¹⁶O)標準−1]
```

兩次鑽探相差兩年，後一次的相同年層埋得更深。水同位素和銨根的季節性提供年層錨點。2011.00 年在 GC18 深 13.97 m，在 GC20 深 14.8154 m。 [1](<https://doi.org/10.1038/s41561-023-01366-1>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10861377/>) [3](<https://doi.org/10.25921/03em-gx11>)

成立條件：沿用作者給定的年齡模型與樣本底界。兩個深度都表示自當次表面算起的距離。

### 2. 把濃度換成柱面質量

```text
ΔIₛ=10⁻⁶ Cₛ ρ Δz   [mg/cm²]
```

一平方公分、厚 Δz 公分的粒雪含 ρΔz 克水當量。若熔融樣用 µg/L 報濃度，乘水量並換單位可求溶質庫存。濃度峰會受層厚與壓密影響，面積庫存可另作檢驗。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10861377/>) [3](<https://doi.org/10.25921/03em-gx11>)

成立條件：熔水密度取 1 g/cm³。公開曲線中的濃度已做 3 或 4 點平滑，實作直接取作者所供累積庫存欄。

### 3. 消除淺層累積的起始偏移

```text
Iₛ=Fₛ(2011.00)−Fₛ(2018.00)
```

GC18 硫酸根兩界面讀值為 0.2967 與 0.0779，差 0.2188 mg/cm²。GC20 相同算法為 0.1621−0.0747=0.0874 mg/cm²。固定年代可避免把額外兩年降雪算入。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10861377/>) [3](<https://doi.org/10.25921/03em-gx11>)

成立條件：只選兩芯有精確整年資料列的界面，保留存檔小數精度。

### 4. 以不同離子作自然對照

```text
R_SO₄=0.39945，R_NO₃=0.56636，R_NH₄=0.83019
```

在固定區間，硫酸根的跨芯庫存比最低。先前阿爾卑斯粒雪的實驗與觀測亦顯示物種移動性不同，與晶界的硫酸根容易被滲水帶走相容。 [1](<https://doi.org/10.1038/s41561-023-01366-1>) [3](<https://doi.org/10.25921/03em-gx11>) [5](<https://doi.org/10.3402/tellusb.v53i2.16575>)

成立條件：不同物種的比值都採自己的 GC18 庫存作分母；兩個鑽孔未重複取同一柱冰。

### 5. 庫存減少約束控制體的淨交換

```text
ΔIₛ = 輸入ₛ − 輸出ₛ （固定年代層；忽略化學生成／消耗時）
```

若只在所選兩界面內搬移，總量應保存。缺額兼容向更深處移動或側向逕流。融水再凍結層與仍保存的水同位素季節變化，給出與化學訊號不同的交叉檢查。 [1](<https://doi.org/10.1038/s41561-023-01366-1>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10861377/>) [4](<https://www.psi.ch/en/news/media-releases/glacier-melting-destroys-important-climate-data-archive>)

成立條件：控制體守恆是解讀模型。兩芯的初始空間差、年層誤差和滲水路徑須另行估計。

## 證據與結果

在科爾巴西耶冰川，2016 年以前的 GC20 深層離子峰較平滑，硫酸根耗減最強。作者以年層、密度、同位素與再凍結冰層等證據解釋為融水淋洗。 [1](<https://doi.org/10.1038/s41561-023-01366-1>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10861377/>) [5](<https://doi.org/10.3402/tellusb.v53i2.16575>)

證據閱讀範圍：full-text
限制：兩支相鄰芯可比較保存程度。溶質移到更深層與側向流失的份額，仍缺獨立通量量測。

重算圖 2 所用公開資料，在 2011.00 至 2018.00 年間，硫酸根、硝酸根、銨根的 GC20／GC18 庫存比分別為 0.39945、0.56636、0.83019。另核對擴展圖 3 所列 2014 與 2015 年兩芯的四個樣本數。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10861377/>) [3](<https://doi.org/10.25921/03em-gx11>)

證據閱讀範圍：full-text
限制：這三個比值是本站對作者資料選定共同年代後的計算。0.39945 的分母是另一支較早取得的冰芯，不能直接估成同一冰柱流走的物質比例。

## 方法

- 以 δ¹⁸O 和銨根季節訊號計數年層
- 比較同年代的面積庫存及物種次序
- 以水同位素、再凍結冰層與另一冰川的對照判讀融水機制

## 未解問題

- 若在同一冰川增加有足夠間距的重複鑽孔，硫酸根庫存比的空間變異會多大？如何與取芯間隔造成的差異分離？（編輯延伸提案）[1](<https://doi.org/10.1038/s41561-023-01366-1>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10861377/>) [3](<https://doi.org/10.25921/03em-gx11>)
- 若在近不透水冰層的側緣量測逕流，並把鑽探延伸到更深處，能否分解深層再沉積和側流的質量份額？（編輯延伸提案）[1](<https://doi.org/10.1038/s41561-023-01366-1>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10861377/>) [5](<https://doi.org/10.3402/tellusb.v53i2.16575>)

## 重現研究設計：用兩支粒雪芯的公開剖面，重算固定年代的離子庫存比

輸入：同目錄放置 check_firn.py、huber2023-gc18.txt 與 huber2023-gc20.txt。

1. 執行 python3 check_firn.py。讀取官方檔案中註解後的資料列。
2. 檢查年代排序及 2011.00、2018.00 兩個界面是否唯一。
3. 各離子以較古老界面累積值減去較年輕界面值，再求 GC20／GC18。
4. 按 2014、2015 年分組，與擴展圖 3 的樣本數交叉比對。

基線：擴展圖 3 中 GC18 兩年為 20、18 筆，GC20 為 27、15 筆。圖 2h 顯示硫酸根庫存缺額。

診斷：
- 兩芯年齡排序、精確整年列的唯一性。
- 三個庫存比回歸檢查、四個出版樣本數驗收。

交付：
- 兩份原格式公開冰芯剖面。
- 可離線重跑的跨芯庫存比較程式。

計算資源：已執行 Python 3 標準庫程式，無網路依賴。
範圍：重取圖 2 資料中的區間庫存及四個指定年度樣本數。研究使用的定年、空間誤差和離子顯著性檢定各有額外輸入。
預期用途：硫酸根、硝酸根與銨根之比分別為 0.39945、0.56636 與 0.83019。

## 已執行的數值核對

381 筆作者剖面資料中，兩芯共同年代層的硫酸根庫存比為 0.39945，並重現擴展圖 3 的四個樣本數。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G06-003/check_firn.py)

## 本機來源材料

材料清單：sources/global-frontier/G06-003/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41561-023-01366-1>) 找出作者想用冰芯重建的大氣訊號。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC10861377/>) 對照圖 2 的濃度曲線與累積量，再查擴展圖 3 的年度樣本數。
- [3](<https://doi.org/10.25921/03em-gx11>) 比對同一年的兩個深度與累積欄，親自將兩界面相減。
- [5](<https://doi.org/10.3402/tellusb.v53i2.16575>) 用獨立資料檢查離子遷移次序。

## 參考文獻

[1] C. J. Huber, A. Eichler, E. Mattea, S. Brütsch, T. M. Jenk, J. Gabrieli, C. Barbante, M. Schwikowski. High-altitude glacier archives lost due to climate change-related melting. 2024. Nature Geoscience 研究短報. https://doi.org/10.1038/s41561-023-01366-1
DOI: 10.1038/s41561-023-01366-1
查核範圍：核對所採冰芯、共同年代及主要結論。

[2] C. J. Huber, A. Eichler, E. Mattea, S. Brütsch, T. M. Jenk, J. Gabrieli, C. Barbante, M. Schwikowski. High-altitude glacier archives lost due to climate change-related melting — published full text. 2024. 作者期刊全文及擴展圖表，CC BY 4.0. https://pmc.ncbi.nlm.nih.gov/articles/PMC10861377/
DOI: 未提供
查核範圍：逐段核對作者隸屬、方法、圖 2、擴展圖 3、取芯位置與融水機制的判讀邊界。

[3] C. J. Huber, A. Eichler, E. Mattea, S. Brütsch, T. M. Jenk, J. Gabrieli, C. Barbante, M. Schwikowski. Grand Combin and Colle Gnifetti Ice Cores, European Alps, 2003–2021 Major Ion Concentration, d18O, and Temperature Data. 2023. NOAA/WDS Paleoclimatology 資料集. https://doi.org/10.25921/03em-gx11
DOI: 10.25921/03em-gx11
查核範圍：下載 GC18 與 GC20 兩份作者資料，核對欄位、深度單位、平滑方式、累積起始值與 381 筆紀錄。

[4] Paul Scherrer Institut. Glacier melting destroys important climate data archive. 2024. PSI 研究團隊說明. https://www.psi.ch/en/news/media-releases/glacier-melting-destroys-important-climate-data-archive
DOI: 未提供
查核範圍：核對國際合作、融水與可溶離子訊號的解釋。

[5] A. Eichler, M. Schwikowski, H. W. Gäggeler. Meltwater-induced relocation of chemical species in Alpine firn. 2001. Tellus B 原始觀測研究. https://doi.org/10.3402/tellusb.v53i2.16575
DOI: 10.3402/tellusb.v53i2.16575
查核範圍：核對研究區段的選擇性淋洗次序及銨根與硫酸根的差異。


---

# 全球海平面上升速率怎麼從同一條高度曲線中翻倍？

The rate of global sea level rise doubled during the past three decades

學門：E04, E03, X01
機構：科羅拉多大學波德分校 CCAR 與 JPL 等合作機構
關係：A. Bellas-Manley 隸屬科羅拉多大學波德分校的 Colorado Center for Astrodynamics Research，負責外推與不確定度分析。第一作者 B. D. Hamlington 隸屬 JPL／Caltech，提出研究構想並進行初始分析。
機構 ni2026-087：A. Bellas-Manley 隸屬科羅拉多大學波德分校的 Colorado Center for Astrodynamics Research，負責外推與不確定度分析。第一作者 B. D. Hamlington 隸屬 JPL／Caltech，提出研究構想並進行初始分析。 [1](<https://doi.org/10.1038/s43247-024-01761-5>) [2](<https://ashleybellas.github.io/publications/Hamlington_etal_2024.pdf>)
狀態：已用 GSFC v5.1 逐週期高度重算四個原文捨入值，另保存與原文外推值的差異。
查核：2026-12-01

## 研究問題

固定上升加速度的模型如何將高度、速率與時間區間連結？更換資料處理或外推基準年，會改變哪些結果？

全球海平面紀錄報的是高度，關心海岸適應的問題往往問速率。研究者把 1993–2023 年衛星資料擬合成二次曲線，比較曲線兩端的導數。加速度很小，但累積 31 年後，估得的端點速率相差約一倍。

## 前沿意義

幾十年的精密測高使研究者可以區分長期上升速率與其變化率。氣候波動、儀器交接和時間相關誤差仍會影響區間估計；把導數與未來軌跡連在一起有助於檢查這些限制。

## 先備理論

- 雷達測高及地球參考框架
- 中心化最小平方與多項式導數
- 序列相關與參數誤差傳播

## 形式系統

```text
h(t)=c+bτ+½aτ²，v(t)=b+aτ，τ=t−2008.5
```

- h 是全球平均海面高度異常值（mm），b 是中點速率（mm/年），a 是加速度（mm/年²）。
- 以 2008.5 為原點，1993 年初、2023 年底的 τ 分別約為 −15.5、+15.5 年。

假設：
- 二次式描述觀測期間的低頻趨勢；發布產品以共同參考框架校準不同衛星任務並移除季節訊號。

在固定加速度近似下，兩個時刻的速率差只與其時間間隔有關，改變高度零點也不改變導數。

## 核心理論推導

### 1. 先決定量測的高度與資料版本

```text
hᵢ=GMSL_GIA,去季節(tᵢ)，1993≤tᵢ<2024
```

採指定檔的第 3 欄週期中央年份與第 12 欄全球平均海面異常。第 12 欄含冰後均衡調整（GIA）、60 日高斯型平滑，年和半年訊號已移除。每個有效週期給一筆擬合輸入。 [1](<https://doi.org/10.1038/s43247-024-01761-5>) [2](<https://ashleybellas.github.io/publications/Hamlington_etal_2024.pdf>) [3](<https://doi.org/10.5067/GMSLM-TJ151>) [4](<https://svs.gsfc.nasa.gov/webapps/sealevelgraphs/Updated/data/GMSL_TPJAOS_5.1.txt>)

成立條件：NASA 檔反映資料處理版本，2022 年後有 Sentinel-6 暫定數值。此為全球資料產品，不含各地相對海岸陸地沉降。

### 2. 用中點作時間原點

```text
Xᵢ=(1,τᵢ,τᵢ²)，β̂=(XᵀX)⁻¹Xᵀh=(c,b,q)
```

將歷年減 2008.5 可避免以公元年份的平方解一個尺度很差的數值問題。程式進一步把 τ 和 τ² 各自去均值，用兩元正規方程解出 b 與 q。 [2](<https://ashleybellas.github.io/publications/Hamlington_etal_2024.pdf>) [3](<https://doi.org/10.5067/GMSLM-TJ151>) [4](<https://svs.gsfc.nasa.gov/webapps/sealevelgraphs/Updated/data/GMSL_TPJAOS_5.1.txt>)

成立條件：週期均給相同回歸權重。做點估計時不把 1,141 筆相鄰週期當成推算信賴區間的獨立樣本。

### 3. 二次項與加速度相差一個 2

```text
a=2q，v(t)=b+aτ
```

對高度求導得到速率，再求一次導數才得到加速度。重算 b=3.26330 mm/年，a=0.07665 mm/年²，在論文顯示精度分別為 3.3 和 0.08。 [1](<https://doi.org/10.1038/s43247-024-01761-5>) [2](<https://ashleybellas.github.io/publications/Hamlington_etal_2024.pdf>) [4](<https://svs.gsfc.nasa.gov/webapps/sealevelgraphs/Updated/data/GMSL_TPJAOS_5.1.txt>)

成立條件：只在採用二次近似的時段把 a 視為常數。

### 4. 用同條曲線比較同一尺度的速率

```text
v(1993)=b−15.5a，v(2024)=b+15.5a
```

兩端重算得 2.07520、4.45140 mm/年，比值 2.1450。另取無 GIA 的第 13 欄，中點速率改變約 0.24343 mm/年，加速度改變量不到 0.000002 mm/年²。線性時間校正對一次、二次導數影響不同。 [1](<https://doi.org/10.1038/s43247-024-01761-5>) [3](<https://doi.org/10.5067/GMSLM-TJ151>) [4](<https://svs.gsfc.nasa.gov/webapps/sealevelgraphs/Updated/data/GMSL_TPJAOS_5.1.txt>)

成立條件：第二端以 2024.00 代表 2023 年底，估計的是平滑軌跡的導數。GIA 欄位比較限於此產品。

### 5. 把未來區間的高度差寫成積分

```text
Δh=b(τ₂−τ₁)+½a(τ₂²−τ₁²)
```

保留本次未捨入係數，2020.0–2050.0 高度差為 158.84 mm。原文表 1 最後一列為 169±52 mm。本次中心值低 10.16 mm；若只代入兩個已捨入係數便會得到另一個數字。 [2](<https://ashleybellas.github.io/publications/Hamlington_etal_2024.pdf>) [3](<https://doi.org/10.5067/GMSLM-TJ151>) [4](<https://svs.gsfc.nasa.gov/webapps/sealevelgraphs/Updated/data/GMSL_TPJAOS_5.1.txt>)

成立條件：以同一基準年計算兩端，前提為估得的加速度繼續維持。資料版本或估計流程之差要另行分解。

### 6. 分析置信帶要保留不同的誤差來源

```text
Var[v(t)]=Var(b)+τ²Var(a)+2τCov(a,b)
```

距離中點愈遠，加速度的不確定度對速率的權重愈高。原文考慮序列相關、測高誤差與 GIA 對速率的影響，以一萬次抽樣構造外推區間。 [1](<https://doi.org/10.1038/s43247-024-01761-5>) [2](<https://ashleybellas.github.io/publications/Hamlington_etal_2024.pdf>) [5](<https://doi.org/10.1002/2017JC013090>)

成立條件：上述式子是一般二參數誤差傳播。本站的離線重算核對中央值，沒有重作作者的完整模擬分布。

## 證據與結果

作者估得 1993 年初及 2023 年底的全球海平面上升速率分別為 2.1±1.0 與 4.5±1.0 mm/年，為軌跡端點導數，區間為 90%。 [1](<https://doi.org/10.1038/s43247-024-01761-5>) [2](<https://ashleybellas.github.io/publications/Hamlington_etal_2024.pdf>)

證據閱讀範圍：full-text
限制：海岸相對海面同時受地面垂直運動與區域海洋動力影響，全球兩端導數不能直接指定單一城市的上升速率。

本站以 GSFC v5.1 同期 1,141 筆週期值擬合，得中點速率 3.26330 mm/年、加速度 0.07665 mm/年²、兩端速率 2.07520 與 4.45140 mm/年，在展示精度下重現四個原文中央值。 [1](<https://doi.org/10.1038/s43247-024-01761-5>) [2](<https://ashleybellas.github.io/publications/Hamlington_etal_2024.pdf>) [3](<https://doi.org/10.5067/GMSLM-TJ151>) [4](<https://svs.gsfc.nasa.gov/webapps/sealevelgraphs/Updated/data/GMSL_TPJAOS_5.1.txt>)

證據閱讀範圍：full-text
限制：完整資料處理差異仍存在：2020–2050 固定加速度外推為 158.84 mm，與原表末列的 169 mm 相差 −10.16 mm。此差異的來源尚未確定。

## 方法

- 篩選衛星週期與去季節化海面高度欄
- 中心化二次最小平方擬合
- 起訖速率、校正欄位與外推端點敏感度

## 未解問題

- 若在同一個任務交接處引入小的高度階躍，二次項對階躍的位置和大小多敏感？可用交接重疊期及驗潮記錄估計。（編輯延伸提案）[2](<https://ashleybellas.github.io/publications/Hamlington_etal_2024.pdf>) [4](<https://svs.gsfc.nasa.gov/webapps/sealevelgraphs/Updated/data/GMSL_TPJAOS_5.1.txt>) [5](<https://doi.org/10.1002/2017JC013090>)
- 用原文分析當時的精確版本、去季節方法與推估樣本，能否重現表 1 末列的 169 mm？哪些設定可解釋本次留下的 10.16 mm 差異？（編輯延伸提案）[2](<https://ashleybellas.github.io/publications/Hamlington_etal_2024.pdf>) [3](<https://doi.org/10.5067/GMSLM-TJ151>) [4](<https://svs.gsfc.nasa.gov/webapps/sealevelgraphs/Updated/data/GMSL_TPJAOS_5.1.txt>)

## 重現研究設計：從同版 NASA 全球週期測高值重估速率、加速度與外推差額

輸入：將 check_sealevel.py 與指定的 GMSL_TPJAOS_5.1.txt 放在同一資料夾。

1. 執行 python3 check_sealevel.py，先篩選 1993.0 至 2024.0 以前的週期及缺值。
2. 設定 τ=t−2008.5，對第 12 欄作帶截距的二次最小平方。
3. 對照兩端一階導數、中點速率和二階導數。另用第 13 欄重跑，比較 GIA 校正效果。
4. 將結束年從 2017 逐年延伸至 2023，輸出各次模型的 2020–2050 高度差，與表 1 比對。

基線：表 1 最後一列的速率 3.3、加速度 0.08，圖文的兩端速率 2.1 與 4.5；同列 2020–2050 年高度差 169 mm。

診斷：
- 檢查 1,141 個有效週期與固定版本雜湊。
- 比較有無 GIA 的二次項、截尾結果及未捨入外推差額。

交付：
- 原格式 GSFC ASCII 時序與版本來源。
- 可從原數列重算的二次回歸與敏感度程式。

計算資源：Python 3 標準庫，已實跑，無第三方依賴。
範圍：從公開整合產品重算中央估計。未重做衛星測距校準、任務交接或 Monte Carlo 區間。
預期用途：中央加速度 0.07665 mm/年²，兩端速率比 2.1450；保留表 1 最末外推值差 −10.16 mm。

## 已執行的數值核對

1,141 個衛星週期重算起訖速率 2.07520 與 4.45140 mm/年，加速度 0.07665 mm/年²。外推 158.84 mm，保留與原表的 −10.16 mm 差額。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G06-004/check_sealevel.py)

## 本機來源材料

材料清單：sources/global-frontier/G06-004/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s43247-024-01761-5>) 先辨認高度與上升速率在摘要中各自的單位。
- [2](<https://ashleybellas.github.io/publications/Hamlington_etal_2024.pdf>) 查圖 1 與表 1 使用的擬合時段、信賴水準與外推區間。
- [4](<https://svs.gsfc.nasa.gov/webapps/sealevelgraphs/Updated/data/GMSL_TPJAOS_5.1.txt>) 以檔頭核對平滑、去季節與 GIA 欄位，再對照逐週期時間。
- [5](<https://doi.org/10.1002/2017JC013090>) 追蹤不同衛星的測距偏差如何進入同一條長序列。

## 參考文獻

[1] B. D. Hamlington, A. Bellas-Manley, J. K. Willis, S. Fournier, N. Vinogradova, R. S. Nerem, C. G. Piecuch, P. R. Thompson, R. Kopp. The rate of global sea level rise doubled during the past three decades. 2024. Communications Earth & Environment 期刊論文. https://doi.org/10.1038/s43247-024-01761-5
DOI: 10.1038/s43247-024-01761-5
查核範圍：核對 1993–2023 資料範圍、全球速率與未來軌跡的條件。

[2] B. D. Hamlington, A. Bellas-Manley, J. K. Willis, S. Fournier, N. Vinogradova, R. S. Nerem, C. G. Piecuch, P. R. Thompson, R. Kopp. The rate of global sea level rise doubled during the past three decades — author-hosted published version. 2024. 共同作者託管的出版全文. https://ashleybellas.github.io/publications/Hamlington_etal_2024.pdf
DOI: 未提供
查核範圍：核對 CCAR 隸屬、貢獻說明、圖 1、圖 2、表 1、時間中點、90% 區間及模擬方法。

[3] NASA Goddard Space Flight Center, PO.DAAC. Global Mean Sea Level Trend from Integrated Multi-Mission Ocean Altimeters, Version 5.1. 2021. NASA 測高整合資料產品 v5.1. https://doi.org/10.5067/GMSLM-TJ151
DOI: 10.5067/GMSLM-TJ151
查核範圍：憑論文所列 DOI 與實際下載原檔內的出處、版本及適用期間確認產品身分。

[4] NASA Goddard Space Flight Center. GMSL_TPJAOS_5.1.txt, archived NASA GSFC cycle means through August 2024. 2024. NASA SVS 存檔中含欄位定義的 ASCII 資料. https://svs.gsfc.nasa.gov/webapps/sealevelgraphs/Updated/data/GMSL_TPJAOS_5.1.txt
DOI: 未提供
查核範圍：逐列讀取第 3、12、13 欄。用 2024 年初以前的有效列重算導數、截尾結果及兩種 GIA 處理。

[5] B. D. Beckley, P. S. Callahan, D. W. Hancock, G. T. Mitchum, R. D. Ray. On the “Cal-Mode” Correction to TOPEX Satellite Altimetry and Its Effect on the Global Mean Sea Level Time Series. 2017. Journal of Geophysical Research: Oceans 原始校準研究. https://doi.org/10.1002/2017JC013090
DOI: 10.1002/2017JC013090
查核範圍：核對儀器校正、驗潮站交叉比較與早期 TOPEX 漂移對長期海面序列的影響。


---

# 有條紋就表示量子干涉嗎？在 17 萬道爾頓鈉團簇上檢驗兩種預測

Quantum and classical fringe contrast in near-field sodium-cluster interferometry

學門：P05, P03, X06
機構：維也納大學量子奈米物理團隊／杜伊斯堡－埃森大學
關係：第一作者 Sebastian Pedalino 與實驗團隊隸屬維也納大學物理學院。共同作者 Klaus Hornberger 隸屬杜伊斯堡－埃森大學，參與理論分析。
機構 ni2026-168：第一作者 Sebastian Pedalino 與實驗團隊隸屬維也納大學物理學院。共同作者 Klaus Hornberger 隸屬杜伊斯堡－埃森大學，參與理論分析。 [1](<https://www.nature.com/articles/s41586-025-09917-9>) [3](<https://www.univie.ac.at/en/news/detail/metal-clumps-in-quantum-state-vienna-research-team-breaks-records>)
狀態：已由同功率三次原始掃描獨立重算條紋可見度與一階擬合誤差
查核：2026-12-01

## 研究問題

如何從第三光柵的位置與離子計數估計條紋對比，並檢查所得功率曲線能否由古典軌跡解釋？

三個週期光柵能讓量子波互相干涉，也能讓依古典軌跡前進的粒子排成亮暗條紋。維也納團隊改變中間光柵的功率，逐次量出條紋對比。不同功率下對比如何變化，才給出區分模型的依據。

## 前沿意義

平均質量約 172 kDa 的金屬團簇延伸了可直接檢驗質心相干運動的質量範圍。更重的粒子即使條紋更清楚，同一裝置的量子與古典預測也可能重新接近。

## 先備理論

- 德布羅意波長與近軸自由傳播
- 週期函數的傅立葉分解
- 最小平方法及參數共變異數

## 形式系統

```text
L_T=d²/λ_dB=mv d²/h；V=√(c²+s²)/a
```

- d 是駐波光柵週期，v、m 分別是團簇的縱向速度與質量。
- a、c、s 是擬合計數時的常數項、餘弦與正弦係數。V 是無量綱對比。

假設：
- 兩光柵間距相等、光柵週期匹配。擬合固定在第一空間諧波，以 133 nm 為週期。

L/L_T 決定相鄰繞射級在傳播中能累積多少相對相位。V 是探測出的計數調制深度，需再和不同動力學模型的功率依賴比較。

## 核心理論推導

### 1. 由光場得到空間尺

```text
d=λ_L/2=266 nm/2=133 nm
```

入射與反射光形成駐波，光強重複一次的距離是半個光波長。平移第三光柵便等於以已知週期讀取出射團簇密度。 [1](<https://www.nature.com/articles/s41586-025-09917-9>) [2](<https://zenodo.org/records/17502163>)

成立條件：近法向反射，光柵方向已對準。

### 2. 建立與質量及速度相關的傳播尺度

```text
λ_dB=h/(mv)，φₙ=−πn²L/L_T，L_T=mv d²/h
```

第 n 階從週期光柵取得橫向動量 nh/d，飛行 L/v 後產生動能相位。質量或速度增加時，在相同裝置長度內累積的相位都會改變。 [1](<https://www.nature.com/articles/s41586-025-09917-9>)

成立條件：忽略縱向速度受橫向動量改變的高階修正，每個速度及質量類別分別傳播。

### 3. 辨認兩種條紋的共同成因

```text
S(x+d)=S(x)
```

第一與第三光柵可用週期性透射函數描述。在古典模型，中間光柵的偶極力也能像一排微透鏡聚焦粒子。這兩種途徑都容許出現相同週期。 [1](<https://www.nature.com/articles/s41586-025-09917-9>) [4](<https://ucrisportal.univie.ac.at/en/publications/de-broglie-and-moir%C3%A9-metrology-from-atoms-to-massive-metal-cluste/>)

成立條件：古典比較也納入吸收與光學偶極力，並使用同一組質量和速度分布。

### 4. 將相位未知的第一諧波改寫成線性模型

```text
S(x)=a+c cos(2πx/d)+s sin(2πx/d)，β̂=(XᵀX)⁻¹Xᵀy
```

固定 d 後只剩三個線性係數。直接使用未分箱的光柵位移，避免以未落在峰谷的觀測點估算極值。 [1](<https://www.nature.com/articles/s41586-025-09917-9>) [2](<https://zenodo.org/records/17502163>)

成立條件：設計矩陣滿秩，採作者公開擬合程式的等權重最小平方假設。

### 5. 由振幅和平均值得到可見度

```text
A=√(c²+s²)，V=(Smax−Smin)/(Smax+Smin)=A/a
```

每次掃描都有自己的平均值與相位。把 54–56 號掃描各自擬合，得到 0.07320、0.09754、0.07802，再依梯度與係數共變異數傳遞誤差。 [1](<https://www.nature.com/articles/s41586-025-09917-9>) [2](<https://zenodo.org/records/17502163>)

成立條件：a>0，第一諧波主導，局部線性化足以估算本三組資料的擬合不確定度。

### 6. 對照功率曲線與傳輸率

```text
V觀測(P₂)≈ηV模型(P₂)，η=0.78
```

相同全域因子乘在量子、古典兩條預測曲線上。作者另以透射計數檢查光游離模型及光柵功率，取代讓兩條曲線各自任意縮放的做法。 [1](<https://www.nature.com/articles/s41586-025-09917-9>) [3](<https://www.univie.ac.at/en/news/detail/metal-clumps-in-quantum-state-vienna-research-team-breaks-records>)

成立條件：功率區間、速度散布、質量窗與光學性質須共同約束；單點可見度沒有排他性。

## 證據與結果

從 15.252 mW 組的 123 筆位置與計數獨立擬合，55、56 號得到 0.097535±0.006983、0.078017±0.007359，取到圖 2a 的報告精度分別為 0.10±0.01、0.08±0.01。54 號為 0.073199±0.008138。 [1](<https://www.nature.com/articles/s41586-025-09917-9>) [2](<https://zenodo.org/records/17502163>)

證據閱讀範圍：full-text
限制：同功率的三筆均列出。圖說未給掃描檔號，此處比較同條件數值，未以相近讀值斷定曲線顏色與檔號的對應。

論文的中心質量約 172 kDa。在 400 kDa 至 1 MDa 區間，作者觀察到可達 0.66±0.09 的可見度，但在該組條件下兩種模型預測接近。 [1](<https://www.nature.com/articles/s41586-025-09917-9>) [2](<https://zenodo.org/records/17502163>)

證據閱讀範圍：full-text
限制：以公開程式中的矩形質量窗，直接對原生質譜點按計數加權可得 168.93974 kDa。此值與文中的有效中心使用不同的質量選擇描述。

## 方法

- Talbot–Lau 近場干涉及可調光柵
- 固定週期的一階諧波擬合
- 以共變異數傳遞可見度不確定度

## 未解問題

- 若把每次掃描的相位當作隨時間漂移的參數，在哪些功率區間仍能分辨兩個模型？能用交錯重測的掃描找出相位漂移與真實對比降低的差別嗎？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-025-09917-9>) [2](<https://zenodo.org/records/17502163>)
- 如何選取速度、質量與光柵功率，使一百萬道爾頓附近的兩種預測差距，大於質量和速度分布造成的預測帶寬？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-025-09917-9>) [4](<https://ucrisportal.univie.ac.at/en/publications/de-broglie-and-moir%C3%A9-metrology-from-atoms-to-massive-metal-cluste/>)

## 重現研究設計：用同一功率下的三份原始計數求條紋可見度

輸入：Zenodo v1 的 2025-04-22 掃描 54、55、56 與質譜 16，各 .dat 檔保持原有位元組。原始試算表將三次掃描的 P₂ 都列為 15.252 mW。

1. 將材料清單中的四個 .dat 檔和 check_fringes.py 放在同一資料夾。
2. 以 Python 3 和 NumPy 執行 python3 check_fringes.py，分別讀入 41 個位移及計數。
3. 以固定 133 nm 的正弦與餘弦做等權擬合，使用 38 個殘差自由度估算每次的係數共變異數。
4. 比較三個 V 與圖 2a 的取整報告值，再用雙電荷質譜原生分箱核算矩形質量窗的計數加權平均。

基線：Nature 圖 2a 的 0.10±0.01、0.08±0.01，配合 Zenodo 公開的 power-scan 方法。

診斷：
- 兩個諧波係數要同時保留以容許未知相位。
- 檢查每組有 41 筆計數。質譜先依雙電荷換算質量，再選擇原生質量分箱。

交付：
- 三次可見度、一標準差與質譜窗平均
- 保留原始計數與核算程式

計算資源：Python 3、NumPy，已離線執行。
範圍：本次重算三條掃描的中央值、對稱近似誤差與質量窗平均。全功率掃描的模型判別、傳輸率及宏觀度 μ=15.5 均沿用作者報告。
預期用途：V 約為 0.07320、0.09754、0.07802，按原生分箱所得質量平均為 168.93974 kDa。

## 已執行的數值核對

已從三次各 41 筆原始計數重算 V=0.073199、0.097535、0.078017。後兩筆取圖 2a 精度得到 0.10±0.01 與 0.08±0.01。需 NumPy 及同目錄四個 .dat 檔。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G06-005/check_fringes.py)

## 本機來源材料

材料清單：sources/global-frontier/G06-005/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://www.nature.com/articles/s41586-025-09917-9>) 先畫出圖 2b 的三條觀測與預測趨勢。
- [2](<https://zenodo.org/records/17502163>) 用相同光柵功率下的三個掃描重算第一諧波。
- [4](<https://ucrisportal.univie.ac.at/en/publications/de-broglie-and-moir%C3%A9-metrology-from-atoms-to-massive-metal-cluste/>) 以可觀察的相位翻轉比較莫爾條紋如何形成。

## 參考文獻

[1] Sebastian Pedalino, Bruno E. Ramírez-Galindo, Richard Ferstl, Klaus Hornberger, Markus Arndt, Stefan Gerlich. Probing quantum mechanics with nanoparticle matter-wave interferometry. 2026. Nature 649, 866–870，已出版. https://www.nature.com/articles/s41586-025-09917-9
DOI: 10.1038/s41586-025-09917-9
查核範圍：核對圖 2–3、式 (1)–(4)、實驗條件與掃描擬合方法。

[2] Sebastian Pedalino 等. Probing quantum mechanics with nanoparticle matter-wave interferometry – Dataset and code. 2025. 作者公開資料與程式 v1，CC BY 4.0. https://zenodo.org/records/17502163
DOI: 10.5281/zenodo.17502163
查核範圍：已下載核實整包 MD5、功率表三列與作者擬合程式，重算選定掃描與質譜。

[3] University of Vienna. Metal clumps in quantum state: Vienna research team breaks records. 2026. 維也納大學原始機構說明. https://www.univie.ac.at/en/news/detail/metal-clumps-in-quantum-state-vienna-research-team-breaks-records
DOI: 未提供
查核範圍：核對作者機構與合作分工，定量值採期刊正文。

[4] Sebastian Pedalino 等. de Broglie and moiré metrology: From atoms to massive metal clusters. 2026. AVS Quantum Science 8, 013201. https://ucrisportal.univie.ac.at/en/publications/de-broglie-and-moir%C3%A9-metrology-from-atoms-to-massive-metal-cluste/
DOI: 10.1116/5.0301389
查核範圍：同組後續研究的作者摘要與出版紀錄；核對古典莫爾對比恢復及半週期相位翻轉。


---

# 從三條光譜線量出氦三原子核的大小，精度最後由誰決定？

From three muonic-helium transitions to the helion charge radius

學門：P08, P05, X06
機構：瑞士保羅謝勒研究所（PSI）／CREMA 合作組
關係：CREMA 團隊在 PSI 的 CHRISP 設施完成測量。Aldo Antognini 同列 ETH Zürich 與 PSI，作者名單亦列出 PSI 中子及緲子科學中心成員。
機構 ni2026-347：CREMA 團隊在 PSI 的 CHRISP 設施完成測量。Aldo Antognini 同列 ETH Zürich 與 PSI，作者名單亦列出 PSI 中子及緲子科學中心成員。 [1](<https://doi.org/10.1126/science.adj2610>) [3](<https://www.psi.ch/en/news/media-releases/new-standards-in-nuclear-physics>)
狀態：已由三個公布的線能量重算自由與約束解、核半徑及其誤差預算
查核：2026-12-01

## 研究問題

三個雷射線心如何分離蘭姆位移、精細與超精細分裂？改善線心計數後，為何核半徑的不確定度下降得慢？

質量較大的負緲子形成緊密的類氫離子，使 2S 態對核電荷延展特別敏感。CREMA 先由三條線抽出能階重心，再比較其中的蘭姆位移與含原子核結構的量子電動力學計算，得到氦三核方均根電荷半徑。

## 前沿意義

羈束態精密光譜可以反向檢驗少體原子核計算。定量辨認限制來自哪一項誤差，決定下一步應優先改善量測還是核結構理論。

## 先備理論

- 類氫原子的約化質量與波函數
- 精細及超精細耦合的能階重心
- 帶實驗不確定度的線性反問題

## 形式系統

```text
E_LS=A−B r_h²+N，r_h=√[(A+N−E_LS)/B]
```

- E_LS 是 2P₁/₂ 與 2S₁/₂ 重心的能量差，以下以 meV 表示。
- r_h 是氦三核方均根電荷半徑（fm）。A 是與核結構無關的 QED 項，B 是有限核大小係數，N 含額外核結構貢獻。

假設：
- 採論文定義的能階重心與補正項，保持能量和半徑單位一致。

雷射量的是躍遷頻率。從躍遷抽出 E_LS 後，仍需要理論給出 A、B、N，才能反推核電荷分布的二階矩。

## 核心理論推導

### 1. 找出核大小敏感的態

```text
aμ∝1/(Zmᵣ)，|ψₙS(0)|²∝(Zmᵣ)³/n³
```

負緲子質量遠大於電子，把類氫波函數壓向原子核。有限電荷分布對 S 態提供與 r_h² 及原點機率密度相關的能量修正，P 態的首階接觸項消失。 [1](<https://doi.org/10.1126/science.adj2610>) [2](<https://pure.mpg.de/rest/items/item_3652495_1/component/file_3652612/content>)

成立條件：非相對論接觸展開用於辨認尺度，數值擬合採作者含高階修正的係數。

### 2. 從光子頻率轉為三條能量差

```text
ΔEᵢ=hνᵢ；(E₁,E₂,E₃)=(1435.951,1293.759,1285.425) meV
```

掃描雷射激發 2S→2P，以延遲的 2P→1S X 光辨認共振。論文報告的三個線心各有約 20 GHz 統計誤差，先轉為可直接比較的能量差。 [1](<https://doi.org/10.1126/science.adj2610>) [2](<https://pure.mpg.de/rest/items/item_3652495_1/component/file_3652612/content>) [3](<https://www.psi.ch/en/news/media-releases/new-standards-in-nuclear-physics>)

成立條件：三條線的編號與末態按論文圖 1；2P 自然寬度與線心統計精度須分開。

### 3. 分開三個能階未知數

```text
yᵢ=Eᵢ−bᵢ，y₁=L−H/4+F，y₂=L+3H/4+F，y₃=L−H/4
```

L、H、F 依序為蘭姆位移、2S 超精細分裂、2P 精細分裂。b 為 2P 子能階補正，逐條為 −9.23945、15.05305、−14.80851 meV。 [1](<https://doi.org/10.1126/science.adj2610>) [2](<https://pure.mpg.de/rest/items/item_3652495_1/component/file_3652612/content>)

成立條件：b 含 F=1 子能階混合及重心慣例；不宜挪用不同慣例的偏移量。

### 4. 三條線給出一個獨立交叉檢查

```text
H=y₂−y₁，F=y₁−y₃，L=y₃+H/4
```

由公布的能量直接解得 L≈1258.6124、H≈−166.4845、F≈144.9569 meV。F 與理論 144.979±0.005 meV 相容，使團隊得以在第二種分析中加入精細分裂約束。 [1](<https://doi.org/10.1126/science.adj2610>) [2](<https://pure.mpg.de/rest/items/item_3652495_1/component/file_3652612/content>)

成立條件：只有消去未知數時共用的條件相同才可相減。這個三參數解仍包含已列的子能階補正。

### 5. 加入精細分裂資訊後改用加權估計

```text
θ̂=(MᵀWM)⁻¹MᵀW(y−f Fth)，θ=(L,H)
```

M 是前兩個未知數的設計欄，f=(1,1,0)。以公布線誤差設定 W，重算 L=1258.598598 meV，線心誤差 0.048037 meV。Fth 的不確定度同時傳到兩條線，得到額外 0.003125 meV。 [1](<https://doi.org/10.1126/science.adj2610>) [2](<https://pure.mpg.de/rest/items/item_3652495_1/component/file_3652612/content>)

成立條件：假設三個線心的統計誤差互相獨立，用線性響應傳遞同一項理論精細分裂誤差。

### 6. 反推半徑與主導誤差

```text
∂r_h/∂E_LS=−1/(2Br_h)，∂r_h/∂N=+1/(2Br_h)
```

代入 A=1644.348、N=15.499 meV、B=103.383 meV/fm²，半徑為 1.9700720 fm。N 的不確定度 0.378 meV 比線心合併誤差大，足以主導半徑誤差。 [1](<https://doi.org/10.1126/science.adj2610>) [2](<https://pure.mpg.de/rest/items/item_3652495_1/component/file_3652612/content>)

成立條件：小誤差一階展開，主要誤差源以論文所列不確定度合併。N 的多光子交換項需要核結構輸入。

## 證據與結果

由三條已公布的躍遷能量與精細分裂理論約束，重算 E_LS=1258.598598 meV、r_h=1.9700720 fm。半徑的實驗與理論不確定度各為 0.0001179、0.0009283 fm，合成 0.0009357 fm，對應作者報告的 1.97007(94) fm。 [1](<https://doi.org/10.1126/science.adj2610>) [2](<https://pure.mpg.de/rest/items/item_3652495_1/component/file_3652612/content>)

證據閱讀範圍：full-text
限制：用了已經擬合及取整的三條線能量、線誤差與理論補正。此核對沒有重做 X 光事件的選擇或線形擬合。

不加精細分裂先驗時，三線的 L、H 與 F 各為 1258.612385、−166.484500、144.956940 meV。最後一項與刊載的 144.958 meV 差 0.00106 meV，遠小於實驗所列的 0.114 meV 不確定度。 [1](<https://doi.org/10.1126/science.adj2610>) [2](<https://pure.mpg.de/rest/items/item_3652495_1/component/file_3652612/content>)

證據閱讀範圍：full-text
限制：核算採已取整的輸入，保留第三位小數的小差異。只有第一項是 2P₁/₂ 與 2S₁/₂ 重心之差。

## 方法

- 緲子原子脈衝雷射光譜與延遲 X 光標記
- 依自旋多重態建立線性反問題
- 加權最小平方估計與共同系統誤差傳遞

## 未解問題

- 若新的三光子交換計算縮小了 N 的不確定度，縮小到哪個量級後，三個線心的統計誤差會與理論貢獻相當？（編輯延伸提案）[1](<https://doi.org/10.1126/science.adj2610>) [2](<https://pure.mpg.de/rest/items/item_3652495_1/component/file_3652612/content>)
- 若普通氦離子光譜日後獨立限制 r_h，可否把 E_LS 反過來當作 N 的實驗估計？比較時，哪些共同的 QED 輸入會造成相關性？（編輯延伸提案）[1](<https://doi.org/10.1126/science.adj2610>) [2](<https://pure.mpg.de/rest/items/item_3652495_1/component/file_3652612/content>)

## 重現研究設計：從三個公布的能量差解出氦三核半徑

輸入：Science 正文式 (5)–(10)、(16)–(17) 的躍遷能量與核結構項，精細分裂理論約束 144.979(5) meV。數值與單位列於 check_helion.py。

1. 執行 python3 check_helion.py，每個躍遷先扣除 2P 子能階固定偏移。
2. 解三個線性方程得到自由的 L、H、F，核對文中式 (11)–(13)。
3. 用理論 Fth 扣去第一與第二條線的精細分裂，按線誤差加權解兩個參數。
4. 將 L 換成 r_h，分別傳遞線心、精細分裂與核結構的不確定度。

基線：期刊所列蘭姆位移 1258.598(48)(3) meV、電荷半徑 1.97007(94) fm。

診斷：
- 檢查精細分裂的共同不確定度是否以同一來源傳遞。
- 另列出不加 Fth 的三參數解及由取整輸入帶來的差值。

交付：
- 三參數與兩參數擬合結果
- 半徑與實驗／理論標準不確定度

計算資源：Python 3、NumPy，已離線執行。
範圍：重算從公布線能量到半徑的反演與一階誤差預算。未重跑 OpenScience 的事件解析與雷射光譜軟體。
預期用途：有約束時的半徑約 1.9700720 fm，總標準不確定度 0.0009357 fm。

## 已執行的數值核對

由三線重算有約束的蘭姆位移 1258.598598 meV、氦三核半徑 1.9700720±0.0009357 fm。執行 python3 check_helion.py，需 NumPy。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G06-006/check_helion.py)

## 本機來源材料

材料清單：sources/global-frontier/G06-006/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [3](<https://www.psi.ch/en/news/media-releases/new-standards-in-nuclear-physics>) 先分辨雷射光子與用來標記事件的 X 光。
- [2](<https://pure.mpg.de/rest/items/item_3652495_1/component/file_3652612/content>) 從式 (8)–(10) 手算自由解，再看理論精細分裂加入後的改變。
- [4](<https://doi.org/10.25358/openscience-11269>) 擴充到更上游的線形分析前，查閱作者所列資料與軟體入口。

## 參考文獻

[1] Karsten Schuhmann 等, CREMA Collaboration. The helion charge radius from laser spectroscopy of muonic helium-3 ions. 2025. Science 388, 854–858，已出版. https://doi.org/10.1126/science.adj2610
DOI: 10.1126/science.adj2610
查核範圍：對讀期刊典藏全文的三條量測、式 (8)–(18) 的能階與核結構補正，以及理論誤差。

[2] Karsten Schuhmann 等, CREMA Collaboration. The helion charge radius from laser spectroscopy of muonic helium-3 ions — journal text. 2025. 馬普學會典藏之期刊全文. https://pure.mpg.de/rest/items/item_3652495_1/component/file_3652612/content
DOI: 10.1126/science.adj2610
查核範圍：原文第 854–856 頁核對 PSI 作者隸屬、三線各自的能量誤差、F=1 混合與 15.499(378) meV 的核結構項。

[3] Paul Scherrer Institute. New standards in nuclear physics. 2025. PSI 研究成果說明. https://www.psi.ch/en/news/media-releases/new-standards-in-nuclear-physics
DOI: 未提供
查核範圍：核對 CHRISP 測量場址、緲子氦三的共振偵測及與普通氦的比較範圍。

[4] Karsten Schuhmann 等. The helion charge radius from laser spectroscopy of muonic helium-3 ions — OpenScience data and analysis software. 2025. 作者列於期刊參考文獻 56 的 OpenScience 資料與分析軟體. https://doi.org/10.25358/openscience-11269
DOI: 10.25358/openscience-11269
查核範圍：以期刊第 858 頁資料可用性聲明與文獻 56 查核 DOI。此次以刊載線心核算，未下載資料庫內事件檔。

[5] CREMA Collaboration, Karsten Schuhmann 等. The helion charge radius from laser spectroscopy of muonic helium-3 ions — author manuscript. 2023. 作者預印本，首版於 2023 年發布. https://arxiv.org/abs/2305.11679
DOI: 10.48550/arXiv.2305.11679
查核範圍：對讀作者稿第 III–V 節的線心、矩陣元素與加入 F 理論值的動機；本文數值基準採期刊版。


---

# 四十個獨立檢定，為什麼名目 5% 會變成 5.83%？

Average calibration and false discovery inflation under independent compound p-values

學門：M06, M08
機構：芝加哥大學與劍橋大學統計實驗室
關係：芝加哥大學統計系 Rina Foygel Barber 與劍橋大學統計實驗室 Richard J. Samworth 共同提出並證明有限樣本界，並以 Upworthy 標題實驗說明檢定力的差異。
機構 ni2026-042：Barber 署名芝加哥大學統計系。 [1](<https://doi.org/10.1093/jrsssb/qkag116>) [4](<https://stat.uchicago.edu/people/profile/rina-foygel-barber/>)
機構 ni2026-027：Samworth 署名劍橋大學，系所著作目錄收錄本篇。 [1](<https://doi.org/10.1093/jrsssb/qkag116>) [5](<https://www.statslab.cam.ac.uk/person/rjs57>)
狀態：已用有理數完整枚舉附錄 B.1、B.2 的分布並核對兩個原文結果。
查核：2026-12-01

## 研究問題

當各檢定彼此獨立，但 p 值僅具複合有效性，Benjamini–Hochberg 程序選出的項目能否維持名目錯誤發現率？

在許多變數同時受測時，可以借用其他檢定的樣本來提高檢定力。若校準只在群組平均下成立，某個真虛無可能總是取得偏小的 p 值。這篇論文把偏差可能造成的錯誤發現率膨脹寫成有限樣本的不等式。

## 前沿意義

置換次數少時，跨實驗合併參考分布能提高解析度。實務上需要知道以此得到的檢定力改善，要承擔多少有限樣本誤差。

## 先備理論

- 離散分布與累積分布函數
- 順序統計量與階梯式多重檢定
- 錯誤發現比例與其期望

## 形式系統

```text
FDR = E[V/(R∨1)]，Σᵢ∈H₀ Pr(pᵢ≤t)≤mt
```

- m 是檢定總數，α 是名目水準，H₀ 是真虛無索引。
- R 是拒絕數，V 是其中誤拒數，R∨1 表示 max(R,1)。

假設：
- 本文核算的是獨立的離散複合 p 值。概率取在事先指定的分布下。

控制每個固定門檻下的平均小值個數，和控制資料選出的隨機門檻下的錯誤比例，是兩個不同的條件。

## 核心理論推導

### 1. 把控制條件寫在正確的層次

```text
Σᵢ∈H₀ Pr(pᵢ≤t) ≤ mt，0≤t≤1
```

逐一有效的 p 值各自滿足 Pr(pᵢ≤t)≤t。複合條件只限定真虛無群組的小 p 值期望總數，容許個別檢定經常報出很小的值。 [1](<https://doi.org/10.1093/jrsssb/qkag116>) [2](<https://arxiv.org/html/2507.21465v2>)

成立條件：H₀ 為真虛無的索引，m 包括全部檢定。

### 2. 確認 BH 門檻隨排序改變

```text
R=max({r: p₍ᵣ₎≤αr/m}∪{0})
```

先將數值由小排到大，再找最大的合格名次。第 R 個通過時，較早的名次即使未各自跨過自己的線，也屬於這次發現。 [1](<https://doi.org/10.1093/jrsssb/qkag116>) [2](<https://arxiv.org/html/2507.21465v2>)

成立條件：含等號，R=0 時不拒絕任何項目。

### 3. 用四十個檢定還原反例的分布

```text
α=1/20，m=40，k=(2α)⁻¹=10
```

有 12 個真虛無。第一個在 3/80 與 1 間等機率抽樣，第二個固定為 1/40，另外十個為 1。其餘 28 個假虛無中，十九個為 1/40、九個為 3/80。只有第一個值會變動，獨立性自動成立。 [2](<https://arxiv.org/html/2507.21465v2>)

成立條件：採作者命題二的 k 為整數且 m≥3k 的情形。

### 4. 逐一檢查分布跳點

```text
Σ Fᵢ(1/40)=1，Σ Fᵢ(3/80)=3/2，Σ Fᵢ(1)=12
```

真虛無的期望個數在前兩個跳點恰等於 40t，其間保持不變，因此滿足複合條件。第二項必取 1/40，明確違反逐項有效的要求。 [2](<https://arxiv.org/html/2507.21465v2>)

成立條件：累積分布右連續，跳點之外的上界 40t 持續增大。

### 5. 按機率加權兩種錯誤比例

```text
FDR=(1/2)(2/30)+(1/2)(1/20)=7/120
```

若第一項取小值，排序在第 30 項碰到門檻，共有兩個錯誤。若第一項取 1，最大的合格名次為 20，只有一個錯誤。必須先算每次的錯誤比例，再按分布平均。 [1](<https://doi.org/10.1093/jrsssb/qkag116>) [2](<https://arxiv.org/html/2507.21465v2>)

成立條件：FDP=V/max(R,1)，V 是拒絕的真虛無數。

### 6. 將反例與普遍上界放在一起

```text
(7/120)/(1/20)=7/6；FDR≤1.93α（獨立情形）
```

具體反例給出最壞情形常數的下限；論文另由定理一給出對所有獨立複合 p 值均成立的上限。在 α=0.05 時兩端對應 5.8333% 與 9.65%。 [1](<https://doi.org/10.1093/jrsssb/qkag116>) [2](<https://arxiv.org/html/2507.21465v2>)

成立條件：下限指存在一個分布可達，不是所有重複實驗的保底錯誤率。

## 證據與結果

在命題二的獨立構造中，名目 α=0.05 時，精確錯誤發現率為 7/120，即 5.8333%，為名目的 7/6 倍。 [1](<https://doi.org/10.1093/jrsssb/qkag116>) [2](<https://arxiv.org/html/2507.21465v2>)

證據閱讀範圍：full-text
限制：數值是特定分布的期望。個別研究的真實錯誤比例還取決於其資料生成過程。

作者也對全部虛無成立的情形構造 FDR=α+α²/4。α=0.05 時，我們枚舉六種結果得到 81/1600，即 5.0625%。 [1](<https://doi.org/10.1093/jrsssb/qkag116>) [2](<https://arxiv.org/html/2507.21465v2>)

證據閱讀範圍：full-text
限制：全域虛無下，只要有一個發現，當次 FDP 就是 1。這與前一個混合真、假虛無例子的計數不同。

## 方法

- 以分布跳點驗證複合超均勻條件。
- 獨立實作 BH，對離散支撐逐一排序並記錄 (R,V)。
- 利用有理數加權，消除模擬抽樣誤差及浮點門檻的等號問題。

## 未解問題

- 哪些比獨立更弱的相依條件，仍能讓有限樣本的 FDR 上限保持為不隨檢定數增長的常數倍 α？（來源提出）[1](<https://doi.org/10.1093/jrsssb/qkag116>)
- 固定 m=40 且讓每個 p 值最多取三個值，能否找到比 7/6 更大的膨脹率？如何證明搜尋出的分布符合每一個門檻的複合條件？（編輯延伸提案）[1](<https://doi.org/10.1093/jrsssb/qkag116>) [2](<https://arxiv.org/html/2507.21465v2>)

## 重現研究設計：完整枚舉兩個解析反例

輸入：作者稿附錄 B.1、B.2 所定義的機率質量和支撐點。

1. 在同一個模型中標明真虛無索引及各點機率。
2. 逐一驗證支撐點的累積期望數不超過 mt。
3. 執行 python3 check_compound_bh.py，在每個狀態排序求 R 與 V。
4. 對照 (30,2)、(20,1) 及全域虛無的解析結果。

基線：命題二及命題五的有限支撐分布。

診斷：
- 按錯誤比例而非合併後的錯誤總數計算期望。
- BH 在門檻相等時納入該名次，並檢查兩種狀態的拒絕數。

交付：
- 可離線執行的精確分數枚舉程式
- 三個名目水準與一個全域虛無交叉核對

計算資源：Python 標準函式庫 fractions 及 itertools。
範圍：重算兩個原文構造。作者的 Upworthy 實證另附原始筆記本，本程式驗收範圍限於數學反例。
預期用途：混合例的比值均為 7/6，全域虛無例得到 81/1600。

## 已執行的數值核對

Python 有理數枚舉重得 7α/6。名目 5% 時為 7/120；另在全域虛無構造重得 81/1600。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G06-007/check_compound_bh.py)

## 本機來源材料

材料清單：sources/global-frontier/G06-007/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1093/jrsssb/qkag116>) 先讀式 (2)、定理一與命題二，分辨存在性與普遍上界。
- [2](<https://arxiv.org/html/2507.21465v2>) 跟著附錄 B 的支撐點與計數重算。
- [3](<https://github.com/rinafb/FDR_compound/blob/9608bcfbfdf20e61d53def8f989bdf1fb2e81fdf/Upworthy_data_BH.ipynb>) 對照實證如何定義置換分布，以及跨文章合併的步驟。

## 參考文獻

[1] Rina Foygel Barber, Richard J. Samworth. False discovery rate control with compound p-values. 2026. Journal of the Royal Statistical Society Series B，已刊. https://doi.org/10.1093/jrsssb/qkag116
DOI: 10.1093/jrsssb/qkag116
查核範圍：查讀定理一、命題二、全域虛無情形、第 4 節表一與第 5.2 節。

[2] Rina Foygel Barber, Richard J. Samworth. False discovery rate control with compound p-values. 2026. arXiv v2 作者稿，含附錄. https://arxiv.org/html/2507.21465v2
DOI: 10.48550/arXiv.2507.21465
查核範圍：核對附錄 B.1、B.2 的離散分布、獨立性、兩種門檻以及錯誤發現率。

[3] Rina Foygel Barber, Richard J. Samworth. FDR_compound — Upworthy_data_BH.ipynb. 2026. 作者公開實驗筆記本. https://github.com/rinafb/FDR_compound/blob/9608bcfbfdf20e61d53def8f989bdf1fb2e81fdf/Upworthy_data_BH.ipynb
DOI: 未提供
查核範圍：查閱按文章與標題去重、篩選含數字與無數字標題、置換及 BH 統計量等程式。此次實作另寫程式重算數學反例。

[4] University of Chicago Department of Statistics. Rina Foygel Barber — Department of Statistics. 2024. 芝加哥大學統計系教師頁. https://stat.uchicago.edu/people/profile/rina-foygel-barber/
DOI: 未提供
查核範圍：核對作者任職與高維統計、多重檢定研究方向。

[5] University of Cambridge Statistical Laboratory. Professor Richard Samworth — Statistical Laboratory. 頁面未標年份. 劍橋大學統計實驗室教師頁. https://www.statslab.cam.ac.uk/person/rjs57
DOI: 未提供
查核範圍：核對合作者隸屬及該論文列於其著作。


---

# M87* 的亮區轉了三十度，怎樣仍能辨認同一尺度的環？

Separating ring diameter from azimuthal brightness in the 2018 M87* visibilities

學門：E05, P06, X01
機構：周界理論物理研究所／事件視界望遠鏡合作組
關係：Avery Broderick 同時隸屬加拿大周界理論物理研究所及滑鐵盧大學。周界的機構報導記錄了滑鐵盧團隊在資料取得設備方面的工作。論文、跨洲觀測與影像管線屬整個 EHT 合作組。
機構 ni2026-413：Avery Broderick 同時隸屬加拿大周界理論物理研究所及滑鐵盧大學。周界的機構報導記錄了滑鐵盧團隊在資料取得設備方面的工作。論文、跨洲觀測與影像管線屬整個 EHT 合作組。 [1](<https://doi.org/10.1051/0004-6361/202347932>) [2](<https://perimeterinstitute.ca/news/m87-one-year-later-proof-persistent-black-hole-shadow>)
狀態：已由 2018 年 4 月 21 日單一頻帶的公開校準資料核對低谷尺度
查核：2026-12-01

## 研究問題

如果沒有完整影像，哪些干涉訊號已能限制環徑？持續存在的環與隨時間改變的亮區可以如何分辨？

黑洞附近的環狀輻射在 2018 年最亮的方向改變了，但中位環徑仍落在前一年的範圍內。干涉儀量測的是不同方向和長度的空間頻率。徑向尺度與方位亮度會以不同的方式改變這些量，因此可先在能見度平面提出可檢查的預測，再回到成像結果。

## 前沿意義

跨年比較把吸積電漿的時間變化與黑洞周圍引力透鏡留下的穩定尺度放在同一觀測中。不同陣列覆蓋與校準模型可能仿造部分影像變化，必須在量測空間再作診斷。

## 先備理論

- 超長基線干涉與複能見度
- 二維傅立葉轉換與貝索函數
- 增益誤差、閉合相位與稀疏取樣

## 形式系統

```text
I(r)=Fδ(r−d/2)/(πd) ⇒ V(q)=F J₀(πdq)
```

- d 是以弧度表示的環直徑，F 是總流量密度，q=√(u²+v²) 以觀測波長為單位。
- J₀ 為零階第一類貝索函數。Gλ 表示十億個波長，Jy 是流量密度單位。

假設：
- 此簡式採平坦天區、零寬度、圓對稱的輻射環。真實 M87* 的厚度與不對稱須由更豐富的模型估計。

基線越長就量到越細的角尺度。不同位置的電波在特定基線互相抵消，能見度振幅的第一個低谷讓環的角尺度可受限制。

## 核心理論推導

### 1. 找出儀器真正量到的量

```text
V(u,v)=∫I(l,m) exp[−2πi(ul+vm)] dl dm
```

兩站訊號的複互相關對應天空亮度的一個傅立葉分量。地球自轉改變投影基線，因而在同一晚從不同方向取樣。 [1](<https://doi.org/10.1051/0004-6361/202347932>) [3](<https://github.com/eventhorizontelescope/2024-D01-01/tree/fda41da417419fd9b54505ea3fa70a8cf6fb60ec>)

成立條件：窄頻、小視場近似，亮度在一次相干積分時間內穩定。

### 2. 為何需要閉合量

```text
Vᵒᵇˢᵢⱼ=gᵢgⱼ*Vᵢⱼ；Ψᵢⱼₖ=arg(VᵒᵇˢᵢⱼVᵒᵇˢⱼₖVᵒᵇˢₖᵢ)
```

同一時刻三邊相乘後，站點相位誤差成對消去，剩餘正的振幅因子不改變相位。這給非對稱亮度提供相對可靠的約束。 [1](<https://doi.org/10.1051/0004-6361/202347932>) [4](<https://doi.org/10.3847/2041-8213/ab0ec7>)

成立條件：基線須構成同時觀測的三角形；非站點型誤差和低訊雜比仍要處理。

### 3. 用薄環的積分得到可比較的尺度

```text
∫₀²π exp[−2πiqR cosφ] dφ = 2πJ₀(2πqR)
```

將半徑 R=d/2 的環代入能見度積分。圓對稱使基線方向無關，對方位角積分正好產生 J₀。由 q=0 時的振幅歸一化回總流量。 [1](<https://doi.org/10.1051/0004-6361/202347932>) [4](<https://doi.org/10.3847/2041-8213/ab0ec7>)

成立條件：此步算理想化近似，沒有將較遠的噴流發射加入影像。

### 4. 從第一個抵消位置預測基線

```text
q₁=j₀,₁/(πd)，j₀,₁≈2.40482556
```

代入 2018 年中位環徑 43.3 微角秒，先乘 π/(180×3600×10⁶) 化成弧度，即得 3.646456 Gλ。此處使用作者已成像的直徑作可檢驗的反向預測。 [1](<https://doi.org/10.1051/0004-6361/202347932>) [3](<https://github.com/eventhorizontelescope/2024-D01-01/tree/fda41da417419fd9b54505ea3fa70a8cf6fb60ec>)

成立條件：有限厚度、非對稱結構與量測雜訊可使振幅低谷移動並保留非零底值。

### 5. 把方位亮度和徑向尺度分開

```text
I(R,φ)∝1+a cos(φ−φ₀) ⇒ V/F=J₀(z)−ia cos(ψ−φ₀)J₁(z)，z=πdq
```

旋轉亮區改變的是一階方位諧波。即使平均半徑固定，某些基線方向的虛部也會變化，低谷可能被填平。保留有向基線與閉合相位才能約束 φ₀。 [1](<https://doi.org/10.1051/0004-6361/202347932>) [4](<https://doi.org/10.3847/2041-8213/ab0ec7>)

成立條件：只保留小視場、窄環的一階亮度調制；ψ 是基線方位。這是原文形態比較的教學模型。

### 6. 將模型放回實際取樣的基線

```text
Aₖ=median{ |Vⱼ| : k/4 ≤ qⱼ/Gλ < (k+1)/4 }
```

取 4 月 21 日頻帶 1 的 HOPS 校準十秒 Stokes I 表。在 3.0–4.25 Gλ 內比較至少 30 筆資料的 0.25 Gλ 箱，3.50–3.75 Gλ 的中位振幅 0.042060 Jy 最低。 [3](<https://github.com/eventhorizontelescope/2024-D01-01/tree/fda41da417419fd9b54505ea3fa70a8cf6fb60ec>) [1](<https://doi.org/10.1051/0004-6361/202347932>)

成立條件：這是已指定單日、單頻帶與分箱的尺度檢查，沒有使用其他頻帶、幾何模型或多日影像。振幅取絕對值本身有正偏差。

## 證據與結果

EHT 2018 年成像分析得中位環徑 43.3 微角秒，上、下區間為 +1.5、−3.1 微角秒。相對 2017 年，最亮方向約轉動 30°。 [1](<https://doi.org/10.1051/0004-6361/202347932>) [4](<https://doi.org/10.3847/2041-8213/ab0ec7>)

證據閱讀範圍：full-text
限制：這是輻射環的角尺度與方位比較。事件視界的物理直徑需要引力與輻射傳輸模型，也不由亮區兩個年分的位置直接決定。

讀入 5,073 筆 213.071 GHz 的公開紀錄，最低箱有 129 筆。由已刊直徑預測的薄環零點位於該箱，兩鄰箱中位振幅分別為 0.064676 及 0.056381 Jy。 [3](<https://github.com/eventhorizontelescope/2024-D01-01/tree/fda41da417419fd9b54505ea3fa70a8cf6fb60ec>) [1](<https://doi.org/10.1051/0004-6361/202347932>)

證據閱讀範圍：full-text
限制：單一徑向低谷可與多種亮度結構相容。原論文的環徑及其區間來自更完整的成像與模型比較。

## 方法

- 校準後複能見度與閉合量
- 圓諧波的 Hankel 轉換
- 依基線長度分箱與中位振幅核對

## 未解問題

- 若按基線方位再分組，同一個 q 箱是否仍落在最低點？如何區分方位亮度結構與站點取樣密度的影響？（編輯延伸提案）[1](<https://doi.org/10.1051/0004-6361/202347932>) [3](<https://github.com/eventhorizontelescope/2024-D01-01/tree/fda41da417419fd9b54505ea3fa70a8cf6fb60ec>)
- 在相同的基線覆蓋和增益模型下，對兩年資料分別擬合共有環徑與獨立亮區，哪個新增參數最能解釋閉合相位的改變？（編輯延伸提案）[1](<https://doi.org/10.1051/0004-6361/202347932>) [4](<https://doi.org/10.3847/2041-8213/ab0ec7>) [3](<https://github.com/eventhorizontelescope/2024-D01-01/tree/fda41da417419fd9b54505ea3fa70a8cf6fb60ec>)

## 重現研究設計：從校準資料找環形結構的第一個基線低谷

輸入：將單頻帶 CSV 及 check_ring.py 放在同一目錄。

1. 確認資料表頭為 MJD 58228、213.071 GHz。
2. 將 U、V 化成以 Gλ 表示的距離，使用 0.25 Gλ 箱。
3. 執行 python3 check_ring.py，比對相鄰箱的中位能見度振幅。
4. 把 43.3 微角秒換算成薄環第一個零點，檢查是否在最低箱內。

基線：EHT 論文環徑及 ODC-PDDL 公開 Stokes I 表。

診斷：
- 保留同一日期、頻帶和校準管線。
- 輸出每箱樣本數，注意未等權重覆蓋所有方向。

交付：
- 未改動的校準後表格
- 核對程式、分箱與單位換算

計算資源：已使用 Python 3 標準函式庫在本機執行。
範圍：重算校準後資料的徑向尺度診斷；多日觀測、校準重作及全影像反演另需其他資料與管線。
預期用途：43.3 微角秒預測 3.646456 Gλ；該半開分箱的中位振幅是 0.042060 Jy。

## 已執行的數值核對

單日實測最低箱位在 3.50–3.75 Gλ。43.3 微角秒薄環的第一個零點為 3.646456 Gλ。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G05-001/check_ring.py)

## 本機來源材料

材料清單：sources/global-frontier/G05-001/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [4](<https://doi.org/10.3847/2041-8213/ab0ec7>) 先辨認第一年度的量測對象。
- [1](<https://doi.org/10.1051/0004-6361/202347932>) 找出跨年具有一致尺度與顯著變動的物理量。
- [3](<https://github.com/eventhorizontelescope/2024-D01-01/tree/fda41da417419fd9b54505ea3fa70a8cf6fb60ec>) 進入原始表格測試薄環近似。
- [2](<https://perimeterinstitute.ca/news/m87-one-year-later-proof-persistent-black-hole-shadow>) 確認資料量測與設備建置的機構分工。

## 參考文獻

[1] The Event Horizon Telescope Collaboration. The persistent shadow of the supermassive black hole of M 87. I. Observations, calibration, imaging, and analysis. 2024. Astronomy & Astrophysics 681, A79. https://doi.org/10.1051/0004-6361/202347932
DOI: 10.1051/0004-6361/202347932
查核範圍：核對摘要、2018 年校準與幾何模型段落、環徑和亮區方位的跨年比較。

[2] Perimeter Institute. M87* One Year Later: Proof of a persistent black hole shadow. 2024. 周界研究所機構報導. https://perimeterinstitute.ca/news/m87-one-year-later-proof-persistent-black-hole-shadow
DOI: 未提供
查核範圍：核對 Avery Broderick 的隸屬與滑鐵盧團隊參與觀測設備的說明。

[3] The Event Horizon Telescope Collaboration. 2018 M87 EHT Results: Calibrated Data, 2024-D01-01. 2024. EHT 固定 Git 資料版本. https://github.com/eventhorizontelescope/2024-D01-01/tree/fda41da417419fd9b54505ea3fa70a8cf6fb60ec
DOI: 未提供
查核範圍：下載 4 月 21 日 HOPS、b1、10 秒的 Stokes I 表並逐列核算，資料授權 ODC-PDDL。

[4] The Event Horizon Telescope Collaboration. First M87 Event Horizon Telescope Results. I. The Shadow of the Supermassive Black Hole. 2019. Astrophysical Journal Letters 875, L1. https://doi.org/10.3847/2041-8213/ab0ec7
DOI: 10.3847/2041-8213/ab0ec7
查核範圍：對讀 2017 年的環徑、能見度與輻射環解讀，作為跨年基準。


---

# 從質子的發射角，怎樣讀出奇異強子的自旋關聯？

Reading strange-hadron spin correlations through parity-violating decays

學門：P08, P05, M06
機構：美國布魯克黑文國家實驗室／STAR 合作組
關係：量測在布魯克黑文國家實驗室 RHIC 的 STAR 偵測器進行，論文由國際 STAR 合作組共同署名。BNL 的機構報導另說明該所團隊參與量測與詮釋。
機構 ni2026-205：量測在布魯克黑文國家實驗室 RHIC 的 STAR 偵測器進行，論文由國際 STAR 合作組共同署名。BNL 的機構報導另說明該所團隊參與量測與詮釋。 [1](<https://doi.org/10.1038/s41586-025-09920-0>) [4](<https://www.bnl.gov/newsroom/news.php?a=122738>)
狀態：已核對短程配對的統計與系統誤差、角分布斜率及已刊顯著度
查核：2026-12-01

## 研究問題

近距離 Λ 與反 Λ 的衰變產物如何保留自旋訊息？如何區分兩體關聯、各粒子的平均極化、以及量子糾纏？

Λ 與反 Λ 經弱作用衰變時，子代質子的發射方向會攜帶母粒子自旋的訊息。研究在兩個衰變各自的母粒子靜止系讀出方向，再以開角的統計分布估計雙粒子自旋關聯。結果限制的是強子化之後仍可觀察到的相對極化。

## 前沿意義

強子化把帶色夸克轉成偵測器可見的無色強子，其中哪些自旋資訊得以存留，牽涉低能 QCD 的非微擾動力學。此研究提供可用來判別模型的角分布與角距離依賴。

## 先備理論

- 自旋 1/2 密度矩陣與泡利算符
- 弱衰變的宇稱不守恆與自旋分析能力
- 事件混合與帶背景的角分布估計

## 形式系統

```text
(1/N) dN/dx = [1 + αΛ αΛ̄ P x]/2，x=cos θ*
```

- αΛ=+0.747、αΛ̄=−0.757 是作者採用的兩個弱衰變參數。
- P 是雙超子相對極化，θ* 為分別變換到母粒子靜止系的質子、反質子動量方向的開角。

假設：
- 使用相容的軸慣例，對共同方位積分並校正角度接受率。

開角分布的線性項可提供雙粒子觀測量。兩個衰變分析參數異號，因此正的母粒子相對極化對應下降的角分布。

## 核心理論推導

### 1. 為每個母粒子建立自旋分析器

```text
p(n|s)=(1+α s·n)/(4π)
```

宇稱不守恆的弱衰變使正反方向出現不對稱，衰變質子方向 n 因此成為帶已知分析能力 α 的自旋探針。事件中的 Λ 和反 Λ 要各自 boost 到母粒子靜止系。 [1](<https://doi.org/10.1038/s41586-025-09920-0>) [2](<https://arxiv.org/abs/2506.05499>)

成立條件：n 是衰變質子或反質子的單位方向。單粒子極化為零仍可有雙體關聯。

### 2. 兩個衰變方向決定相關張量的一個投影

```text
Cᵢⱼ=Tr[ρ σᵢ⊗σⱼ]，p(n,m)∝1+…+α₁α₂ nᵀCm
```

將兩個自旋分析器的機率核作用到雙粒子密度矩陣。一次項只依賴個別極化，雙線性項容納兩者相關。不同 ρ 可能有相同的這一個投影。 [1](<https://doi.org/10.1038/s41586-025-09920-0>) [2](<https://arxiv.org/abs/2506.05499>)

成立條件：兩者在測得的衰變階段分別由各自分析器讀出，軸與正反粒子號誌一致。

### 3. 對同時旋轉平均得到開角分布

```text
⟨nᵢmⱼ⟩共同方位|x = (x/3)δᵢⱼ，P=Tr C/3
```

固定 x=n·m，再對整個方向對作共同旋轉。對稱性留下單位矩陣，取跡決定係數。單方向一次項積掉，無關聯時 x 在 [−1,1] 上均勻。 [2](<https://arxiv.org/abs/2506.05499>) [1](<https://doi.org/10.1038/s41586-025-09920-0>)

成立條件：此為理想接受率下對式 (1) 的導讀。未校正儀器接受率時，旋轉平均未必等同實際直方圖。

### 4. 從量測樣本消除選樣幾何與非訊號配對

```text
N_corr(x) ∝ N_same(x)/N_mixed(x)，s=αΛ αΛ̄ P
```

實際分析要分別處理含訊號及背景的樣本，以動量與方向相近條件混合不同事件估計接受率，回到校正並扣背景的分布估計斜率 s。用同號與較遠配對檢查基線。 [2](<https://arxiv.org/abs/2506.05499>) [1](<https://doi.org/10.1038/s41586-025-09920-0>) [3](<https://doi.org/10.17182/hepdata.159491.v1/t1>)

成立條件：混合事件要有足夠統計並保留實驗選擇。上式只寫出接受率校正的骨架，實際流程與背景正規化須依作者 Methods。

### 5. 從誤差傳播核對近程訊號

```text
P=0.181，σP=√(0.035²+0.022²)=0.041340，P/σP=4.37832
```

將列出的統計與系統不確定度以二次方合成，得到與文章報告精度相同的 4.4 個標準差。帶入衰變係數可預測方括號內斜率約 −0.102352。 [2](<https://arxiv.org/abs/2506.05499>) [1](<https://doi.org/10.1038/s41586-025-09920-0>)

成立條件：此顯著度是以公布誤差作高斯近似的核算，沒有重作粒子軌跡重建或完整擬合。

### 6. 構造一個有關聯又可分的反例

```text
ρ₊=∫ |n,n⟩⟨n,n| dΩ/(4π) ⇒ C=I/3，P=1/3
```

每個純態都是兩個相同方向自旋的乘積態。隨機方向混合後，兩個邊際密度矩陣都無極化，仍給正的雙體 P。再與完全混合態按權重混合便能連續降低 P，包含作者的中心值。 [2](<https://arxiv.org/abs/2506.05499>) [1](<https://doi.org/10.1038/s41586-025-09920-0>)

成立條件：這個反例只檢查「P>0 是否足以證明糾纏」的邏輯，沒有替強子化擬合一個微觀狀態。

## 證據與結果

在 √s=200 GeV 的質子碰撞中，作者對 |Δy|<0.5、|Δφ|<π/3 的短程 ΛΛ̄ 對報告 P=0.181±0.035（統計）±0.022（系統），約 4.4σ。 [1](<https://doi.org/10.1038/s41586-025-09920-0>) [2](<https://arxiv.org/abs/2506.05499>)

證據閱讀範圍：full-text
限制：強子末態受到重子共振衰變的饋入；把結果追溯至真空夸克對及其量子態需要額外模型。

作者的短程同號對與遠程配對和零相容。本站按式 (1) 核算，短程異號對的 f(+1)/f(−1)=0.814303。 [1](<https://doi.org/10.1038/s41586-025-09920-0>) [2](<https://arxiv.org/abs/2506.05499>) [3](<https://doi.org/10.17182/hepdata.159491.v1/t1>)

證據閱讀範圍：full-text
限制：0.814303 是已報告斜率所推得的理想端點密度比。實驗有限角箱的計數比還要積分箱寬、扣除背景並校正接受率。

## 方法

- 不變質量挑選超子衰變樣本
- 事件混合、背景扣除與線性角度擬合
- 雙體密度矩陣與旋轉平均
- 依快度差及方位角差分箱

## 未解問題

- 如何在不只量 Tr C 的情況下增加對 Cᵢⱼ 各分量的辨識力？要用含自旋糾纏的密度矩陣詮釋訊號，實際角覆蓋與額外量測需滿足什麼條件？（編輯延伸提案）[2](<https://arxiv.org/abs/2506.05499>) [1](<https://doi.org/10.1038/s41586-025-09920-0>)
- 若依二次衰變頂點或母重子種類重新分層，如何區分角距離依賴來自原初自旋資訊損失，抑或來自不同饋入比例？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-025-09920-0>) [2](<https://arxiv.org/abs/2506.05499>) [3](<https://doi.org/10.17182/hepdata.159491.v1/t1>)

## 重現研究設計：以已刊數值核對顯著度與斜率符號

輸入：check_spin.py 內錄作者稿式 (1) 的衰變參數與短程配對的三個已刊數值。

1. 先讀圖 2 的短程與遠程條件。
2. 把統計與系統誤差平方相加再開根號。
3. 執行 python3 check_spin.py，由 P 和衰變參數求角分布斜率。
4. 將預測的端點比和已校正角分布的下降方向對照。

基線：論文 4.4σ，以及短程 ΛΛ̄ 的校正角分布。

診斷：
- 保留 αΛ̄ 的負號。
- 不要將 P 解讀成「多少比例的夸克對是糾纏態」。

交付：
- 核對程式與明列的輸入
- P 的合成不確定度、顯著度及角分布預測

計算資源：已使用 Python 3 標準函式庫在本機執行。
範圍：核算已公布的誤差與斜率。原始碰撞事件未公開，本次亦未重新擬合 HEPData 分箱。
預期用途：得到 4.37832σ、方括號內的斜率 −0.102352。

## 已執行的數值核對

以兩個公布誤差重算短程 P 的高斯顯著度為 4.37832σ，並核對衰變角度分布的斜率符號。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G05-002/check_spin.py)

## 本機來源材料

材料清單：sources/global-frontier/G05-002/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [4](<https://www.bnl.gov/newsroom/news.php?a=122738>) 定位加速器、探測器與研究團隊。
- [2](<https://arxiv.org/abs/2506.05499>) 由式 (1) 確立自旋至角分布的符號。
- [3](<https://doi.org/10.17182/hepdata.159491.v1/t1>) 辨認可取得的是已整理的實驗分箱。
- [1](<https://doi.org/10.1038/s41586-025-09920-0>) 查核結果與強子化解讀的依賴條件。

## 參考文獻

[1] The STAR Collaboration. Measuring spin correlation between quarks during QCD confinement. 2026. Nature 650, 65–71. https://doi.org/10.1038/s41586-025-09920-0
DOI: 10.1038/s41586-025-09920-0
查核範圍：核對摘要、配對分類、數據可用性與實驗歸屬。

[2] The STAR Collaboration. Measuring spin correlation between quarks during QCD confinement. 2025. 2025 年初稿，2026 年修訂 v2. https://arxiv.org/abs/2506.05499
DOI: 10.48550/arXiv.2506.05499
查核範圍：下載作者稿，核對式 (1)、圖 2、近程 P 的統計與系統誤差、事件混合及饋入處理。

[3] The STAR Collaboration. Figure 2 a) of Measuring spin correlation between quarks during QCD confinement. 2026. HEPData v1，短程配對圖表. https://doi.org/10.17182/hepdata.159491.v1/t1
DOI: 10.17182/hepdata.159491.v1/t1
查核範圍：確認資料作者、圖名、固定版本與永久識別碼；本站程式採用論文發表的擬合結果。

[4] Brookhaven National Laboratory. Scientists Capture a Glimpse into the Quantum Vacuum. 2026. 布魯克黑文官方研究報導. https://www.bnl.gov/newsroom/news.php?a=122738
DOI: 未提供
查核範圍：核對 RHIC、STAR 與研究機構的關係，對照合作組提出的物理解讀。


---

# 原子持續流過探測區，如何從十二毫米的路程讀到赫茲級譜線？

Spatial Rabi interrogation of continuously transported strontium atoms

學門：X06, P05, P03
機構：日本理化學研究所（RIKEN）先進光子研究中心／東京大學
關係：五位作者皆列 RIKEN 先進光子研究中心時空工學研究團隊的隸屬。Koki Nishida、Ryoto Takeuchi、Shoichi Okaba 與 Hidetoshi Katori 亦列東京大學；Shigenori Tsuji 另列 JEOL。研究用移動光晶格輸送超冷 ⁸⁸Sr 原子，在一段固定空間啟用時鐘躍遷。
機構 ni2026-106：五位作者皆列 RIKEN 先進光子研究中心時空工學研究團隊的隸屬。Koki Nishida、Ryoto Takeuchi、Shoichi Okaba 與 Hidetoshi Katori 亦列東京大學；Shigenori Tsuji 另列 JEOL。研究用移動光晶格輸送超冷 ⁸⁸Sr 原子，在一段固定空間啟用時鐘躍遷。 [1](<https://doi.org/10.1038/s41467-026-76017-1>) [4](<https://www.riken.jp/press/2026/20260807_1/index.html>)
狀態：已獨立計算圖 5 的穿越時間傅立葉寬度與表 1 中心位移預算
查核：2026-12-01

## 研究問題

把逐次開關脈衝改成空間區段時，什麼控制躍遷機率的寬度？窄譜線能對時鐘的連續運轉與準確度說明多少？

一道持續流動的原子束有空間結構：每顆原子先進入可被激發的區域，再在下游被探測。沿途的距離就是每顆原子的交互作用時間。把這段路程畫成有限時間窗，便能預測譜線寬度，並把「分得開兩個頻率」與「線中心有多少系統頻移」分開討論。

## 前沿意義

一般光鐘的準備與讀出會造成取樣死時間。將不同功能放在不同位置可維持原子供應，同時必須控制運動中的都卜勒位移、混合磁場以及探測前的態依賴損失。

## 先備理論

- 二能級 Rabi 振盪與有限時間傅立葉轉換
- 運動光晶格與 Lamb–Dicke 束縛
- 線寬、線中心、穩定度及準確度的差異

## 形式系統

```text
τ=L/u，弱驅動矩形窗 Δν_FWHM ≈ 0.885893/τ
```

- L 是混合場啟用時鐘躍遷的有效長度，u 為平移速度。
- Δν 以 Hz 表示，FWHM 是功率或激發機率的半高全寬。

假設：
- 此線寬式以弱驅動、均勻速度及理想矩形交互窗為基準，實際分析亦考慮磁場分佈及退相干。

原子停留的時間縮短，頻率解析度變差。窄線能幫助定位頻率，線中心仍須另做系統位移與統計誤差評估。

## 核心理論推導

### 1. 先用原子的路程建立時間軸

```text
y=y₀+ut，τ=(y_exit−y_entry)/u
```

以移動光晶格輸送原子，從進入混合區的時刻起算。作者的區間約 10 到 22 mm，速度 16 mm/s，對應 0.750 s 的交互時間。 [1](<https://doi.org/10.1038/s41467-026-76017-1>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13448705/>)

成立條件：不同位置的螢光來自不同原子。將位置等同於演化時間需穩態原子流、相似初態與窄速度分布。

### 2. 用局部磁場打開時鐘躍遷

```text
Ω(B)=α B √I_c，δν_Z≈βB²
```

弱磁場混合電子態，使原本強烈受抑制的 ⁸⁸Sr 時鐘躍遷受光場驅動。耦合強度與 B 成正比，二階 Zeeman 線中心位移卻隨 B² 變化，可用不同磁場分開測試。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13448705/>) [4](<https://www.riken.jp/press/2026/20260807_1/index.html>)

成立條件：弱混合近似，時鐘光強度及偏振方向固定。α 定義中的耦合須沿用作者頻率單位。

### 3. 以空間條紋估有效 Rabi 頻率

```text
Ω_eff=√[Ω²+(Δ−ν_c)²]，Pₑ(y)∝(Ω/Ω_eff)² sin²[π Ω_eff (y−y₀)/u]
```

轉至與雷射同旋的二能級系，運動時間由位置代入。掃描失諧時，條紋間距的變化讓研究者同時估共振中心及共振時的耦合。 [1](<https://doi.org/10.1038/s41467-026-76017-1>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13448705/>) [3](<https://doi.org/10.82337/1000014>)

成立條件：Ω、Δ 在這一式都以每秒週期數表示。實際偵測需用作者方式修正激發態與基態在下游移動中的差異損失。

### 4. 由有限窗推到半高寬

```text
A(δν) ∝ ∫₀^τ exp(2πiδνt)dt，P(δν)/P(0)=[sin(πδντ)/(πδντ)]²
```

以弱驅動的一階躍遷振幅積分。半高點滿足 (sin x/x)²=1/2，位在 x≈1.39156。正負兩側的距離相加得到全寬 2x/(πτ)。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13448705/>)

成立條件：此為弱驅動 Fourier 基準。強 π 脈衝、非矩形場形與弛豫各有不同譜形。

### 5. 檢查尺度後，再和實測展寬比對

```text
Δν_FWHM≈0.885893/0.750=1.181191 Hz
```

作者圖 5 報告 1.2 Hz。兩者差約 0.019 Hz，實驗數字只給到一位小數。側瓣被抑制及擬合所得的退相干率提供了額外診斷。 [1](<https://doi.org/10.1038/s41467-026-76017-1>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13448705/>) [3](<https://doi.org/10.82337/1000014>)

成立條件：取已公布的有效長度與速度，未對原始影像重新擬合。單一寬度相近不保證兩個模型的側瓣或線中心也相同。

### 6. 將中心位移與展寬放進不同的帳

```text
Σδν_i=−4.57−3.1+0−2.33+0.40=−9.60 Hz
```

作者表 1 在先扣晶格都卜勒位移後，另列磁場、照明、晶格與熱輻射等修正。其和與表列 −9.6 Hz 相符；圖 5 擬合中心 −10.4 Hz 尚有約 −0.8 Hz 差異。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13448705/>)

成立條件：將印出的五個誤差獨立平方加總得 0.430 Hz，表列總值 0.5 Hz。僅從已取位的欄位無法還原作者誤差預算的全部細節。

## 證據與結果

持續輸送原子時，圖 5 的時鐘譜半高全寬為 1.2 Hz。十二毫米的區段與 16 mm/s 的速度對應 0.750 s，矩形窗弱驅動預測 1.181191 Hz。 [1](<https://doi.org/10.1038/s41467-026-76017-1>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13448705/>) [4](<https://www.riken.jp/press/2026/20260807_1/index.html>)

證據閱讀範圍：full-text
限制：本實驗展示持續供應的探測步驟。要量出實際鐘頻長時間穩定度，仍須加入鎖定回授與獨立時間基準。

表 1 的非都卜勒中心位移和為 −9.60 Hz，圖 5 擬合中心 −10.4 Hz。作者討論了雜散直流電場與其他尚待估計的潛在因素。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13448705/>) [3](<https://doi.org/10.82337/1000014>)

證據閱讀範圍：full-text
限制：此數據無法單憑 0.8 Hz 的差異將偏移唯一歸因於某一來源。預算亦未包含可能的密度效應。

## 方法

- 空間定義的磁感應光譜
- 位置到交互時間的映射與態依賴損失修正
- 傅立葉窗、二能級線形與系統位移預算

## 未解問題

- 如何改變輸送速度和激發區長度，使 τ 保持不變而運動都卜勒項改變？這樣能檢查哪些線中心偏差，哪些仍與場形相混？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-026-76017-1>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13448705/>)
- 若把此方法整合進閉環時鐘，要量測哪些殘餘死時間、原子通量雜訊與探測背作用，才能把開環窄線換成對 Dick 效應的實證檢驗？（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13448705/>) [4](<https://www.riken.jp/press/2026/20260807_1/index.html>) [3](<https://doi.org/10.82337/1000014>)

## 重現研究設計：由已刊幾何與表列修正核算譜寬及線中心

輸入：check_rabi.py 內列有效區段、速度及正式論文表 1 的五個非都卜勒項。

1. 用毫米及毫米/秒求交互時間。
2. 對 (sin x/x)²=1/2 做二分搜尋，求兩半高點的頻率差。
3. 執行 python3 check_rabi.py，對照作者的 1.18 Hz 基準與 1.2 Hz 實測寬度。
4. 逐項加總表列修正，另計已取位的獨立誤差平方和。

基線：圖 5 及表 1 的數值，東京大學另有作者影像及分析程式。

診斷：
- 單側半高點須乘二才是 FWHM。
- 表 1 的都卜勒項已先扣除，不能重複計入五項總和。

交付：
- 離線核算程式
- 幾何時間、譜寬、非都卜勒修正與已取位誤差平方和

計算資源：已使用 Python 3 標準函式庫在本機執行。
範圍：核算幾何所預測的線寬與已刊中心校正，未重作原始螢光影像擬合。
預期用途：得到 0.750 s、1.181191 Hz 與 −9.60 Hz；圖 5 的最終中心仍依賴量測擬合。

## 已執行的數值核對

由空間尺度與速度重算 0.750 s 及 1.181191 Hz 的 Fourier 寬度，並核對表 1 的非都卜勒頻移總和。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G05-003/check_rabi.py)

## 本機來源材料

材料清單：sources/global-frontier/G05-003/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [5](<https://doi.org/10.1038/nature03541>) 先看光晶格如何限制原子的運動。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13448705/>) 由圖 2 的空間軌跡讀到圖 5 的頻域峰形。
- [3](<https://doi.org/10.82337/1000014>) 定位重新擬合原始影像所需的資料與程式。
- [4](<https://www.riken.jp/press/2026/20260807_1/index.html>) 區分已完成的光譜驗證與整台連續光鐘的開發。

## 參考文獻

[1] Koki Nishida, Ryoto Takeuchi, Shigenori Tsuji, Shoichi Okaba, Hidetoshi Katori. Spatially defined Rabi spectroscopy for uninterrupted optical clock interrogation. 2026. Nature Communications 17, 7662. https://doi.org/10.1038/s41467-026-76017-1
DOI: 10.1038/s41467-026-76017-1
查核範圍：查核實驗對象、幾何尺寸與出版狀態。

[2] Koki Nishida 等. Spatially defined Rabi spectroscopy for uninterrupted optical clock interrogation — full text. 2026. 正式原文全文鏡像. https://pmc.ncbi.nlm.nih.gov/articles/PMC13448705/
DOI: 10.1038/s41467-026-76017-1
查核範圍：核讀圖 2、3、5、表 1，特別是磁混合、輸送修正、中心偏差與未納入之效應。

[3] Koki Nishida, Ryoto Takeuchi, Shigenori Tsuji, Shoichi Okaba, Hidetoshi Katori. Data for “Spatially defined Rabi spectroscopy for uninterrupted optical clock interrogation”. 2026. 東京大學資料典藏. https://doi.org/10.82337/1000014
DOI: 10.82337/1000014
查核範圍：核對資料 DOI 與論文資料聲明，可定位作者影像、處理後資料和分析程式。此卡核算使用刊載參數。

[4] 理化學研究所. 原子を流しながら「休まず時を測る」光格子時計へ. 2026. 理化學研究所研究公告. https://www.riken.jp/press/2026/20260807_1/index.html
DOI: 未提供
查核範圍：核對機構團隊、供應原子的實驗範圍及光鐘開發用途。

[5] Masao Takamoto, Feng-Lei Hong, Ryoichi Higashi, Hidetoshi Katori. An optical lattice clock. 2005. Nature 435, 321–324. https://doi.org/10.1038/nature03541
DOI: 10.1038/nature03541
查核範圍：對讀以光晶格束縛鍶原子的早期實驗，作為此次移動晶格的背景。


---

# 同一片海，為何量出兩種減弱速率？格陵蘭外海的深層輸送

Density boundaries and deep transport in the subpolar North Atlantic

學門：E04, E03, X01
機構：伍茲霍爾海洋研究所（WHOI）與 OSNAP 合作團隊
關係：G. Koman 列 WHOI 與麻薩諸塞大學波士頓分校雙重隸屬，A. S. Bower、H. H. Furey 列 WHOI。作者在格陵蘭東南方的繫留陣列估計局部邊界流，並以跨洋觀測檢驗輸送量的定義。
機構 ni2026-411：G. Koman 列 WHOI 與麻薩諸塞大學波士頓分校雙重隸屬，A. S. Bower、H. H. Furey 列 WHOI。作者在格陵蘭東南方的繫留陣列估計局部邊界流，並以跨洋觀測檢驗輸送量的定義。 [1](<https://doi.org/10.1038/s41561-024-01555-6>) [2](<https://www2.whoi.edu/site/bower-lab/wp-content/uploads/sites/12/2024/10/Koman_et_al_Nature_2024.pdf>)
狀態：已由公開原始矩陣重現圖 4 的峰值趨勢與密度範圍，並量化固定門檻去季節後的差異。
查核：2026-12-01

## 研究問題

面積、速度以及密度門檻移動，如何分別改變對深層海流趨勢的估計？

六年內，格陵蘭東側指定密度以上的深西部邊界流南向輸送下降 26%。同時，逐月尋找最大翻轉量所得到的跨洋東段序列只呈微弱負趨勢。兩個計算的積分範圍與密度邊界不同。

## 前沿意義

相同流速場可以產生不同的氣候指標。以可追溯的截面積分比較不同診斷，才能辨認物理變化出現在哪一層水。

## 先備理論

- 位密度與水團
- 截面通量及面積加權平均
- 氣候時間序列與季節項

## 形式系統

```text
Q(t)=A(t) ū(t)；M(t)=maxσ Ψ(σ,t)
```

- Q 為局部深西部邊界流南向輸送，單位 Sv，1 Sv=10⁶ m³/s。
- Ψ 為 OSNAP East 的密度座標翻轉流函數，σθ 為位密度距平，單位 kg/m³。

假設：
- 比較 2014–2020 年資料。繫留截面與格陵蘭至蘇格蘭的 OSNAP East 各有空間範圍。

Q 追蹤特定水團，M 追蹤逐月流函數峰值。水團變淡、等密度面移動時，兩者對變化的靈敏度不同。

## 核心理論推導

### 1. 先定義穿過哪一塊截面的海水

```text
A(t)=∫1[σθ>27.8] dA，Q(t)=10⁻⁶∫u南 1[σθ>27.8] dA
```

由垂直截面的法向速度求體積通量，正向選南。密度遮罩讓面積隨層厚改變，即使某深度的速度固定，也可能跨過門檻。 [1](<https://doi.org/10.1038/s41561-024-01555-6>) [2](<https://www2.whoi.edu/site/bower-lab/wp-content/uploads/sites/12/2024/10/Koman_et_al_Nature_2024.pdf>)

成立條件：沿用局部 DWBC 積分邊界。繫留線最深儀器以下有外插不確定度。

### 2. 把幾何與動力變化拆開

```text
Q₁/Q₀=(A₁/A₀)(ū₁/ū₀)，ū=∫u南 dA/A
```

使用線性趨勢估得的面積降幅 15.6% 及平均速度降幅 12.4%，交叉核算得到 1−0.844×0.876=26.07%。二者乘積包含交叉項。 [2](<https://www2.whoi.edu/site/bower-lab/wp-content/uploads/sites/12/2024/10/Koman_et_al_Nature_2024.pdf>)

成立條件：取同一遮罩下的平均速度。各變數的獨立趨勢線端點只近似滿足乘法。

### 3. 把局部水團與跨洋翻轉量接到不同積分

```text
Mmax(t)=maxσ Ψ(σ,t)，Mfix(t)=Ψ(27.56,t)
```

OSNAP East 包含邊界以外的水。對每個月先在密度維度尋峰，再讀取固定 27.56 的值，可保存峰值落在哪一層的資訊。 [2](<https://www2.whoi.edu/site/bower-lab/wp-content/uploads/sites/12/2024/10/Koman_et_al_Nature_2024.pdf>) [3](<https://doi.org/10.35090/gatech/70342>) [4](<https://www.o-snap.org/data-access/>)

成立條件：流函數方向採發布資料的符號，27.56 為論文固定門檻，和局部邊界流的 27.8 有別。

### 4. 讓季節循環的處理可逐月追溯

```text
M′fix(t)=Mfix(t)−mean[Mfix｜同曆月]
```

從 1950 年起算的日數轉成年月，將每個一月與所有一月比較，依此類推。此處明定一種可重跑的去季節化。 [2](<https://www2.whoi.edu/site/bower-lab/wp-content/uploads/sites/12/2024/10/Koman_et_al_Nature_2024.pdf>) [3](<https://doi.org/10.35090/gatech/70342>) [5](<https://doi.org/10.1038/s43247-023-00848-9>)

成立條件：71 筆涵蓋 2014 年 8 月至 2020 年 6 月，每一曆月約有五或六筆。作者程式需索取。

### 5. 將兩條趨勢與原圖逐一對讀

```text
b=Σ(t−t̄)(M−M̄)/Σ(t−t̄)²
```

t 換算為年。原始矩陣的 71 個最大值給 b=−0.09208 Sv/年。固定密度序列扣曆月均值後為 −0.30428，與圖 4 中心值相差 +0.04572 Sv/年。 [2](<https://www2.whoi.edu/site/bower-lab/wp-content/uploads/sites/12/2024/10/Koman_et_al_Nature_2024.pdf>) [3](<https://doi.org/10.35090/gatech/70342>)

成立條件：作者報 −0.09±0.21、−0.35±0.17 Sv/年。本站對照中心值，未重估時間相關下的信賴區間。

## 證據與結果

作者以南向為正，估得局部六年平均輸送 8.5±0.8 Sv（平均值的標準誤），趨勢 −0.44±0.02 Sv/年。分層面積縮小與速度減弱分別貢獻報告降幅的 56% 與 44%。 [1](<https://doi.org/10.1038/s41561-024-01555-6>) [2](<https://www2.whoi.edu/site/bower-lab/wp-content/uploads/sites/12/2024/10/Koman_et_al_Nature_2024.pdf>)

證據閱讀範圍：full-text
限制：局部繫留陣列具有覆蓋與底部外插限制。六年斜率不宜外推成長期全大西洋趨勢。

本站從原始 481 個密度格點、71 個月份重取峰值，重現論文所載峰值密度 27.36–27.80 kg/m³ 及 −0.09 Sv/年的圖 4 趨勢（按原圖精度）。 [2](<https://www2.whoi.edu/site/bower-lab/wp-content/uploads/sites/12/2024/10/Koman_et_al_Nature_2024.pdf>) [3](<https://doi.org/10.35090/gatech/70342>)

證據閱讀範圍：full-text
限制：固定密度支線的中心值未完全重現。僅從差值無法確定是季節項、端點還是其他程序造成。

## 方法

- 密度遮罩的截面積分
- 東段流函數的逐月極值
- 去季節化及最小平方趨勢

## 未解問題

- 若把固定密度逐格掃過 27.36–27.80 kg/m³，斜率對門檻是否平滑？端點更動或缺月對斜率的影響有多大？（編輯延伸提案）[2](<https://www2.whoi.edu/site/bower-lab/wp-content/uploads/sites/12/2024/10/Koman_et_al_Nature_2024.pdf>) [3](<https://doi.org/10.35090/gatech/70342>)
- 若按年或按自相關尺度做區塊重抽樣，使用固定門檻得到的負趨勢仍有多大穩健性？可先對照不同季節模型。（編輯延伸提案）[2](<https://www2.whoi.edu/site/bower-lab/wp-content/uploads/sites/12/2024/10/Koman_et_al_Nature_2024.pdf>) [3](<https://doi.org/10.35090/gatech/70342>) [5](<https://doi.org/10.1038/s43247-023-00848-9>)

## 重現研究設計：從 OSNAP East 公開月矩陣重作圖 4 的診斷

輸入：下載本頁 Python 程式與 east-monthly.csv 到同一資料夾。另附 CC BY 4.0 原始 NetCDF 以便獨立重取。

1. 執行 python3 check_overturning.py，檢查月份及密度範圍。
2. 若已安裝 NetCDF ncdump，執行 python3 check_overturning.py --from-netcdf OSNAP_Streamfunction_201408_202006_2023.nc 逐格取峰，與 CSV 逐值比對。
3. 分別對峰值及扣除各曆月平均的固定密度輸送量做線性迴歸。
4. 以圖 4 文字列出的中心值逐一比對，保留第二條序列的差值。

基線：峰值門檻在 27.36–27.8 變動，圖 4 的兩條趨勢為 −0.09 與 −0.35 Sv/年。

診斷：
- 逐列比對 CSV 與原矩陣的四個量。
- 同時保留跨洋東段與局部水團的方向定義，避免混用。

交付：
- 原始 NetCDF 與 71 列衍生 CSV
- 可離線執行的分析與比較程式

計算資源：已以 Python 3 標準庫及 ncdump 實跑。
範圍：重現同一測站產品的東段流函數峰值趨勢。局部 DWBC 重建、固定密度支線中心值與 p 值均有獨立的處理範圍。
預期用途：峰值趨勢 −0.09208，固定密度去曆月均值後 −0.30428 Sv/年。

## 已執行的數值核對

使用 71 筆公開月資料重作圖 4 可變密度趨勢並比較固定密度支線。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G05-004/check_overturning.py)

## 本機來源材料

材料清單：sources/global-frontier/G05-004/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41561-024-01555-6>) 辨認研究的斷面與整體環流所用指標。
- [2](<https://www2.whoi.edu/site/bower-lab/wp-content/uploads/sites/12/2024/10/Koman_et_al_Nature_2024.pdf>) 逐一標注圖 4 的最大值、固定密度與時間單位。
- [3](<https://doi.org/10.35090/gatech/70342>) 查看原始密度格點與月份。
- [5](<https://doi.org/10.1038/s43247-023-00848-9>) 把季節波動和時間趨勢拆開。
- [4](<https://www.o-snap.org/data-access/>) 定位資料產品與提供者。

## 參考文獻

[1] G. Koman, A. S. Bower, N. P. Holliday, H. H. Furey, Y. Fu, T. C. Biló. Observed decrease in Deep Western Boundary Current transport in subpolar North Atlantic. 2024. Nature Geoscience 期刊論文. https://doi.org/10.1038/s41561-024-01555-6
DOI: 10.1038/s41561-024-01555-6
查核範圍：核對區域、觀測期間、26% 與水團定義。

[2] G. Koman 等, WHOI Bower Lab. Observed decrease in Deep Western Boundary Current transport in subpolar North Atlantic — WHOI Bower Lab 全文. 2024. 作者研究室典藏. https://www2.whoi.edu/site/bower-lab/wp-content/uploads/sites/12/2024/10/Koman_et_al_Nature_2024.pdf
DOI: 未提供
查核範圍：核對首頁隸屬、圖 2 與圖 4、固定密度、數值、趨勢與資料程式說明。

[3] Yao Fu 等, OSNAP. Meridional Overturning Circulation Observed by the Overturning in the Subpolar North Atlantic Program (OSNAP) Array from August 2014 to June 2020. 2023. Georgia Tech 資料版本，CC BY 4.0. https://doi.org/10.35090/gatech/70342
DOI: 10.35090/gatech/70342
查核範圍：讀取 2023 年版 Streamfunction NetCDF 的 TIME、LEVEL、T_EAST 欄位，逐筆轉出 71 筆衍生資料。

[4] OSNAP. OSNAP observational data access. 頁面未標年份. 觀測計畫入口. https://www.o-snap.org/data-access/
DOI: 未提供
查核範圍：核對陣列與資料集提供單位，核讀使用及歸屬說明。

[5] Yao Fu 等. Seasonality of the Meridional Overturning Circulation in the subpolar North Atlantic. 2023. Communications Earth & Environment 研究論文. https://doi.org/10.1038/s43247-023-00848-9
DOI: 10.1038/s43247-023-00848-9
查核範圍：核對同階段跨洋資料之季節分析與 OSNAP 分段。


---

# 雲滴的尾端粒徑分布，能辨識湍流如何促成暖雨嗎？

Collision kernels and the observed droplet-size tail in warm rain

學門：E03, P04, X01
機構：美國國家大氣研究中心（NSF NCAR）與 SPEC
關係：Kamal Kant Chandrakar、Hugh Morrison、Wojciech W. Grabowski 隸屬 NCAR 的中小尺度氣象實驗室，R. Paul Lawson 隸屬 SPEC。研究將飛機實測與有、無湍流碰併的模擬比較。
機構 ni2026-331：Kamal Kant Chandrakar、Hugh Morrison、Wojciech W. Grabowski 隸屬 NCAR 的中小尺度氣象實驗室，R. Paul Lawson 隸屬 SPEC。研究將飛機實測與有、無湍流碰併的模擬比較。 [1](<https://doi.org/10.1073/pnas.2319664121>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11228503/>) [3](<https://news.ucar.edu/132969/raindrops-grow-turbulence-clouds>)
狀態：已核對圖 5、6 與資料程式說明，實跑三種標度在兩種分箱慣例下的數值核算。
查核：2026-12-01

## 研究問題

如何從一個直徑分布的冪律斜率約束碰撞機率？只靠斜率能否分離相對速度、群聚程度和黏合效率？

暖雲中大小相近的水滴沉降速度相近，難以靠追撞快速長大。作者用 CAMP²Ex 飛行觀測的雲底粒徑分布、粒子模擬及碰併方程，檢驗湍流帶來的相對運動和局部群聚能否跨過這段成長瓶頸。

## 前沿意義

同一雲流場中改變微物理碰併機制，可以檢查早期少量大滴對整個降雨過程的影響。資料的直徑尺度又提供一個獨立的理論診斷。

## 先備理論

- 液滴沉降與碰撞截面
- Smoluchowski 碰併方程
- 機率密度變數變換及尺度律

## 形式系統

```text
N(D)∝D⁻⁽⁷⁺λ⁾⁄²，K(arᵢ,arⱼ)=a^(2+λ)K(rᵢ,rⱼ)
```

- N(D)dD 表示每單位空氣體積中、直徑在該區間的液滴數。
- λ 衡量碰撞核除去幾何截面後的同次次數。D 為直徑，v=πD³/6 為單滴體積。

假設：
- 雲底附近選取準穩態的中間粒徑，暫忽略尺度區間內部的粒子活化與沉降源匯。

測得的尾端指數可約束核的整體尺寸依賴。分解各個微觀因子還需要獨立觀測。

## 核心理論推導

### 1. 把碰撞對的通過速率寫成核

```text
Kᵢⱼ=2πR² ηcol ηcoa ⟨|wᵣ|⟩g(R)，R=rᵢ+rⱼ
```

幾何尺度給面積，徑向相對速度給每秒掃過的長度，g(R) 衡量接觸距離上的群聚。乘上碰撞與併合效率後，K 的單位是體積/時間。 [1](<https://doi.org/10.1073/pnas.2319664121>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11228503/>)

成立條件：沿用論文對徑向相對速度的方向平均及係數。

### 2. 用同一放大操作比較兩個極限核

```text
K重力∝R²|rᵢ²−rⱼ²|，K剪切∝R³
```

在 Stokes 沉降下，終端速度與半徑平方成正比，重力追撞的核對整體半徑是四次。無慣性的剪切極限則為三次。依 2+λ 記法分別給 λ=2、1。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11228503/>)

成立條件：比較半徑比固定且非 1 的兩滴。相同半徑下理想重力追撞為零。

### 3. 把半徑的同次性換成體積的同次性

```text
K(avᵢ,avⱼ)=a^γ K(vᵢ,vⱼ)，γ=(2+λ)/3
```

一滴變成 a 倍體積只讓半徑放大 a^(1/3)。把這個因子代入半徑核，是接下來談體積守恆所需的轉換。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11228503/>)

成立條件：固定粒子密度，碰併使液態體積可加。

### 4. 以每一對數體積區間傳遞的液態體積做尺度計數

```text
J ∼ v × [v n(v)]² × v^γ，n(v)∝v^−(3+γ)/2
```

每一對數區間的數量級為 v n(v)。大小同量級的碰撞，其事件率與兩個數量因子及核成正比，每次傳遞 O(v) 體積。要求 J 不隨尺度而變，即得指數。 [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11228503/>)

成立條件：這是局部、常通量的尺度解讀。完整碰併積分的收斂與上下限須另外處理，原文用變數變換推導。

### 5. 將每單位體積的譜轉成每單位直徑的譜

```text
N(D)=n(v)|dv/dD|∝D^[−3(3+γ)/2+2]=D^−(7+λ)/2
```

換元的 D² 雅可比會改變尾端斜率。重力極限給 −9/2，理想剪切給 −4，實測雲底尾端接近 −11/2，在這個模型內相當於 λ≈4。 [1](<https://doi.org/10.1073/pnas.2319664121>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11228503/>)

成立條件：斜率限於原圖中間粒徑範圍。對數箱數目應另乘 D。

## 證據與結果

圖 5 中，該組雲底觀測的平均尾端接近 D⁻¹¹ᐟ²。重力與無慣性剪切兩個理想化極限的譜都較平。 [1](<https://doi.org/10.1073/pnas.2319664121>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11228503/>)

證據閱讀範圍：full-text
限制：只由斜率可反推整體有效核的同次程度。相對速度與群聚的個別角色仍需要額外約束。

圖 6 的模擬把直徑 50 µm 作為雨水門檻。含湍流碰併的案例提早約 25–30 分鐘成雨，區域積分雨水質量的峰值超過無湍流碰併對照的七倍。 [1](<https://doi.org/10.1073/pnas.2319664121>) [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11228503/>) [3](<https://news.ucar.edu/132969/raindrops-grow-turbulence-clouds>)

證據閱讀範圍：full-text
限制：這是同組積雲模擬的結果，不能將倍數直接套用至地面雨量或其他雲型。

## 方法

- 機載雲底粒徑譜
- 同一流場的微物理敏感度試驗
- 碰併尺度律與粒徑分箱轉換

## 未解問題

- 若以飛行航段為單位重抽樣並改變尾端擬合上、下限，λ 的不確定區間能否分辨 2 與 4？應同時保留儀器有效取樣體積。（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11228503/>) [4](<https://www-air.larc.nasa.gov/cgi-bin/ArcView/camp2ex>)
- 在湍流較弱、液態含水量較小的層積雲，增加巨型凝結核與增加湍流碰併對成雨時間的影響可否區分？可設計相同流場的成對試驗。（編輯延伸提案）[2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11228503/>) [5](<https://www2.mmm.ucar.edu/people/bryan/cm1/>)

## 重現研究設計：用分箱定義核算圖 5 的碰併尺度律

輸入：Python 3 標準庫，下載 check_tail.py。

1. 以 λ=1、2、4 各算一組體積核指數。
2. 由恆定液態體積通量計算體積譜指數。
3. 用 dv/dD 換算直徑譜，並計算直徑倍增的數量密度比。
4. 執行 python3 check_tail.py，比對每單位直徑及每單位對數直徑所得的比值。

基線：圖 5 列出的三個直徑指數 −4、−9/2、−11/2。

診斷：
- 確認直徑密度與對數直徑密度斜率相差 1。
- 確認改用每對數區間後，直徑倍增的密度比恰為線性分箱比的兩倍。

交付：
- 完整標準庫程式
- 三組指數與兩種倍增預測

計算資源：Python 3，分數精確運算。
範圍：已核算理論與分箱換元。觀測重新擬合與圖 6 的大規模雲模擬不在本實作內，專案修改檔須向作者索取。
預期用途：−11/2 譜的線性分箱倍增比 0.0220971，對數分箱倍增比 0.0441942。

## 已執行的數值核對

重算圖 5 的三組理論斜率與分箱轉換。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G05-005/check_tail.py)

## 本機來源材料

材料清單：sources/global-frontier/G05-005/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1073/pnas.2319664121>) 由問題、觀測設計與數值對照開始。
- [2](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11228503/>) 對照附錄的理論式及圖 5、6。
- [4](<https://www-air.larc.nasa.gov/cgi-bin/ArcView/camp2ex>) 查閱飛航平台與粒徑觀測產品。
- [5](<https://www2.mmm.ucar.edu/people/bryan/cm1/>) 分辨公開模式與本研究修改。
- [3](<https://news.ucar.edu/132969/raindrops-grow-turbulence-clouds>) 回到研究人員對暖雲瓶頸的說明。

## 參考文獻

[1] Kamal Kant Chandrakar, Hugh Morrison, Wojciech W. Grabowski, R. Paul Lawson. Are turbulence effects on droplet collision–coalescence a key to understanding observed rain formation in clouds?. 2024. PNAS 原始研究. https://doi.org/10.1073/pnas.2319664121
DOI: 10.1073/pnas.2319664121
查核範圍：查核模型、機載實測與作者隸屬。

[2] Chandrakar 等. Are turbulence effects on droplet collision–coalescence a key to understanding observed rain formation in clouds? — 作者全文. 2024. 作者期刊全文，PubMed Central. https://pmc.ncbi.nlm.nih.gov/articles/PMC11228503/
DOI: 未提供
查核範圍：核讀圖 5、圖 6、碰併理論與資料可得性段落。

[3] UCAR / NSF NCAR. Raindrops grow with turbulence in clouds. 2024. 研究機構發布. https://news.ucar.edu/132969/raindrops-grow-turbulence-clouds
DOI: 未提供
查核範圍：交叉核對合作者、暖雨模擬及研究問題。

[4] NASA Airborne Science. Cloud, Aerosol, and Monsoon Processes Philippines Experiment (CAMP²Ex) — field data archive. 頁面未標年份. NASA 航空實驗資料入口. https://www-air.larc.nasa.gov/cgi-bin/ArcView/camp2ex
DOI: 未提供
查核範圍：查核論文指定的機載實測資料來源。

[5] George H. Bryan, NCAR. The CM1 numerical model. 頁面未標年份. 模型作者公開軟體入口. https://www2.mmm.ucar.edu/people/bryan/cm1/
DOI: 未提供
查核範圍：查核一般版 CM1 下載位置，與論文需索取的修改程式及設定檔區分。


---

# 有巨礫的貝努，為何仍呈低熱慣量？從返回樣本的熱波看裂隙

Crack networks and thermal inertia in returned samples of Bennu

學門：E06, P04, X01
機構：NASA OSIRIS-REx 任務與亞利桑那大學領銜團隊
關係：第一作者 A. J. Ryan 隸屬亞利桑那大學。NASA 的 NTRS 作者紀錄列 E. L. Berger、N. G. Lunning 隸屬 Johnson Space Center，J. P. Dworkin 與 D. P. Glavin 隸屬 Goddard Space Flight Center。樣本由 NASA OSIRIS-REx 任務帶回。
機構 ni2026-119：第一作者 A. J. Ryan 隸屬亞利桑那大學。NASA 的 NTRS 作者紀錄列 E. L. Berger、N. G. Lunning 隸屬 Johnson Space Center，J. P. Dworkin 與 D. P. Glavin 隸屬 Goddard Space Flight Center。樣本由 NASA OSIRIS-REx 任務帶回。 [1](<https://doi.org/10.1038/s41467-026-68505-1>) [2](<https://ntrs.nasa.gov/citations/20250010685>) [5](<https://science.nasa.gov/mission/osiris-rex/>)
狀態：已核對 2026 年期刊與 NASA 典藏手稿，以 8 筆實測熱擴散率獨立重算雙衰減深度。
查核：2026-12-01

## 研究問題

局部熱波、整塊岩石與太空船量到的是哪些長度尺度？何種裂隙結構能降低等效熱導率，產生低熱慣量？

貝努的晝夜表面溫度曾使人預期遍布細粒，太空船卻看見許多巨礫。返回樣本讓研究者用不同頻率的熱波量測局部熱擴散，再將裂隙的三維形狀放入模型，檢驗岩塊內部能否延緩傳熱。

## 前沿意義

遙測給出混合尺度下的有效物性，返回樣本則能直接比較孔隙與裂隙的位置。用可調加熱頻率連結兩者，可檢驗由表面熱響應反求粒徑時的簡併。

## 先備理論

- 熱擴散方程與複數波數
- 熱導率、比熱及體積熱容
- X 光斷層與非均勻材料的等效傳輸

## 形式系統

```text
δ=√(D/πf)，d₂=2δ，Γ=√(kρcₚ)=ρcₚ√D
```

- D 為熱擴散率（m²/s），f 為頻率（Hz），δ 為振幅降至 1/e 的深度。
- k 為導熱係數，ρcₚ 為體積熱容，Γ 的單位為 J m⁻² K⁻¹ s⁻¹ᐟ²。

假設：
- 在單次量測尺度上以線性、均勻擴散近似相位梯度。若熱波遭完整裂隙截斷，該方向的相位擬合需排除或另建模。

量測頻率決定取樣尺度，導熱係數同時受基質與裂網控制。由熱慣量反推粒徑，必須考慮材料內部的熱阻。

## 核心理論推導

### 1. 將週期溫度擾動代入熱方程

```text
∂ₜT=D∂²ₓT，T−T₀=Re[A exp(iωt−qx)] ⇒ q²=iω/D
```

在均質半空間中選擇往內衰減的根。q 的實部決定振幅衰減，虛部決定溫度峰值抵達更深處的相位延遲。 [1](<https://doi.org/10.1038/s41467-026-68505-1>) [3](<https://ntrs.nasa.gov/api/citations/20250010685/downloads/Ryan%20et%20al_OREXThermalProperties.pdf>)

成立條件：這是平面熱波的尺度推導。鎖相熱成像用局部加熱點向外量測相位。

### 2. 由相位對距離的斜率估計擴散率

```text
q=(1+i)√(πf/D)，D=π f / |dθ/dr|²
```

量測不同位置的相位差，線性斜率的單位為 rad/m。平方倒數乘頻率得到 m²/s，符號方向不影響正的擴散率。 [3](<https://ntrs.nasa.gov/api/citations/20250010685/downloads/Ryan%20et%20al_OREXThermalProperties.pdf>)

成立條件：相位採弧度並正確展相，適用於可連續追蹤熱波傳播的區域。

### 3. 明定取樣深度的衰減門檻

```text
d₂=2√(D/πf)，|T(d₂)|/|T(0)|=exp(−2)≈0.1353
```

原稿以雙 e 折深度表示平均取樣範圍。取 D=1.8×10⁻⁷ m²/s、f=2 Hz，得 338.51 µm，表列約 340 µm。 [3](<https://ntrs.nasa.gov/api/citations/20250010685/downloads/Ryan%20et%20al_OREXThermalProperties.pdf>)

成立條件：深度是訊號權重的約定尺度，並非樣本中有一面界線。

### 4. 從熱擴散率連回熱慣量

```text
D=k/(ρcₚ)，Γ=ρcₚ√D；Γ新/Γ舊=√(k新/k舊)
```

熱波反映溫度擾動傳得多快，而熱慣量還包含有多少物質能儲熱。原稿以樣本密度及比熱輔助轉換，若僅改 k，熱慣量對導熱係數呈平方根響應。 [1](<https://doi.org/10.1038/s41467-026-68505-1>) [3](<https://ntrs.nasa.gov/api/citations/20250010685/downloads/Ryan%20et%20al_OREXThermalProperties.pdf>)

成立條件：比較裂網導熱變動的比值時，固定熱容與密度。比較兩種岩性時需各自量測。

### 5. 把導熱路徑與可解析的裂網連接

```text
k_eff=−⟨q熱⟩ L/ΔT，Γ_eff/Γ基質≈√(k_eff/k基質)
```

建立同一樣本有、無分割裂網的傳熱對照。取裂網造成 k 下降 40% 的代表性方向，Γ 降低 1−√0.60=22.54%，和原稿描述約 23% 一致。 [3](<https://ntrs.nasa.gov/api/citations/20250010685/downloads/Ryan%20et%20al_OREXThermalProperties.pdf>) [4](<https://doi.org/10.6084/m9.figshare.30276397>)

成立條件：符號以 ΔT=T出口−T入口、L 沿熱通量方向定義。模型對裂縫解析度和施加溫差的方向敏感。

## 證據與結果

NASA 典藏作者稿 Extended Data Table 1 所列熱擴散率可重算出八筆取樣深度，涵蓋 0.5–40 Hz。與表中值之最大絕對差為 4.13 µm。 [3](<https://ntrs.nasa.gov/api/citations/20250010685/downloads/Ryan%20et%20al_OREXThermalProperties.pdf>) [2](<https://ntrs.nasa.gov/citations/20250010685>)

證據閱讀範圍：full-text
限制：重算使用已圓整的均值。未重新擬合相機影像的相位或反演原始熱擴散率。

作者斷層裂網模型中，部分表面起伏的樣本方向有效導熱係數最多降低約 40%，相應熱慣量較低約 23%。稜角狀樣本的可解析裂網造成的導熱降低最多約 10%。 [1](<https://doi.org/10.1038/s41467-026-68505-1>) [3](<https://ntrs.nasa.gov/api/citations/20250010685/downloads/Ryan%20et%20al_OREXThermalProperties.pdf>) [4](<https://doi.org/10.6084/m9.figshare.30276397>)

證據閱讀範圍：full-text
限制：這些是特定返回樣本及方向上的模擬量。低於影像解析度的裂縫會留下人工熱傳通路，不能用一個數值代表整顆小行星。

## 方法

- 鎖相熱成像的相位梯度
- X 光斷層裂隙幾何
- 週期熱擴散與量綱核算

## 未解問題

- 若把斷層中相距一個體素的裂縫連接或斷開，橫越同一裂網的 k_eff 各方向會如何變動？可用公開裂網模型作敏感度試驗。（編輯延伸提案）[3](<https://ntrs.nasa.gov/api/citations/20250010685/downloads/Ryan%20et%20al_OREXThermalProperties.pdf>) [4](<https://doi.org/10.6084/m9.figshare.30276397>)
- 對同一熱源位置改變頻率使 δ 跨過孔隙間距時，擬合的 D 是否系統性改變？如何以相位殘差區分異質基質、裂縫反射與儀器誤差？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-026-68505-1>) [3](<https://ntrs.nasa.gov/api/citations/20250010685/downloads/Ryan%20et%20al_OREXThermalProperties.pdf>)

## 重現研究設計：從樣本實測擴散率重算熱波深度

輸入：Python 3 標準庫，check_depth.py 內含原稿表 1 的八筆數值及樣本、位置編號。

1. 在原稿 Extended Data Table 1 依樣本與位置核對輸入。
2. 將擴散率表頭的 10⁻⁷ m²/s 乘回，頻率使用 Hz。
3. 執行 python3 check_depth.py 對每列計算雙 e 折深度，換成微米後比較。
4. 在體積熱容固定下，獨立核算導熱係數降低 40% 所對應的熱慣量變化。

基線：作者接受稿所列八筆取樣深度為 100–680 µm，對應 0.5–40 Hz。

診斷：
- 單位換算後，2 Hz 案例應接近 340 µm。
- 逐筆印出文獻值與預測值，注意兩種形貌表格的取位精度不同。

交付：
- 可執行的八列查核程式
- 逐筆深度與最大絕對差以及熱慣量比值

計算資源：已以 Python 3 標準庫離線實跑。
範圍：實測表格衍生欄位與導熱率比值的重算。原始熱像相位擬合、裂網有限體積模擬及整體遙測反演未執行。
預期用途：8 筆重算最大差 4.13 µm。導熱率降 40% 對應熱慣量降 22.54%。

## 已執行的數值核對

以作者稿八筆擴散率與頻率獨立重算取樣深度，最大差 4.13 µm。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G05-006/check_depth.py)

## 本機來源材料

材料清單：sources/global-frontier/G05-006/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [5](<https://science.nasa.gov/mission/osiris-rex/>) 先看任務如何將遙測與返回樣本連起。
- [1](<https://doi.org/10.1038/s41467-026-68505-1>) 閱讀研究問題與兩種樣本形貌。
- [2](<https://ntrs.nasa.gov/citations/20250010685>) 查核樣本與作者團隊的機構歸屬。
- [3](<https://ntrs.nasa.gov/api/citations/20250010685/downloads/Ryan%20et%20al_OREXThermalProperties.pdf>) 核對熱波定義、單位及表 1 的數字。
- [4](<https://doi.org/10.6084/m9.figshare.30276397>) 定位所分析的裂網三維資料。

## 參考文獻

[1] A. J. Ryan 等. Low thermal inertia of carbonaceous asteroid Bennu driven by cracks observed in returned samples. 2026. Nature Communications 正式期刊版. https://doi.org/10.1038/s41467-026-68505-1
DOI: 10.1038/s41467-026-68505-1
查核範圍：核對標題、年度、任務、裂縫與熱慣量的研究結論。

[2] A. J. Ryan 等, NASA. Low Thermal Inertia of Carbonaceous Asteroid Bennu Driven By Cracks Observed in Returned Samples — NASA Technical Reports Server. 2025. NASA 典藏之接受稿，2025 年公開. https://ntrs.nasa.gov/citations/20250010685
DOI: 未提供
查核範圍：核對作者機構、接受稿版本及可下載方法全文。

[3] A. J. Ryan 等. Ryan et al. — NASA archived accepted manuscript, Methods and Extended Data Table 1. 2025. 作者接受稿全文. https://ntrs.nasa.gov/api/citations/20250010685/downloads/Ryan%20et%20al_OREXThermalProperties.pdf
DOI: 未提供
查核範圍：讀取鎖相熱成像的頻率、平均熱擴散率及取樣深度，核對裂網模型尺度。表號採 NASA 典藏稿。

[4] Andrew Ryan. 3d models and crack networks in support of the manuscript entitled Low thermal inertia of carbonaceous asteroid Bennu driven by cracks observed in returned samples. 2026. 作者公開 Figshare 資料，CC BY 4.0. https://doi.org/10.6084/m9.figshare.30276397
DOI: 10.6084/m9.figshare.30276397
查核範圍：檢查作者、日期、分割裂網與立體模型檔、授權。

[5] NASA. OSIRIS-REx mission. 頁面未標年份. 任務官方資料. https://science.nasa.gov/mission/osiris-rex/
DOI: 未提供
查核範圍：核對小行星、任務觀測與返回樣本的關係。


---

# 每往內落一圈，原恆星周圍的氣體就必須轉得更快嗎？

A rotation dip across the HH 111 envelope–disk transition

學門：E05, P01, P02
機構：中央研究院天文及天文物理研究所（ASIAA）與合作者
關係：第一作者林雋恒同時列國立臺灣師範大學、中研院天文所與 TARA；李景輝及多位合作者亦列中研院天文所。量測由 ALMA 提供。
機構 ni2026-232：第一作者林雋恒同時列國立臺灣師範大學、中研院天文所與 TARA；李景輝及多位合作者亦列中研院天文所。量測由 ALMA 提供。 [1](<https://doi.org/10.3847/2041-8213/ae2272>) [2](<https://arxiv.org/html/2511.15309v1>) [3](<https://press.asiaa.sinica.edu.tw/ASIAA_TAIWAN_News/260203>)
狀態：已核算第 III–IV 節的角動量基準、缺口百分比及近似參數差異
查核：2026-12-01

## 研究問題

如何用 C¹⁸O 線的空間與速度分布，分清自轉減慢、徑向落入變化及投影效應？

落向恆星的氣體若保有比角動量，旋轉速度應隨半徑縮小而上升。HH 111 的譜線模型卻在約 600 au 處出現轉速低谷。從觀測投影到角動量通量的幾個步驟，決定了磁制動解釋能走多遠。

## 前沿意義

非理想磁流體模型預言磁力線堆積可傳遞轉矩。觀測到低谷的位置與幅度，可限制模型，即使光譜本身只量到速度。

## 先備理論

- 圓柱座標中的比角動量
- 克卜勒轉動與自由落體
- 譜線通道圖與位置—速度圖

## 形式系統

```text
j=Rvφ；在無外力矩時 vφ=j₀/R，在盤內 vK=(GM★/R)¹ᐟ²
```

- R 是相對旋轉軸的圓柱半徑，vφ 是方位速度。
- 比角動量以 au km/s 表示。各條比較線在同一半徑取值。

假設：
- 中平面近似軸對稱；外包層的 j₀、盤的中央質量及光譜系統速度要先固定。

缺口的深度取決於選用哪條基準曲線。只給百分比，無法知道比較的是自由落體的徑向速度還是旋轉速度。

## 核心理論推導

### 1. 先建立不失去角動量的比較曲線

```text
Dj/Dt=0 ⇒ vφ=j₀/R
```

外部力矩可忽略時，同一流體元向內移動必然加快旋轉。用外包層的 j₀=1333 au km/s 外推至 600 au，得到 2.222 km/s。 [2](<https://arxiv.org/html/2511.15309v1>) [4](<https://doi.org/10.3847/0004-637X/826/2/213>)

成立條件：比較線是外包層的外推，尚未擬合過渡層。

### 2. 用能量預算分開旋轉與徑向運動

```text
vᵣ²=2GM★/R−(j₀/R)²
```

對零總能量的彈道落入，單位質量的動能由徑向與方位兩項分攤。因此比較徑向速度時，加入角動量的彈道與純自由落下會給不同的參照值。 [2](<https://arxiv.org/html/2511.15309v1>)

成立條件：忽略熱壓、磁壓與自重，並要求根號內非負。

### 3. 將流速投影為可辨認的譜線訊號

```text
vlos−vsys=sin i (vφ cosφ+vᵣ sinφ)
```

令 φ 從投影長軸量起，沿長軸的薄平面主要取樣方位項。包層有厚度，沿視線積分的發射與吸收使不同半徑混入同一通道，作者同時比較光譜、動差圖與位置—速度殘差。 [2](<https://arxiv.org/html/2511.15309v1>)

成立條件：此式忽略垂直速度，符號依近側及座標定義。模型需再納入束斑與輻射轉移。

### 4. 測試端點相接的平滑輪廓

```text
j=j₀(R/Rₑ)ᵇ；b=ln(jd/j₀)/ln(Rd/Rₑ)
```

用 Rd=160 au、Rₑ=2000 au、jd≈530 與 j₀≈1333 得 b≈0.365。作者以近似參數列出約 0.38。兩端相接仍不能描述中間位置—速度圖的局部下降。 [2](<https://arxiv.org/html/2511.15309v1>)

成立條件：以上為印出的取整端點；這個差值沒有涵蓋參數擬合不確定度。

### 5. 在同一半徑測量缺口深度

```text
f=vφ/(j₀/R)=0.1/(1333/600)=0.0450
```

以第 IV 節的近似極小速度求得剩餘 4.5%、下降 95.5%。式 (10) 對數高斯在中心給 f=1−Aφ；若採文中取整 Aφ≈0.9，會得到 0.222 km/s，與圖文近似值 0.1 有差距。 [2](<https://arxiv.org/html/2511.15309v1>) [1](<https://doi.org/10.3847/2041-8213/ae2272>)

成立條件：低谷的公開數字是近似讀值。兩個呈現不能用來宣稱精確到小數點後的同一參數解。

### 6. 把運動學證據連到磁轉矩

```text
ρ Dj/Dt ≈ (Bₚ·∇)(R Bφ)/μ₀
```

在軸對稱磁流體的角動量方程中，沿極向場的環向場張力可帶走角動量。模型還需再現較外側的落入減速；偏振與其他分子示蹤可對幾何和光深提供不同限制。 [2](<https://arxiv.org/html/2511.15309v1>) [4](<https://doi.org/10.3847/0004-637X/826/2/213>) [3](<https://press.asiaa.sinica.edu.tw/ASIAA_TAIWAN_News/260203>)

成立條件：此簡式僅保留磁轉矩；穩態流、壓力、非軸對稱結構及其他物質流均可能影響推論。

## 證據與結果

採正文的近似數字，600 au 處速度約為外包層守恆外推的 4.5%，與作者所述「約剩 5%」相符。 [1](<https://doi.org/10.3847/2041-8213/ae2272>) [2](<https://arxiv.org/html/2511.15309v1>) [3](<https://press.asiaa.sinica.edu.tw/ASIAA_TAIWAN_News/260203>)

證據閱讀範圍：full-text
限制：第 III.5 節式 (10) 的取整參數給約剩 10%。英文機構介紹寫作剩約 95%，與論文第四節的方向相反，本卡採論文並保留數值差異。

在外層，模型的徑向落入可降至純自由落體的約 60%，若以同時守恆角動量與能量的速度比較則約 70%。 [1](<https://doi.org/10.3847/2041-8213/ae2272>) [2](<https://arxiv.org/html/2511.15309v1>)

證據閱讀範圍：full-text
限制：這兩個數字比較徑向運動，不能套用於方位速度低谷。內部一角秒處仍有較大的位置—速度殘差。

## 方法

- C¹⁸O J=2→1 譜線動力學
- 位置—速度圖前向建模
- 分段角動量模型與尺度核算

## 未解問題

- 若固定外包層比角動量，改用光深較低的示蹤分子重建赤道剖面，600 au 的低谷還剩多少？請將熱寬、束斑、傾角與低谷寬度一併估算。（編輯延伸提案）[2](<https://arxiv.org/html/2511.15309v1>) [4](<https://doi.org/10.3847/0004-637X/826/2/213>)
- 若以偏振幾何及獨立密度測量約束磁轉矩，能否區分中段的制動與內段可能較有效的雙極擴散？哪些磁場量仍須由模型補足？（編輯延伸提案）[2](<https://arxiv.org/html/2511.15309v1>) [3](<https://press.asiaa.sinica.edu.tw/ASIAA_TAIWAN_News/260203>)

## 重現研究設計：核對 600 au 的分母與端點擬合指數

輸入：check_rotation.py 內列出作者正文採用的 j₀、vφ 與近似半徑。

1. 在相同半徑計算守恆速度。
2. 以低谷讀值求剩餘量及其補數。
3. 由兩端點的角動量比與半徑比反推 b。
4. 另以式 (10) 的 Aφ≈0.9 計算，將其與低谷讀值並列。

基線：第 III.3、III.5 與 IV 節及圖 4。

診斷：
- 不可把徑向速度的自由落體分母代入。
- 端點取整對 b 較敏感，保留算得值及原文近似值。

交付：
- Python 核算程式
- 守恆速度、百分比與兩種近似的比較

計算資源：Python 3 標準函式庫，已離線執行。
範圍：重算公開參數與單位；本次未重做 ALMA 可見度標定或整個譜線擬合。
預期用途：2.2217 km/s、剩餘 4.501%、下降 95.499%，近似 b=0.36517。

## 已執行的數值核對

已用 Python 3 核算角動量守恆基準、缺口百分比與端點指數。執行 python3 check_rotation.py。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G05-007/check_rotation.py)

## 本機來源材料

材料清單：sources/global-frontier/G05-007/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [4](<https://doi.org/10.3847/0004-637X/826/2/213>) 看最早如何圈定盤與包層。
- [2](<https://arxiv.org/html/2511.15309v1>) 分別畫出徑向與方位參照線並重算低谷。
- [3](<https://press.asiaa.sinica.edu.tw/ASIAA_TAIWAN_News/260203>) 比較機構說明與圖 4 的百分比方向。

## 參考文獻

[1] Jyun-Heng Lin, Chin-Fei Lee, Zhi-Yun Li 等. The Rotation Dip in the Envelope–Disk Transition of HH 111: Evidence for Magnetic Braking. 2025. The Astrophysical Journal Letters，2025 年出版. https://doi.org/10.3847/2041-8213/ae2272
DOI: 10.3847/2041-8213/ae2272
查核範圍：核對出版紀錄、研究天體、譜線與結論。

[2] Jyun-Heng Lin 等. The Rotation Dip in the Envelope-Disk Transition of HH 111: Evidence for Magnetic Braking. 2025. 作者稿 v1. https://arxiv.org/html/2511.15309v1
DOI: 10.48550/arXiv.2511.15309
查核範圍：已核讀式 (4)–(12)、圖 3–4、III.3–5 與 IV 節的百分比及近似參數。

[3] Academia Sinica Institute of Astronomy and Astrophysics. ALMA Observes Magnetic Braking during Star Formation for the First Time. 2026. 中研院天文所研究介紹. https://press.asiaa.sinica.edu.tw/ASIAA_TAIWAN_News/260203
DOI: 未提供
查核範圍：核對研究歸屬及圖說；正文對 95% 的表述與原作者稿並列核查。

[4] Chin-Fei Lee, Hsiang-Chih Hwang, Zhi-Yun Li. Angular Momentum Loss in the Envelope–Disk Transition Region of the HH 111 Protostellar System: Evidence for Magnetic Braking?. 2016. 同系統先前的 ALMA 研究. https://doi.org/10.3847/0004-637X/826/2/213
DOI: 10.3847/0004-637X/826/2/213
查核範圍：查對過渡層與角動量損失的既有觀測依據。


---

# 一顆正在升溫的超新星，為何暗示恆星外還包著緻密氣體？

Inferring optically thick circumstellar material around SN 2023ixf

學門：E05, P03, P04
機構：魏茲曼科學研究院與 SN 2023ixf 觀測合作團隊
關係：第一作者 E. A. Zimmerman、I. Irani、P. Chen 與 A. Gal-Yam 在論文列魏茲曼研究院。HST 的光譜、Swift 與地面測光由多個合作單位取得並交叉校準。
機構 ni2026-103：第一作者 E. A. Zimmerman、I. Irani、P. Chen 與 A. Gal-Yam 在論文列魏茲曼研究院。HST 的光譜、Swift 與地面測光由多個合作單位取得並交叉校準。 [1](<https://www.nature.com/articles/s41586-024-07116-6>) [2](<https://arxiv.org/html/2310.10727v2>) [3](<https://weizmann.elsevierpure.com/en/publications/the-complex-circumstellar-environment-of-supernova-2023ixf/>)
狀態：已重算穿出時間、受衝擊質量、平均密度與特徵質量通量
查核：2026-12-01

## 研究問題

總光度、顏色溫度與光譜速度如何共同約束震波何時穿出星周介質？

超新星初期在可見光變亮，既可能是高溫輻射峰值移入可見光，也可能是光球真的升溫。研究團隊用紫外光譜與測光重建總輻射光度，發現最初數天顏色溫度上升而擬合半徑近乎固定。

## 前沿意義

只觀察可見光會錯過早期光譜能量分布的峰值。這個鄰近事件提供少見的時間取樣，也讓人能逐項檢查半徑、時間與質量的換算。

## 先備理論

- 輻射擴散與光深
- 黑體光度、顏色溫度與消光
- 流體能量通量與量綱分析

## 形式系統

```text
tbo≈Rbo/vs，Msh≈Lbo tbo/vs²
```

- Rbo 是震波穿出區域的特徵半徑；vs 由早期光球速度近似。
- Lbo 是穿出時的總輻射光度。時間用秒、速度用 cm/s 時，右式得到克。

假設：
- 採與作者一致的球對稱量級近似及能量轉換係數。已作距離與消光校正，光球可用近似黑體描述。

時間反映穿出區的動力學尺度，能量除以每克可提供的震波動能尺度，可估計參與發光的星周物質量級。

## 核心理論推導

### 1. 先用兩側光譜把溫度與面積拆開

```text
Fλ≈π Bλ(Tcol)(Rbb/D)² 10^(−0.4 Aλ)
```

距離 D 與消光 Aλ 已知時，光譜顏色主要約束溫度，幅度再決定面積。若只在高溫黑體的瑞利–金斯尾端，Bλ 與 T 幾乎線性，Rbb²T 會退化。紫外資料接近峰值，能打破部分退化。 [1](<https://www.nature.com/articles/s41586-024-07116-6>) [2](<https://arxiv.org/html/2310.10727v2>)

成立條件：連續譜近似稀釋黑體，需遮蔽或考慮譜線。Swift 早期飽和，作者用 HST 光譜與未飽和測光交叉檢查。

### 2. 觀測升溫與總輻射功率

```text
Lbol≈4πRbb²σ Tcol⁴
```

在最初數天，作者取得約 1.9×10¹⁴ cm 的近乎固定光球尺度，而溫度由約 13,000 K 升至約 32,000 K。逐時刻擬合得到的 L 與 T 不可與另一時刻半徑任意組合。 [1](<https://www.nature.com/articles/s41586-024-07116-6>) [2](<https://arxiv.org/html/2310.10727v2>)

成立條件：稀釋、非球對稱與消光的不確定度會改變 Rbb。

### 3. 由光子與震波誰先抵達表面定位穿出

```text
tdiff∼τΔr/c，tadv∼Δr/vs ⇒ τbo∼c/vs
```

光子隨機漫步超過氣層所需時間與層厚乘光深成正比。當擴散時間降至震波穿越時間，輻射可逸出。若星外還有高光深物質，這個位置會落在恆星表面之外。 [1](<https://www.nature.com/articles/s41586-024-07116-6>) [2](<https://arxiv.org/html/2310.10727v2>)

成立條件：採彌散近似與局部特徵厚度；稀薄處不能延用擴散式。

### 4. 用半徑與速度交叉檢驗天數

```text
tbo≈1.9×10¹⁴ cm/(8.0×10⁸ cm/s)=2.74884 d
```

8000 km/s 是從光譜估得的光球速度代理量。同一半徑單純除以光速僅約 0.073 日。兩個時間所對應的物理機制不同。 [1](<https://www.nature.com/articles/s41586-024-07116-6>) [2](<https://arxiv.org/html/2310.10727v2>)

成立條件：採與論文相同的特徵穿出時間模型。只傳播半徑誤差得 0.29 日，速度與幾何誤差另計。

### 5. 從能量預算估算受衝擊氣體量

```text
Msh≈Lbo tbo/vs²=7.28×10⁻³ M☉
```

將 3.9×10⁴³ erg/s 乘以穿出時間，再除以速度平方。這與作者報告的 (7.4±2)×10⁻³ M☉ 相容。光度與速度都有獨立的測量與模型誤差。 [1](<https://www.nature.com/articles/s41586-024-07116-6>) [2](<https://arxiv.org/html/2310.10727v2>)

成立條件：沿用作者量級係數，不把亮度轉換效率當成已獨立測得。

### 6. 說明質量損失率用了哪一種密度

```text
ρchar≈3Msh/(4πRbo³)，Ṁchar≈4πRbo²ρchar vw
```

由上述中央值取球平均密度約 5.04×10⁻¹³ g/cm³，代 30 km/s 得 0.01088 M☉/年。若假設從原點延伸的理想穩態 r⁻² 風，外緣局部密度僅為球平均的三分之一，故估計有幾何依賴。 [2](<https://arxiv.org/html/2310.10727v2>) [1](<https://www.nature.com/articles/s41586-024-07116-6>)

成立條件：vw 是外層星周氣體速度，必須與數千 km/s 的震波速度區分。

## 證據與結果

在作者採用的模型下，最初約三日明顯升溫與近定光球半徑支持震波從緻密星周物質穿出的解釋。 [1](<https://www.nature.com/articles/s41586-024-07116-6>) [2](<https://arxiv.org/html/2310.10727v2>)

證據閱讀範圍：full-text
限制：僅有光學增亮無法支持同樣推論，距離、消光、稀釋與線遮蔽進入光球解。

從已公布近似輸入重新算得 2.74884 日、0.007278 M☉ 與 0.010880 M☉/年，與作者報告的 2.75 日、0.0074 M☉ 與 0.011 M☉/年相容。 [2](<https://arxiv.org/html/2310.10727v2>) [1](<https://www.nature.com/articles/s41586-024-07116-6>)

證據閱讀範圍：full-text
限制：最後一項使用特徵密度換算，並非從逐年風量獨立量出的時間序列。

## 方法

- 多波段光譜能量分布
- 光深與動力時間尺度比較
- 震波能量預算及球平均密度核算

## 未解問題

- 若改用隨時間變動的色溫修正因子及消光曲線，初期「半徑近定」與「溫度上升」各可承受多大的系統偏移？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-024-07116-6>) [2](<https://arxiv.org/html/2310.10727v2>) [4](<https://www.wiserep.org/object/23278>)
- 若氣體集中在薄殼或只有部分立體角被遮蔽，哪些遲期譜線或 X 射線時間演化能分別限制覆蓋率、局部密度與震波速度？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-024-07116-6>) [2](<https://arxiv.org/html/2310.10727v2>)

## 重現研究設計：用公開的半徑、速度與峰值光度重算星周氣體尺度

輸入：Python 3；check_breakout.py 內列作者採用的四個物理輸入。

1. 將半徑、時間、速度統一為 cgs。
2. 先算穿出日數，與半徑誤差對應的項並列。
3. 由光度與時間算受衝擊質量，再由球平均算密度。
4. 只在質量通量式使用 30 km/s 的慢風速度，與論文估值比較。

基線：作者稿穿出模型段落的 2.75 日、7.4×10⁻³ M☉ 與 0.011 M☉/年。

診斷：
- 將 R/vs 與 R/c 都換算為日，檢查採用的速度和時間尺度。
- 區分球平均密度與穩態風外緣的局部密度。

交付：
- 附所有常數與輸入的核算程式
- 穿出時間、質量及特徵密度的輸出

計算資源：已在本機以 Python 標準函式庫執行。
範圍：核對發表物理量之間的換算；原始光譜、Swift 飽和修正與消光擬合未重做。
預期用途：回報 2.74884 d、5.0373×10⁻¹³ g/cm³、0.0108798 M☉/年。

## 已執行的數值核對

實跑公布輸入的量綱核算，穿出時間 2.74884 日、受衝擊氣體 0.007278 M☉。執行 python3 check_breakout.py。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G05-008/check_breakout.py)

## 本機來源材料

材料清單：sources/global-frontier/G05-008/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [4](<https://www.wiserep.org/object/23278>) 辨識事件與資料來源。
- [2](<https://arxiv.org/html/2310.10727v2>) 檢查如何將光球速度用於穿出模型。
- [1](<https://www.nature.com/articles/s41586-024-07116-6>) 對照出版結論與多波段證據。

## 參考文獻

[1] E. A. Zimmerman, I. Irani, P. Chen, A. Gal-Yam 等. The complex circumstellar environment of supernova 2023ixf. 2024. Nature 627, 759–763. https://www.nature.com/articles/s41586-024-07116-6
DOI: 10.1038/s41586-024-07116-6
查核範圍：核對紫外—光學觀測、作者隸屬與星周氣體解釋。

[2] E. A. Zimmerman 等. Resolving the explosion of supernova 2023ixf in Messier 101 within its complex circumstellar environment. 2024. 作者稿 v2. https://arxiv.org/html/2310.10727v2
DOI: 10.48550/arXiv.2310.10727
查核範圍：閱讀穿出段落、黑體擬合與光譜速度方法，核算 L、R 與 vs 導出的量。

[3] Weizmann Institute of Science. The complex circumstellar environment of supernova 2023ixf — Weizmann research output. 2024. 機構研究成果紀錄. https://weizmann.elsevierpure.com/en/publications/the-complex-circumstellar-environment-of-supernova-2023ixf/
DOI: 未提供
查核範圍：核對作者團隊、機構參與與出版資訊。

[4] WISeREP. SN 2023ixf — WISeREP object 23278. 頁面未標年份. 公開超新星物件與光譜資料入口. https://www.wiserep.org/object/23278
DOI: 未提供
查核範圍：定位 SN 2023ixf 的觀測資料入口；本文未重算全部原始光譜。


---

# 兩個自旋配不成對，為什麼仍能證明四個自旋糾纏？

Multipartite entanglement witnessed by neutron spectra of KYbSe₂

學門：P07, P05, P04
機構：美國橡樹嶺國家實驗室（ORNL）及合作者
關係：第一作者在作者稿列橡樹嶺中子散射部。團隊以 ORNL 的散裂中子源測量低溫三角晶格磁體的動態散射。
機構 ni2026-231：第一作者在作者稿列橡樹嶺中子散射部。團隊以 ORNL 的散裂中子源測量低溫三角晶格磁體的動態散射。 [1](<https://doi.org/10.1038/s41567-023-02259-1>) [2](<https://arxiv.org/pdf/2109.11527>) [3](<https://impact.ornl.gov/en/publications/proximate-spin-liquid-and-fractionalization-in-the-triangular-ant/>)
狀態：實跑出版者圖 4(b) 的三組數列，另與圖 4(c) 的積分結果逐溫度比較
查核：2026-12-01

## 研究問題

已知散射動量與能量轉移，如何將全晶格的線性響應換成可檢驗的糾纏深度下限？

在 0.3 K 的 KYbSe₂，逐對自旋的相關量不足以見證雙體糾纏，但整個晶格對特定動量的動態響應能見證至少四體糾纏。這兩個判準分別讀取約化態與集體漲落。

## 前沿意義

在磁有序轉變附近，單靠寬廣激發連續譜難以排除多粒子散射。量化糾纏深度可提供另一個檢驗，並揭示絕對強度校準對結論的影響。

## 先備理論

- 自旋二分之一的約化密度矩陣
- 詳細平衡與波動耗散關係
- 線性響應與加權數值積分

## 形式系統

```text
nQFI=(3S²)⁻¹ ∫₀∞ tanh(E/2kBT)[1−exp(−E/kBT)]S(K,E)dE
```

- E 為中子損失的能量，與 kBT 都採 meV。
- S=1/2 為局域自旋，S(K,E) 是論文歸一化的正能量動態結構因子。

假設：
- 用此單位與自旋分量規約的絕對強度。熱平衡且同一溫度測量。

由 q=K 的集體觀測量建構見證量。若 nQFI>m，起碼有 m+1 體的糾纏深度；低於門檻時無法反推可分性。

## 核心理論推導

### 1. 選擇集體量所探測的波向量

```text
H=J₁Σ⟨ij⟩ Si·Sj + J₂Σ⟨⟨ij⟩⟩ Si·Sj
```

反鐵磁三角形無法讓三條邊同時反平行。最近鄰經典最低能的自旋方向差 120°，晶格該關聯對應 K=(1/3,1/3,0)。在 K 附近加總有限動量窗的中子光譜可放大此集體模式。 [1](<https://doi.org/10.1038/s41567-023-02259-1>) [2](<https://arxiv.org/pdf/2109.11527>)

成立條件：此式是近似各向同性平面模型。實際樣品仍可能有層間交換。

### 2. 先用逐對相關量算兩體判準

```text
Cij=max(0,−2Gij−1/2)，Gij=⟨Si·Sj⟩
```

對 SU(2) 不變的兩個自旋二分之一，單態權重為 1/4−Gij，雙體 concurrence 在該權重大於 1/2 才非零。圖 4(a) 首個近鄰殼層 G≈−0.159，高於 −0.25 門檻。 [2](<https://arxiv.org/pdf/2109.11527>) [4](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-023-02259-1/MediaObjects/41567_2023_2259_MOESM6_ESM.zip>)

成立條件：判準使用旋轉不變的兩自旋態。各向異性系統需要取得更多分量。

### 3. 由散射求耗散響應

```text
χ″(K,E) ∝ [1−exp(−E/kBT)]S(K,E)
```

熱平衡的詳細平衡關係將能量損失與獲得的訊號連結。將兩側相減，可以從正能量的動態結構因子重建響應的反對稱部分。 [2](<https://arxiv.org/pdf/2109.11527>) [4](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-023-02259-1/MediaObjects/41567_2023_2259_MOESM6_ESM.zip>)

成立條件：絕對尺度與磁形狀因子需已處理；積分使用作者提供的歸一化光譜。

### 4. 用溫度核選出能見證糾纏的漲落

```text
w(E)=tanh(E/2kBT)[1−exp(−E/kBT)]
```

低能極限的權重按 (E/kBT)²/2 消失，高能端則趨近 1。若散射能量採 meV，要將溫度乘以 kB≈0.08617 meV/K 後再代入。 [2](<https://arxiv.org/pdf/2109.11527>) [4](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-023-02259-1/MediaObjects/41567_2023_2259_MOESM6_ESM.zip>)

成立條件：只處理正能量，不能再把詳細平衡的負能量訊號疊加一次。

### 5. 逐溫度在公開能窗積分

```text
nQFI≈(4/3)Σⱼ (Eⱼ₊₁−Eⱼ)(wⱼSⱼ+wⱼ₊₁Sⱼ₊₁)/2
```

從圖 4(b) 原始圖表檔取正能量格心，逐區間做梯形積分。0.3、1、2 K 分別得到 3.52902、1.39485、0.81567；比較對象是另一檔案 4(c) 的 3.44061、1.39471、0.81545。 [1](<https://doi.org/10.1038/s41567-023-02259-1>) [2](<https://arxiv.org/pdf/2109.11527>) [4](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-023-02259-1/MediaObjects/41567_2023_2259_MOESM6_ESM.zip>)

成立條件：格心積分僅涵蓋約 0.01 至 1.99 meV。0.3 K 的差額應保留，未重建作者的全部離散化與儀器處理。

### 6. 將連續數值轉為糾纏深度下限

```text
nQFI>m ⇒ 深度 ≥ m+1
```

對 k-可產生的態，歸一化 Fisher 資訊有對應上界。0.3 K 的中央值超過 3，1 K 超過 1，2 K 低於 1，依次見證至少四體、至少兩體，以及此觀測量暫無非平凡下限。 [1](<https://doi.org/10.1038/s41567-023-02259-1>) [2](<https://arxiv.org/pdf/2109.11527>) [4](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-023-02259-1/MediaObjects/41567_2023_2259_MOESM6_ESM.zip>)

成立條件：系統誤差若改變絕對強度，門檻判讀也會變動。這是對特定集體量的充分條件。

## 證據與結果

0.3 K 的圖表輸出為 nQFI=3.44061，圖 4(c) 所附誤差約 0.141。從圖 4(b) 另作有限窗積分得到 3.52902，相同的四體判讀對這兩種數值都成立。 [1](<https://doi.org/10.1038/s41567-023-02259-1>) [2](<https://arxiv.org/pdf/2109.11527>) [4](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-023-02259-1/MediaObjects/41567_2023_2259_MOESM6_ESM.zip>)

證據閱讀範圍：full-text
限制：差額約 0.088，未複製底層歸一化流程；圖表誤差與兩種積分之差不應當作相互獨立的統計試驗。

擬合的交換比 J₂/J₁≈0.047(7)，樣品在約 0.29 K 仍出現磁有序。動態散射與多體見證共同支持接近自旋液體區域的解讀。 [1](<https://doi.org/10.1038/s41567-023-02259-1>) [2](<https://arxiv.org/pdf/2109.11527>) [3](<https://impact.ornl.gov/en/publications/proximate-spin-liquid-and-fractionalization-in-the-triangular-ant/>)

證據閱讀範圍：full-text
限制：糾纏深度、寬連續譜及交換比均無法各自識別基態的拓撲序。

## 方法

- 低溫非彈性中子散射
- 詳細平衡與 Fisher 資訊見證
- 按實測能量格心梯形積分

## 未解問題

- 若動量窗由 ±0.025 倒晶格單位逐步縮小，K 點峰的強度、背景及 Fisher 深度的可信下限會如何變化？（編輯延伸提案）[2](<https://arxiv.org/pdf/2109.11527>) [4](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-023-02259-1/MediaObjects/41567_2023_2259_MOESM6_ESM.zip>) [5](<https://doi.org/10.14461/oncat.data.64bed7e0fd6850c0afce4da2/1995350>)
- 能否在層間交換與平面 J₂ 的模型中，同時重現 0.29 K 的有序和有限頻率的激發連續譜？哪些動量點的測量最能區分兩種機制？（編輯延伸提案）[1](<https://doi.org/10.1038/s41567-023-02259-1>) [2](<https://arxiv.org/pdf/2109.11527>) [5](<https://doi.org/10.14461/oncat.data.64bed7e0fd6850c0afce4da2/1995350>)

## 重現研究設計：從三組公開散射光譜重建圖 4(c) 的糾纏見證量

輸入：出版者圖 4 ZIP 的 Fig4(b)_0.3K、1K、2K 與 4(c) 數值，搭配本卡 Python 3 程式。

1. 下載來源 D 的 ZIP，保留原檔。
2. 執行 python3 check_fisher.py 圖表檔路徑，以 SHA-256 核對指定版本。
3. 以正能量格心作梯形積分，逐一比較各溫度。
4. 離線無 ZIP 時直接執行 python3 check_fisher.py，加總先前計算的四個分段積分。

基線：作者圖 4(c) 的三筆中央值及 0.3 K 的四體門檻。

診斷：
- 符號與能量單位會改變溫度核。
- 0.3 K 差約 0.088，另外兩個溫度各差小於 0.001。

交付：
- 可指定圖 4 原始 ZIP 的核算程式
- 逐溫度積分值與出版者數值差

計算資源：Python 3 標準函式庫。原檔模式及離線模式均已執行。
範圍：已從公開實測圖表數列獨立積分；預設離線模式核對分段總和。未從中子事件資料重做背景扣除與強度標定。
預期用途：0.3 K 與 1 K 分別跨過 3 與 1 的門檻，2 K 未跨過 1。

## 已執行的數值核對

原檔模式已實跑出版者圖 4(b) 的三條數列。無參數模式離線加總四段已計算積分。完整執行方法見研究實作。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G05-009/check_fisher.py)

## 本機來源材料

材料清單：sources/global-frontier/G05-009/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://arxiv.org/pdf/2109.11527>) 推導判準及熱核。
- [4](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-023-02259-1/MediaObjects/41567_2023_2259_MOESM6_ESM.zip>) 逐溫度重算積分。
- [1](<https://doi.org/10.1038/s41567-023-02259-1>) 將見證量與交換及相態的論據一起判讀。

## 參考文獻

[1] A. Scheie, E. A. Ghioldi, J. Xing 等. Proximate spin liquid and fractionalization in the triangular antiferromagnet KYbSe₂. 2023. 線上出版於 2023 年，Nature Physics 20（2024），74–81. https://doi.org/10.1038/s41567-023-02259-1
DOI: 10.1038/s41567-023-02259-1
查核範圍：核對作者、機構、來源資料索引與研究結論。

[2] A. O. Scheie 等. Witnessing quantum criticality and entanglement in the triangular antiferromagnet KYbSe₂. 2021. 2021 年首發的作者稿及補充方法. https://arxiv.org/pdf/2109.11527
DOI: 10.48550/arXiv.2109.11527
查核範圍：核讀圖 4 與補充資料的動態響應、兩體見證及歸一化公式。

[3] Oak Ridge National Laboratory. ORNL research output — Proximate spin liquid and fractionalization in the triangular antiferromagnet KYbSe₂. 2024. ORNL 機構正式出版紀錄. https://impact.ornl.gov/en/publications/proximate-spin-liquid-and-fractionalization-in-the-triangular-ant/
DOI: 未提供
查核範圍：核對研究人員、合作及出版卷期。

[4] A. Scheie 等. Source Data Fig. 4 — static correlations, energy spectra and normalized QFI. 2023. 期刊圖 4 的公開來源 ZIP. https://static-content.springer.com/esm/art%3A10.1038%2Fs41567-023-02259-1/MediaObjects/41567_2023_2259_MOESM6_ESM.zip
DOI: 未提供
查核範圍：已下載核對雜湊，讀取 Fig4(a)、三個 (b) 檔及 (c)，用獨立梯形積分比較。

[5] Daniel Pajerowski, Allen Scheie, Alan Tennant. KYbSe2 CNCS and ARCS B=0 scattering. 2023. 公開資料典藏 DOI. https://doi.org/10.14461/oncat.data.64bed7e0fd6850c0afce4da2/1995350
DOI: 10.14461/oncat.data.64bed7e0fd6850c0afce4da2/1995350
查核範圍：核對歸檔標題與識別碼；本次數值運算取自出版者圖 4 數列。


---

# 史丹佛｜十六個自旋能記住幾種圖案？用吸引域衡量光腔自旋玻璃的聯想記憶

Counting retrievable basins in a driven quantum-optical spin glass

學門：P04, P05, X02
機構：史丹佛大學／Lev 實驗室
關係：Marsh、Schuller、Ji、Hunt、Ganguli 與 Lev 署名史丹佛。Gopalakrishnan 與 Keeling 分別來自普林斯頓及聖安德魯斯。實驗在 Lev 團隊的多模光腔平台進行。
機構 ni2026-021：Marsh、Schuller、Ji、Hunt、Ganguli 與 Lev 署名史丹佛。Gopalakrishnan 與 Keeling 分別來自普林斯頓及聖安德魯斯。實驗在 Lev 團隊的多模光腔平台進行。 [2](<https://arxiv.org/html/2509.12202v1>) [3](<https://news.stanford.edu/stories/2026/09/spin-glass-memory-ai-research>)
狀態：已核對作者稿中有限網路的容量比與原子位移量
查核：2026-12-01

## 研究問題

非平衡的自旋鬆弛能讓多少個自然形成的能量低谷成為容錯記憶？光鑷中原子位置的變形如何改變同一耦合網路的表現？

兩張只差一個像素的黑白圖，何時會被回想成同一個記憶？研究者用原子集合的兩種自旋方向編碼像素，由光腔耦合決定哪些圖案具有吸引力。每個候選記憶都經過刻意翻錯自旋的測試，只有能容忍至少一個錯誤、且達到指定提取機率的圖案，才會貢獻容量。

## 前沿意義

一個能量低谷可能只接收單一初始圖案。研究將光腔多體動力學與圖案辨識的操作定義放在同一實驗中，直接比較自然吸引子、有限自旋數下的 Hopfield 基準，以及新記憶增加時的錯誤容忍度。

## 先備理論

- Ising 自旋、受挫耦合與能量景觀
- 量子光學中的色散消去與耗散
- 二項試驗、漢明距離與自助抽樣

## 形式系統

```text
Cθ(J) = Σμ 1{bμ(θ) ≥ 1}，其中 Pμ(bμ)=θ
```

- Pμ(e) 是隨機翻錯 e 個刺激自旋後回到候選圖案 μ 的機率。bμ 是錯誤數軸上回想曲線與機率門檻 θ 的交點。
- J 由各原子雲在腔內的位置決定，Cθ 是固定 J 的容量。

假設：
- 原文以 θ=0.5 為主要門檻；比較基準時須沿用相同網路大小、容錯準則與對稱圖案的計數方式。

容量取決於動力學能否糾正錯誤。若只列舉低能態，沒有觀測其周圍會流入多少初態，就不能替實驗計數。

## 核心理論推導

### 1. 由光腔有效哈密頓量辨認自旋偏置

```text
H = ωz Σᵢ Sᵢᶻ − g Σᵢⱼ Jᵢⱼ SᵢˣSⱼˣ − Σᵢ fᵢSᵢˣ
```

色散極限下，腔模交換把不同原子雲的密度波相位耦合成集體自旋。外加 fᵢ 選擇起始圖案，將 fᵢ 降到零後才觀察回想結果。 [2](<https://arxiv.org/html/2509.12202v1>) [4](<https://doi.org/10.1103/PhysRevX.11.021048>)

成立條件：取 ℏ=1，係數與雙重和沿用作者稿式 (1)。耗散另由開放系統動力學描述。

### 2. 由圖案重疊求必須更正的自旋數

```text
q(s,ξ) = n⁻¹Σᵢsᵢξᵢ，dH(s,ξ) = n(1−q)/2
```

每一對相同自旋貢獻 +1，不同者貢獻 −1。若圖案要保留一個嚴格的容錯半徑，應從每一層固定漢明距離抽取刺激，而不是只測試與記憶完全相同的輸入。 [2](<https://arxiv.org/html/2509.12202v1>)

成立條件：離散圖案已由全像讀出判別，固定參考圖案及其自旋反演慣例。

### 3. 用回想曲線確定吸引域半徑

```text
P(e)=a₁[1−tanh(a₂e−a₃)] ⇒ b(θ)=[a₃+artanh(1−θ/a₁)]/a₂
```

在不同翻錯數下，將回到參考叢集的次數除以試驗次數。由擬合的遞減曲線求交點，可以使用多個 e 的觀測，不必由一個試驗決定成敗。 [2](<https://arxiv.org/html/2509.12202v1>)

成立條件：交點落在擬合定義域，a₂>0。曲線形式是作者採用的估計器，外插能力需另查。

### 4. 將連續吸引域估計轉為容量

```text
C₀.₅ = Σμ 1{bμ(0.5) ≥ 1}
```

同一候選圖案跨過一個自旋的界線便改變計數。作者重抽回想試驗以估每個 b 的不確定度，再傳到網路容量。有限樣本下，報告的平均容量可帶小數。 [2](<https://arxiv.org/html/2509.12202v1>)

成立條件：候選來自抽樣及階層分群。很小或罕見的吸引域可能未被發現。

### 5. 以相同門檻比較有限大小的基準

```text
25 / 3.59 = 6.9638；11.9 / 3.59 = 3.3148
```

作者稿圖 S4 將 n=16 的 Hopfield 網路對儲存圖案數 P 最佳化，最大平均值約 3.59。25 是特定較軟陷阱網路的容量，11.9 則是五個常規網路的平均。比較時必須保留這兩種分子。 [1](<https://doi.org/10.1126/science.aec3917>) [2](<https://arxiv.org/html/2509.12202v1>)

成立條件：分母來自有限網路的數值基準。這裡只核對已印出的中心值。

### 6. 由短時位移說明耦合如何回饋

```text
δJᵢⱼ ≃ ∇ᵢJᵢⱼ·δrᵢ + ∇ⱼJᵢⱼ·δrⱼ
```

降低光鑷功率後，同一特定網路的平均位移由 1.32 變為 1.82 μm。先做位置的一階展開，便可看到自旋圖案若改變光力，就可能間接調整其後的有效連結。 [2](<https://arxiv.org/html/2509.12202v1>) [4](<https://doi.org/10.1103/PhysRevX.11.021048>)

成立條件：展開只描述小位移。位移大小本身無法決定每個 δJ 的方向，也無法直接推算記憶容量。

## 證據與結果

作者稿圖 3 及 S4 的 n=16 網路，常規五組平均容量為 11.9(6)。放軟陷阱的 J₁ 為 25(2)，相對於 Hopfield 3.59 基準為 6.9638 倍。 [1](<https://doi.org/10.1126/science.aec3917>) [2](<https://arxiv.org/html/2509.12202v1>)

證據閱讀範圍：full-text
限制：單一軟陷阱 J₁ 的提升不能外推為所有網路的平均。此核對從公開數字出發，原始逐次全像影像未重分析。

J₁ 在常規條件約有 14(1) 個記憶。圖 4 所報的原子雲平均位移增加約 0.50 μm，單一網路的容量比約 1.79。 [2](<https://arxiv.org/html/2509.12202v1>)

證據閱讀範圍：full-text
限制：提取門檻、陷阱剛性與候選圖案取樣都影響結果；這裡的位移是有泵浦時的短時響應。

## 方法

- 全像讀出與自旋圖案分群
- 帶有隨機翻轉錯誤的刺激試驗
- 回想曲線擬合與兩層自助抽樣
- 有限 n 的 Hebbian 網路數值基準

## 未解問題

- 同樣容量下，實測自旋翻轉的時間順序能否區分最陡下降、熱浴型更新或其他非平衡機制？作者指出時間解析觀測可檢驗目前來自容量比較的動力學推論。（來源提出）[2](<https://arxiv.org/html/2509.12202v1>)
- 將成功門檻從 50% 提高到 75% 後，哪些候選圖案的分類對抽樣次數最敏感？用固定試驗預算比較均勻取樣與靠近半徑邊界的適應性取樣。（編輯延伸提案）[2](<https://arxiv.org/html/2509.12202v1>)

## 重現研究設計：從圖 3、圖 4 與圖 S4 核對三種容量比較

輸入：作者稿的五網路平均 11.9、J₁ 的 14 與 25、基準 3.59，以及同一網路兩個位移中心值。

1. 在作者稿圖 3 辨認五網路平均與單一網路的不同記號。
2. 由圖 S4 查 n=16、P=4 的有限 Hopfield 基準。
3. 執行 python3 check_capacity.py，比較常規平均、軟陷阱與軟硬陷阱比值。
4. 對照圖 4 的位移結果，保留其單位與比較條件。

基線：有限 n、相同回想門檻下的 Hopfield 數值結果。

診斷：
- 確認未將 25 誤作全部網路的平均值。
- 比較時保留 50% 門檻、n=16 及圖 S4 的有限網路基準。

交付：
- 離線核對程式
- 容量倍數與陷阱位移的數值對照

計算資源：Python 3 標準函式庫。
範圍：實際重算摘要倍數與偏移量；容量的逐次實驗分類及基準模擬仍須原始資料。
預期用途：得到 6.9638、3.3148 與單一網路軟硬陷阱之比 1.7857。

## 已執行的數值核對

重算已刊模型基準與實驗容量的比值：較軟陷阱單一網路 6.9638 倍，常規條件五網路平均 3.3148 倍。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G04-001/check_capacity.py)

## 本機來源材料

材料清單：sources/global-frontier/G04-001/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [4](<https://doi.org/10.1103/PhysRevX.11.021048>) 先比較熱更新與腔誘導動力學所取樣的低能態。
- [2](<https://arxiv.org/html/2509.12202v1>) 從單一刺激如何成為記憶，讀到圖 S4 的基準。
- [1](<https://doi.org/10.1126/science.aec3917>) 核對正式論文報告的倍率與適用的有限系統。

## 參考文獻

[1] Brendan P. Marsh, David Atri Schuller, Yunpeng Ji, Henry S. Hunt, Surya Ganguli, Sarang Gopalakrishnan, Jonathan Keeling, Benjamin L. Lev. High-capacity associative memory in a quantum-optical spin glass. 2026. Science 正式論文. https://doi.org/10.1126/science.aec3917
DOI: 10.1126/science.aec3917
查核範圍：核對正式題名、作者與摘要的七倍容量主張。

[2] Brendan P. Marsh 等. High-capacity associative memory in a quantum-optical spin glass — author manuscript and supplement. 2025. 作者稿 v1，含補充方法. https://arxiv.org/html/2509.12202v1
DOI: 10.48550/arXiv.2509.12202
查核範圍：查閱式 (1)、圖 2–4、圖 S4、補充方法 II 及 V。數值核對使用此固定版本。

[3] Stanford University. Physics advance could improve how AI remembers and learns. 2026. 史丹佛研究報導. https://news.stanford.edu/stories/2026/09/spin-glass-memory-ai-research
DOI: 未提供
查核範圍：核對實驗地點、作者職務及光腔平台。

[4] Brendan P. Marsh 等. Enhancing Associative Memory Recall and Storage Capacity Using Confocal Cavity QED. 2021. Physical Review X 理論前作. https://doi.org/10.1103/PhysRevX.11.021048
DOI: 10.1103/PhysRevX.11.021048
查核範圍：核對共焦腔耦合產生可回想吸引域的理論背景。


---

# 柏克萊｜從離核 0.914 角秒的恆星瓦解，如何推斷一顆游離黑洞？

Inferring a displaced massive black hole from the transient AT2024tvd

學門：E05, P06, M06
機構：加州大學柏克萊分校／AT2024tvd 合作團隊
關係：第一作者 Yuhan Yao 及 Ryan Chornock、Raffaella Margutti 等合作者署名柏克萊。跨機構團隊整合巡天、HST、Chandra 與 VLA 資料；作者在 Zenodo 分列光譜資料提供者。
機構 ni2026-025：第一作者 Yuhan Yao 及 Ryan Chornock、Raffaella Margutti 等合作者署名柏克萊。跨機構團隊整合巡天、HST、Chandra 與 VLA 資料；作者在 Zenodo 分列光譜資料提供者。 [2](<https://arxiv.org/html/2502.17661v2>) [4](<https://news.berkeley.edu/2025/05/08/not-one-but-two-massive-black-holes-are-eating-away-at-this-galaxy/>)
狀態：已核對作者八份光譜的靜止系時相，並由天球座標重算投影偏距
查核：2026-12-01

## 研究問題

位置偏離、潮汐瓦解的分類、黑洞質量與來源歷史，分別由哪些觀測約束？原圖若不再可得，作者公佈的座標及光譜仍能驗證哪些結果？

一個在星系影像上離中心不到一角秒的閃光，可能是測位誤差、星系核活動，也可能是另一顆黑洞撕裂了恆星。關鍵在於用同張高解析影像同時求出宿主中心和點源位置，再以光譜、光變、X 射線和無線電追問發光源的物理身分。

## 前沿意義

偏好星系核的搜尋條件會漏掉離核事件。測得顯著偏距只是第一步；要從這類發現估計游離黑洞族群，還要理解亮宿主的表面亮度、巡天角解析度與光變事件率造成的選樣。

## 先備理論

- 光學巡天差分測光與點擴散函數
- 球面小角近似與宇宙學角徑距離
- 潮汐半徑、事件視界與吸積光譜

## 形式系統

```text
θ² ≈ (Δα cos δ)² + (Δδ)²，R⊥ = DA(z) θ
```

- α、δ 分別是赤經與赤緯。赤經以時間秒表示時，每秒先換成 15 角秒。
- DA 是角徑距離，θ 需換成弧度。R⊥ 為天空平面上的投影距離。

假設：
- 兩源相隔約一角秒，切平面近似足夠。使用論文的平直 ΛCDM 宇宙學與同一張 HST 影像。

同一角距對應的物理距離隨紅移及宇宙學而變，三維距離還需要視線方向的資訊。

## 核心理論推導

### 1. 從潮汐剪力決定發光事件可發生的區域

```text
GM•R★/rt³ ∼ GM★/R★² ⇒ rt ∼ R★(M•/M★)^(1/3)
```

衡量黑洞橫跨恆星的引力梯度與恆星表面自引力。在接近潮汐半徑的軌道上，碎片可能供應持續的吸積輻射。與 X 射線、光譜及光變證據合併，才能據此辨認事件。 [2](<https://arxiv.org/html/2502.17661v2>)

成立條件：數量級估算忽略恆星結構與相對論吸收邊界。它無法從一次閃光單獨決定黑洞位置或質量。

### 2. 以空間模型拆開背景與點源

```text
I(x) ≈ [G(x;θg) + fδ(x−xt)] ∗ PSF + b
```

同時擬合宿主表面亮度 G 與點源位置 xt，避免把中央梯度算進暫現源。比較不同宿主輪廓的中心，可看到模型選擇引入的偏差。 [2](<https://arxiv.org/html/2502.17661v2>)

成立條件：PSF 代表同場星像。宿主中心誤差含模型形狀與殘差，不宜只取擬合的形式統計誤差。

### 3. 從表列座標取得帶符號的切面位移

```text
Δx = (42.5722−42.53271)×15 cos δ；Δy = 15.0635−14.311397；θ = hypot(Δx,Δy)
```

兩個座標的時、分與度、角分相同，僅剩秒量差。赤經的收斂因子不能省略。第 3.2.1 節採兩個位置各為 0.1 個 PSF 寬的保守誤差，獨立合成後為 0.00962″。 [1](<https://doi.org/10.3847/2041-8213/add7de>) [2](<https://arxiv.org/html/2502.17661v2>)

成立條件：取平均赤緯約 +28°50′15″，PSF FWHM 為 0.068″。計算使用作者稿印出的座標精度。

### 4. 用角徑距離換算離核距離

```text
DA = c/[H₀(1+z)] ∫₀ᶻ [Ωm(1+u)³+ΩΛ]^(−1/2) du；R⊥=DA θ
```

以光譜紅移 0.04494 積分，H₀=70 km s⁻¹ Mpc⁻¹、Ωm=0.3、ΩΛ=0.7。由表列座標得到 θ=0.913734″、R⊥=0.807615 kpc，落在論文報告的 0.808±0.009 kpc 內。 [2](<https://arxiv.org/html/2502.17661v2>)

成立條件：距離誤差若只取 θ 的誤差，得到論文尺度約 0.009 kpc。局部奇異速度與宇宙學模型誤差未列入此核對。

### 5. 將不同儀器的光譜置於同一時鐘

```text
Δtrest = (MJDobs − 60569)/(1+z)
```

原文以 g 波段極大日期為零點。讀出 Zenodo 各光譜檔名的觀測 MJD，再除掉時間膨脹係數，給出光譜與光變曲線一致的靜止系相位。 [3](<https://zenodo.org/records/15390460>) [2](<https://arxiv.org/html/2502.17661v2>)

成立條件：使用原作者封存的八個觀測起始時刻。光譜歸一化沒有改變時相。

### 6. 檢查質量推論的證據層次

```text
Lbb = 4πRbb²σSBTbb⁴；Ledd ∝ M•
```

多色光度估計黑體溫度與半徑。若改以晚期吸積盤光譜反演質量，須建模盤內緣及康普頓散射；若以恆星速度彌散估宿主中央黑洞質量，則須保留經驗關係的內在散布。 [2](<https://arxiv.org/html/2502.17661v2>) [5](<https://arxiv.org/abs/2602.12272v2>)

成立條件：黑體光度不直接給出質量。中央黑洞與離核黑洞使用不同資料，應分開報告誤差。

## 證據與結果

由座標重算 θ=0.913734″，及採光譜紅移的 R⊥=0.807615 kpc。八份作者光譜檔名重建的靜止系相位均吻合表 1 至 0.1 天。 [2](<https://arxiv.org/html/2502.17661v2>) [3](<https://zenodo.org/records/15390460>)

證據閱讀範圍：full-text
限制：此核對從作者擬合的中心位置及已縮減檔名開始。PSF、形態模型與觀測的儀器時間校準沒有重新擬合。

Yao 等由不同指標給出離核黑洞質量約 10^(6±1) M☉。宿主速度彌散可推得中央黑洞 log₁₀(M/M☉)=8.37，另有約 0.43 dex 的系統散布。 [1](<https://doi.org/10.3847/2041-8213/add7de>) [2](<https://arxiv.org/html/2502.17661v2>)

證據閱讀範圍：full-text
限制：兩個質量估計都有模型依賴。對晚期能譜的後續研究得到更窄的模型區間，仍須檢驗盤結構與背景光處理。

## 方法

- 暫現源／宿主形態的聯合測位
- 光譜紅移與角徑距離積分
- 多波段時序及光譜分類
- 不同吸積模型的質量估計比較

## 未解問題

- 巡天若放寬核距篩選，能否由人工注入與回收測試取得「離核距離 × 宿主亮度 × 暫現源光度」的完備度函數，再校正游離黑洞事件率？（編輯延伸提案）[2](<https://arxiv.org/html/2502.17661v2>) [4](<https://news.berkeley.edu/2025/05/08/not-one-but-two-massive-black-holes-are-eating-away-at-this-galaxy/>)
- 若深影像對離核星團或殘存矮星系只有上限，哪一項額外速度場或恆星族群資料最能區分遭剝離的核與動力拋射情境？請讓兩個情境各自預測可測量的量。（編輯延伸提案）[2](<https://arxiv.org/html/2502.17661v2>) [5](<https://arxiv.org/abs/2602.12272v2>)

## 重現研究設計：從八個光譜日期與兩個天球座標核對表 1 及核距

輸入：spectra-public.zip、check_transient.py、作者稿第 3.2.1 節。

1. 將本站節錄的光譜 ZIP 與腳本放在同個目錄。
2. 執行 python3 check_transient.py，逐一核對靜止系天數。
3. 由兩個星表座標重建核距及 10% PSF 寬度的誤差。
4. 對照光譜 z=0.04494 與摘要近似 z=0.045 的距離差異。

基線：論文表 1 的八個時相及摘要的角距、投影距離。

診斷：
- 日期序列必須含同日的三個不同曝光。
- 檢查赤經到角秒的 15 倍因子與 cos δ 投影，區分角徑距離及光度距離。

交付：
- 八份作者原始公開光譜的節錄與授權
- 可重跑的八筆時相、角距、採用誤差及物理距離

計算資源：Python 3 標準函式庫，無網路需求。
範圍：八筆時相、天球幾何與距離換算已重算。原始影像的宿主／點源分解未重新執行。
預期用途：表列八期全部吻合。以光譜紅移得到 0.807615 kpc。

## 已執行的數值核對

實算八條時相皆與原表吻合，由 HST 擬合座標重算 0.913734″ 與 0.807615 kpc。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G04-002/check_transient.py)

## 本機來源材料

材料清單：sources/global-frontier/G04-002/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [4](<https://news.berkeley.edu/2025/05/08/not-one-but-two-massive-black-holes-are-eating-away-at-this-galaxy/>) 辨認離核事件的發現策略。
- [2](<https://arxiv.org/html/2502.17661v2>) 沿著位置、時相、暫現光譜與宿主四項證據閱讀。
- [3](<https://zenodo.org/records/15390460>) 由封存的檔名自行還原論文表 1。
- [5](<https://arxiv.org/abs/2602.12272v2>) 檢查後續觀測引入了哪些新的盤模型假設。

## 參考文獻

[1] Yuhan Yao 等. A Massive Black Hole 0.8 kpc from the Host Nucleus Revealed by the Offset Tidal Disruption Event AT2024tvd. 2025. The Astrophysical Journal Letters 985, L48. https://doi.org/10.3847/2041-8213/add7de
DOI: 10.3847/2041-8213/add7de
查核範圍：核對正式出版資料與投影距離。

[2] Yuhan Yao 等. A Massive Black Hole 0.8 kpc from the Host Nucleus Revealed by the Offset Tidal Disruption Event AT2024tvd — author manuscript. 2025. 作者稿 v2. https://arxiv.org/html/2502.17661v2
DOI: 10.48550/arXiv.2502.17661
查核範圍：全文第 2、3.2、3.6、4 節與表 1；核對天球座標、PSF、紅移、觀測日期與形成情境。

[3] Yuhan Yao, Charlotte Ward, Chang Liu, Jacob Wise, Christoffer Fremling. Data for “A Massive Black Hole 0.8 kpc from the Host Nucleus Revealed by the Offset Tidal Disruption Event AT2024tvd”. 2025. 作者資料集 v1，CC BY 4.0. https://zenodo.org/records/15390460
DOI: 10.5281/zenodo.15390460
查核範圍：核對八份光譜及 Zenodo MD5。另列的 Scarlet2 筆記本處理其他巡天測位，未用於本篇 HST 數值核對。

[4] UC Berkeley. Not one, but two massive black holes are eating away at this galaxy. 2025. 柏克萊研究報導. https://news.berkeley.edu/2025/05/08/not-one-but-two-massive-black-holes-are-eating-away-at-this-galaxy/
DOI: 未提供
查核範圍：核對第一作者與研究團隊、巡天選樣及多波段定位策略。

[5] M. Guolo 等. The Wandering Supermassive Black Hole Powering the off-nuclear TDE AT2024tvd. 2026. 作者修訂稿，註記已刊 ApJ Letters. https://arxiv.org/abs/2602.12272v2
DOI: 10.48550/arXiv.2602.12272
查核範圍：核對摘要的晚期盤能譜模型、質量與局部星光上限；此處未重做該模型。


---

# 加州理工與 LIGO｜如何把一次黑洞合併拆成兩次量測，檢驗事件視界面積是否增加？

Testing horizon area growth with independent pre- and post-merger GW250114 posteriors

學門：P06, E05, M06
機構：加州理工學院／LIGO、Virgo 與 KAGRA 合作組
關係：加州理工團隊成員包括 Katerina Chatziioannou；LIGO 實驗室由加州理工與 MIT 共同運作。論文屬 LVK 合作組，GW250114 由兩座 LIGO 偵測器記錄，Virgo 與 KAGRA 當時沒有取數。
機構 ni2026-045：加州理工團隊成員包括 Katerina Chatziioannou；LIGO 實驗室由加州理工與 MIT 共同運作。論文屬 LVK 合作組，GW250114 由兩座 LIGO 偵測器記錄，Virgo 與 KAGRA 當時沒有取數。 [2](<https://arxiv.org/html/2509.08054v1>) [3](<https://www.ligo.caltech.edu/news/ligo20250910>)
狀態：已重算作者圖 5 參考時間的面積增長顯著度與含泛音的對照結果
查核：2026-12-01

## 研究問題

當分析捨去合併峰頂、只讓兩段資料各自決定黑洞參數，面積增長的證據有多強？更換振鈴模型後，差異是來自中心值還是不確定度？

若直接用一個本來就會讓視界面積增加的完整合併模型去擬合，就很難用結果檢驗面積定律。GW250114 的訊號夠強，合作組得以捨去最亮的合併區段，以較早的旋入推斷兩顆初始黑洞，以較晚的振鈴單獨推斷殘骸，再比較兩組面積後驗分布。

## 前沿意義

在準正常模振幅衰減與線性擾動模型適用之間，分析必須做時間窗的取捨。這次事件的高訊噪比讓研究者能直接變更截止時刻、比較基頻與泛音模型，量化面積檢驗受到哪些區段與假設支撐。

## 先備理論

- Kerr 度規、角動量與事件視界
- 匹配濾波、時間窗與準正常模
- 後驗分布、混合模型與獨立誤差傳播

## 形式系統

```text
A(M,χ)=8π(GM/c²)²[1+√(1−χ²)]，ΔA = Af − (A₁+A₂)
```

- χ = cJ/(GM²)，是無因次自旋。A₁、A₂ 對應相距甚遠的初始黑洞，Af 對應最終 Kerr 殘骸。
- tM=(1+z)GM/c³ 使用初始總質量；振鈴延遲另以最終質量尺度 tMf 表示。

假設：
- 採經典廣義相對論與近似無電荷的 Kerr 初末態。面積定理須配合能量條件與時空正則性假設；中間的強非線性區段不拿來約束兩段參數。

同一事件的三個視界面積有共同紅移尺度，取相對差可將其消去。微小的波形系統誤差仍可能透過質量、自旋的相關性進入結果。

## 核心理論推導

### 1. 由 Kerr 視界位置推出面積

```text
r± = rg[1±√(1−χ²)]，a=χrg，A=4π(r₊²+a²)=8πrg²[1+√(1−χ²)]
```

令 rg=GM/c²。用視界方程 r₊²−2rgr₊+a²=0，將二維曲面的面積寫成 8πrgr₊。固定質量時，自旋越接近極限，面積越小。 [2](<https://arxiv.org/html/2509.08054v1>)

成立條件：採無電荷、次極端 Kerr 解。兩個前身的面積在足夠早的時間視為各自孤立時的值。

### 2. 分別構造兩段資料的似然

```text
p(λi|d<) ∝ L(d<|λi)πi，p(λf|d>) ∝ L(d>|λf)πf
```

旋入的截止時刻與振鈴的起始時刻在峰頂兩側各自選擇。捨去中間區段可讓前後資料各自約束參數，避免完整合併模型事先把 ΔA 的符號寫進結果。 [2](<https://arxiv.org/html/2509.08054v1>)

成立條件：兩段推斷沿用作者的時間域處理、雜訊模型及參考天空位置。時間切割不可直接以頻率切割替代。

### 3. 從振鈴頻率和阻尼時間推回最終態

```text
h(t) ≃ Σₙ Bₙ exp[−(t−t₀)/τₙ] cos[2πfₙ(t−t₀)+φₙ]
```

對 Kerr 黑洞，頻率和阻尼時間受相同的最終質量與自旋約束。估計基頻或加入第一泛音，再用其後驗推回殘骸參數。較早的振鈴訊號雖強，對模態數與開始時間也較敏感。 [2](<https://arxiv.org/html/2509.08054v1>) [4](<https://zenodo.org/records/16877102>)

成立條件：單模主結果依作者指定在 10.5 tMf 附近開始；雙模對照取 6 tMf。從何時能忽略非線性是系統不確定度之一。

### 4. 將前後參數傳成兩個面積分布

```text
Ai=A(m₁,χ₁)+A(m₂,χ₂)，Af=A(Mf,χf)，δ=Af/Ai−1
```

必須在每一筆聯合樣本內做非線性轉換，先取質量、自旋的中位數會遺失兩者的相關性。兩個初始面積來自同一旋入樣本，前後兩段樣本則按獨立分布組合。 [2](<https://arxiv.org/html/2509.08054v1>) [4](<https://zenodo.org/records/16877102>)

成立條件：如果統一用偵測器系質量，分子分母取得相同 (1+z)² 因子。初始樣本的參考截點為 −40 tM。

### 5. 重建作者的高斯標準差指標

```text
Z = (μf−μi) / √(sf²+si²)
```

由兩個獨立分布之差的方差加法得到分母。依作者腳本等數量合併 ringdown 與 pyRing 的基頻樣本，每個管線取 2,000 筆，初始後驗有 8,175 筆。固定亂數種子 250114 後得 4.447211。 [2](<https://arxiv.org/html/2509.08054v1>) [4](<https://zenodo.org/records/16877102>)

成立條件：標準差採 ddof=0。這個指標從均值與方差得到，詮釋為高斯等效分離程度時要保留近似條件。

### 6. 檢查極端尾端與模型敏感度

```text
P̂(Af<Ai) = Σᵢⱼ 1{Af,j<Ai,i}/(Ni Nf)
```

對最後面積排序，以二分搜尋為每個初始面積計算較小樣本數。基頻組合有 2,831/32,700,000 個負差配對；這也說明直接計尾端與用兩個動差求 Z 是不同統計量。改用 8,000 筆雙模後驗重得 Z=3.633389。 [2](<https://arxiv.org/html/2509.08054v1>) [4](<https://zenodo.org/records/16877102>)

成立條件：配對會重複使用同一批後驗抽樣，不能把配對總數當作獨立觀測數。雙模同時改變開始時刻，兩種效應須一起解讀。

## 證據與結果

圖 5 的旋入參考時間 −40 tM，重算單模等權混合的高斯分離為 4.447211σ，取一位小數與原文 4.4σ 相符。更早開始且含泛音的雙模結果為 3.633389σ，與原文 3.6σ 相符。 [1](<https://doi.org/10.1103/kw5g-d732>) [2](<https://arxiv.org/html/2509.08054v1>) [4](<https://zenodo.org/records/16877102>)

證據閱讀範圍：full-text
限制：重算起點是作者釋出的前後面積後驗。沒有從 H1、L1 儀器應變重新估計波形、校準或採樣。

合作組報告 GW250114 的網路匹配濾波訊噪比約 80，兩顆前身的源系質量約為 33.6、32.2 個太陽質量。這使分時段檢驗在捨去峰頂附近訊號時仍保有約束力。 [1](<https://doi.org/10.1103/kw5g-d732>) [2](<https://arxiv.org/html/2509.08054v1>)

證據閱讀範圍：full-text
限制：此處列的質量來自全訊號參數推斷；面積定律的檢驗另外使用分段後驗。高斯 σ 的大小也受時間窗及波形模型影響。

## 方法

- 旋入與振鈴在時間域內分段推斷
- 準正常模頻譜估計與參數變換
- 獨立後驗配對與兩管線等權混合
- 平均及變異數分離與非參數尾部計數

## 未解問題

- 兩個振鈴管線等權混合時，總方差有多少來自管線內的後驗寬度，有多少來自兩者中心值的差異？若由等權連續改為偏重任一管線，何處開始明顯改變 Z？（編輯延伸提案）[2](<https://arxiv.org/html/2509.08054v1>) [4](<https://zenodo.org/records/16877102>)
- 若在多個截點中選取證據最強的一個，如何用預先定義的時間窗及含校準擾動的注入試驗評估選擇效應？這將如何影響跨事件比較？（編輯延伸提案）[2](<https://arxiv.org/html/2509.08054v1>) [4](<https://zenodo.org/records/16877102>)

## 重現研究設計：從四組公開後驗重算圖 5 的面積增長檢驗

輸入：area-posteriors.npz 包含 initial、ringdown、pyring、overtone。另附作者原始數值腳本節錄供查讀。

1. 將 NPZ 和 check_area.py 放在同一目錄，以安裝 NumPy 的 Python 3 執行 python3 check_area.py。
2. 依欄名檢查源資料與樣本數，旋入取 times=−40 對應的 area_insp_7。
3. 沿用作者順序與 250114 種子，從兩管線各取 2,000 筆後驗，先混合再計算均值與標準差。
4. 取雙模基頻加泛音的面積後驗，和相同旋入樣本再次計算。
5. 對全部初末樣本配對以排序計算負差，記錄此統計量與高斯近似的定義。

基線：原文圖 5、面積定律結果段落與補充說明的 4.4σ、3.6σ。

診斷：
- 四個陣列長度須為 8,175、4,000、2,000、8,000。
- 面積皆用相同單位；兩個管線混合時均須等權，使用母體標準差。

交付：
- 作者四組樣本節錄與三份分析腳本
- 本站可重跑的雙模型核對及負差配對數

計算資源：Python 3、NumPy。兩個後驗核對均已在本機執行。
範圍：重現指定截點的兩項後驗彙總結果，保留原始管線的取樣順序及固定種子。
預期用途：單模 4.447211σ，雙模 3.633389σ。原文的一位小數分別為 4.4σ 及 3.6σ。

## 已執行的數值核對

從釋出後驗重現 −40 tM 截點的 4.447211σ 與 3.633389σ；取一位小數均與論文吻合。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G04-003/check_area.py)

## 本機來源材料

材料清單：sources/global-frontier/G04-003/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1103/kw5g-d732>) 掌握這次觀測與面積單調性主張。
- [2](<https://arxiv.org/html/2509.08054v1>) 對照圖 5 兩種時間單位與捨去的波形區段。
- [4](<https://zenodo.org/records/16877102>) 依作者欄位取出各自的面積分布並重算。
- [5](<https://doi.org/10.7935/1g4j-2028>) 追溯從儀器時間序列重跑所需的上游輸入。

## 參考文獻

[1] LIGO Scientific Collaboration, Virgo Collaboration, KAGRA Collaboration. GW250114: Testing Hawking’s Area Law and the Kerr Nature of Black Holes. 2025. Physical Review Letters 135, 111403. https://doi.org/10.1103/kw5g-d732
DOI: 10.1103/kw5g-d732
查核範圍：核對出版與論文摘要的質量、訊噪比和面積定律主張。

[2] LIGO Scientific Collaboration, Virgo Collaboration, KAGRA Collaboration. GW250114: Testing Hawking’s Area Law and the Kerr Nature of Black Holes — author manuscript and supplement. 2025. 作者稿 v1，含補充分析. https://arxiv.org/html/2509.08054v1
DOI: 10.48550/arXiv.2509.08054
查核範圍：閱讀第 V 節、圖 5 與補充方法的時間截點、Kerr 假設與顯著度定義。

[3] LIGO Laboratory. Ten Years Later, LIGO is a Black-Hole Hunting Machine. 2025. LIGO Caltech 機構報導. https://www.ligo.caltech.edu/news/ligo20250910
DOI: 未提供
查核範圍：查核加州理工團隊、實驗室與兩座天文台的分工。

[4] LIGO Scientific Collaboration, Virgo Collaboration, KAGRA Collaboration. GW250114 discovery paper figure scripts. 2025. 合作組固定版 v1，CC BY 4.0. https://zenodo.org/records/16877102
DOI: 10.5281/zenodo.16877102
查核範圍：下載原始作圖包、核對 Zenodo MD5，讀取四組後驗與三份分析腳本，重算 −40 tM 的兩個結果。

[5] LIGO Scientific Collaboration, Virgo Collaboration, KAGRA Collaboration. GW250114 event strain data and data release. 2025. Gravitational Wave Open Science Center 事件資料. https://doi.org/10.7935/1g4j-2028
DOI: 10.7935/1g4j-2028
查核範圍：確認合作組引用的應變資料入口，供進一步由時間序列重作波形分析。


---

# 兩群樣本之間沒有配對，最省位移的映射還能估到多準？

Learning an optimal transport map from unpaired samples

學門：M06, M01, X01
機構：巴黎理工學院聯盟／ENSAE Paris、CREST
關係：Vincent Divol 任教 ENSAE Paris 並隸屬 CREST。IP Paris 研究入口收錄本論文，合作者 Jonathan Niles-Weed 與 Aram-Alexandre Pooladian 共同建立估計理論。巴黎理工在此指 ENSAE 所屬的 Institut Polytechnique de Paris。

狀態：已核對期刊版本、作者稿的公式及命題 2
查核：2026-12-01

## 研究問題

只見獨立來源與目標樣本，如何把經驗目標函數估得好，轉化成對整張輸運映射的誤差保證？

兩批樣本只告訴我們各自落在哪裡，沒有任何點對點對應。平方位移代價將問題化作凸勢函數的估計。這篇從半對偶目標追到映射的均方誤差，再利用仿射情形說明估計速度何時能接近參數模型。

## 前沿意義

傳統平滑函數族的收斂速率會依賴維度。研究把近似誤差與函數類複雜度放在同一分析框架，使二次勢、特定神經網路與不同光滑性假設可由相同的風險準則對讀。

## 先備理論

- 凸分析與 Legendre–Fenchel 共軛
- 平方可積機率測度與推前映射
- 經驗過程、覆蓋數與均方風險

## 形式系統

```text
S(φ)=Eₚφ(X)+E_Qφ*(Y)，T₀=∇φ₀
```

- φ*(y)=supₓ[x·y−φ(x)] 是凸共軛。推前條件 T♯P=Q 表示所有可測集合 B 都有 P(T⁻¹B)=Q(B)。
- 風險以來源分布為權重，R=E∫‖∇φ̂−∇φ₀‖²dP。外層平均針對反覆抽樣。

假設：
- 兩批樣本分別獨立來自 P、Q。存在可微凸勢使其梯度將 P 推向 Q。

只有在指定代價和正則性後，邊際分布才選定統計目標。

## 核心理論推導

### 1. 把平方代價拆成固定項與內積

```text
½‖x−y‖²=½‖x‖²+½‖y‖²−x·y
```

固定邊際後，前兩項的期望不隨匹配方式改變。故極小化平均運送代價相當於在可行匹配中極大化內積。 [1](<https://doi.org/10.1214/24-AOS2482>) [2](<https://arxiv.org/html/2212.03722>)

成立條件：P、Q 具有限二階矩。

### 2. 以凸共軛界定未配對樣本的目標

```text
x·y≤φ(x)+φ*(y)，y=∇φ(x) 時取等
```

對任一可行匹配積分，右側只依賴各自的邊際。真實勢函數在最優匹配上達到等號，得到作者稿式 (6) 的半對偶。 [2](<https://arxiv.org/html/2212.03722>)

成立條件：取適當的可微凸勢且共軛在目標支撐上可積。

### 3. 用獨立樣本取代兩個期望

```text
Ŝ(φ)=n⁻¹Σφ(Xᵢ)+n⁻¹Σφ*(Yⱼ)
```

兩個樣本平均各自估計一個積分，毋須指定哪個 X 對應哪個 Y。加常數 c 令共軛減 c，目標值相消，可固定 φ(0)=0。 [2](<https://arxiv.org/html/2212.03722>)

成立條件：採兩邊各 n 個獨立樣本，候選集合須使經驗目標有限。

### 4. 從目標值的差距取得梯度誤差

```text
S(φ)−S(φ₀) ≥ (2L)⁻¹ Eₚ‖∇φ(X)−T₀(X)‖²
```

代入 Y=T₀(X)，差距是 Fenchel 不等式的餘量。對全域 L-光滑凸勢，φ* 為 1/L-強凸，於 ∇φ(X) 展開即得此下界。此簡化推導呈現原文命題 1 背後的穩定性。 [2](<https://arxiv.org/html/2212.03722>)

成立條件：此行採強於一般定理的全域光滑凸條件；有界域或成長型 Hessian 需使用作者的局部界。

### 5. 驗算對稱正定的仿射特例

```text
φ(x)=½xᵀBx+bᵀx，T(x)=Bx+b；ΣQ=BΣP B
```

分別匹配平均和共變異。置 C=ΣP¹ᐟ²BΣP¹ᐟ²，得 C²=ΣP¹ᐟ²ΣQΣP¹ᐟ²。取正定平方根，再由 b=μQ−BμP 求平移。 [2](<https://arxiv.org/html/2212.03722>)

成立條件：對可由此仿射映射推送的分布（例如非退化高斯）。一般分布各有相同前兩矩不保證能互相推送。

### 6. 解讀估計誤差的尺度

```text
E‖T̂−T₀‖²_L²(P) ≲log(n) n⁻¹
```

作者稿命題 2 對指定位置尺度族以二次勢估計，規範化後可控制覆蓋數，平方誤差得到 n⁻¹ 乘對數因子的上界。比較前作的平滑映射率，可看出模型結構直接影響估計難度。 [2](<https://arxiv.org/html/2212.03722>) [5](<https://doi.org/10.1214/20-AOS1997>)

成立條件：依該命題，基底測度滿足 (A2) 的 Poincaré 條件，且所有一維投影的密度有界；常數與維度等條件有關。

## 證據與結果

式 (6) 的經驗半對偶可在未配對樣本上計算。在二次勢情形，解與以樣本動差代入的估計式相符。 [2](<https://arxiv.org/html/2212.03722>)

證據閱讀範圍：full-text
限制：結論針對作者的特定二次勢與模型族。任意可行映射都需另行檢查是否為最優。

命題 2 在其分布條件下給出平方 L²(P) 風險接近 n⁻¹ 的上界，差距可為對數因子。 [2](<https://arxiv.org/html/2212.03722>)

證據閱讀範圍：full-text
限制：此處是數學上界，沒有從有限個樣本測出經驗誤差斜率。

## 方法

- Brenier 勢與二次代價
- 經驗半對偶最小化
- 局部度量熵與風險界

## 未解問題

- 只固定兩邊的平均與共變異、改用多峰分布時，二次勢的矩匹配仍能做到哪一步？用多峰反例量出近似偏差。（編輯延伸提案）[2](<https://arxiv.org/html/2212.03722>)
- 將最小特徵值逐步移向零，樣本共變異的平方根反演對估計誤差有多敏感？如何分辨估計條件數與真正的維度效應？（編輯延伸提案）[2](<https://arxiv.org/html/2212.03722>) [5](<https://doi.org/10.1214/20-AOS1997>)

## 重現研究設計：二次勢的紙筆核算與數值研究設計

輸入：兩個正定共變異矩陣、兩個均值及作者稿命題 2。

1. 從二次型求共軛與梯度。
2. 解正定矩陣平方根，確認推前共變異與均值。
3. 在可同時對角化與不可同時對角化兩種情況檢查乘法順序。
4. 規劃反覆抽樣，在獨立來源樣本評估平方風險。

基線：高斯特例的解析仿射傳輸映射。

診斷：
- 驗算 BΣP B=ΣQ 及 B 對稱正定。
- 風險與均方根風險須按不同冪次比較。

交付：
- 仿射推前推導
- 不同樣本量的風險評估方案

計算資源：紙筆或具對稱矩陣分解的數值環境。
範圍：本篇提供解析推論與實驗設計，抽樣實驗尚未執行。
預期用途：可辨認目標函數誤差、映射誤差與模型近似偏差的來源。

## 本機來源材料

材料清單：sources/global-frontier/G04-004/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [3](<https://www.ensae.fr/en/faculty/6201-vincent-divol>) 辨識本文的機構與作者。
- [2](<https://arxiv.org/html/2212.03722>) 先讀第 2 節的半對偶，再以第 4 節的二次勢檢查統計目標。
- [5](<https://doi.org/10.1214/20-AOS1997>) 比較一般平滑映射與結構化位置尺度族。

## 參考文獻

[1] Vincent Divol, Jonathan Niles-Weed, Aram-Alexandre Pooladian. Optimal transport map estimation in general function spaces. 2025. 已同儕審查. https://doi.org/10.1214/24-AOS2482
DOI: 10.1214/24-AOS2482
查核範圍：期刊出版資訊與正式文章識別碼。

[2] Vincent Divol, Jonathan Niles-Weed, Aram-Alexandre Pooladian. Optimal transport map estimation in general function spaces — author manuscript. 2022. 作者稿，年份標記初版. https://arxiv.org/html/2212.03722
DOI: 10.48550/arXiv.2212.03722
查核範圍：查閱式 (5)–(7)、命題 1、2 及式 (25) 的條件、模型族與風險單位。

[3] ENSAE Paris. Vincent Divol — ENSAE Paris faculty. 頁面未標年份. 機構紀錄. https://www.ensae.fr/en/faculty/6201-vincent-divol
DOI: 未提供
查核範圍：核對作者的 ENSAE／CREST 任職及研究方向。

[4] Institut Polytechnique de Paris. Optimal transport map estimation in general function spaces — IP Paris research portal. 2025. 研究產出索引. https://researchportal.ip-paris.fr/en/publications/optimal-transport-map-estimation-in-general-function-spaces/
DOI: 未提供
查核範圍：核對三名作者、期刊卷期及 ENSAE 與 IP Paris 入口。

[5] Jan-Christian Hütter, Philippe Rigollet. Minimax estimation of smooth optimal transport maps. 2021. 已同儕審查之前作. https://doi.org/10.1214/20-AOS1997
DOI: 10.1214/20-AOS1997
查核範圍：對照平滑映射的 minimax 問題與經驗半對偶路線。


---

# 一道環形雷射如何分辨地球歲差、章動與儀器傾斜？

Observing Earth-axis precession and nutation with a ring laser

學門：E02, P03, X06
機構：慕尼黑工業大學／Wettzell 大地測量觀測站
關係：Schreiber、Hugentobler 與合作者使用 Wettzell 的 G 環形雷射。TUM 研究產出頁列出論文，公開資料由標註 TUM 的 Schreiber 與 Hugentobler 整理。
機構 ni2026-083：Schreiber、Hugentobler 與合作者使用 Wettzell 的 G 環形雷射。TUM 研究產出頁列出論文，公開資料由標註 TUM 的 Schreiber 與 Hugentobler 整理。 [1](<https://doi.org/10.1126/sciadv.adx6634>) [2](<https://portal.fis.tum.de/en/publications/gyroscope-measurements-of-the-precession-and-nutation-of-earths-a/>)
狀態：已核對模型與 399 筆觀測的殘差及公開 Allan 偏差序列
查核：2026-12-01

## 研究問題

哪些隨時間變化的拍頻可歸於地球姿態，哪些還與雷射腔面積、光程和局部傾斜混合？

地面上的單軸光學陀螺同時感受地球轉軸與鏡架朝向的變化。研究把地固與天球坐標系之間的轉換帶進光學拍頻方程，在 250 天觀測中測試歲差與章動項是否在殘差留下可辨認的訊號。

## 前沿意義

相對於慣性空間的單站觀測可以和多站空間大地測量交叉檢驗。關鍵是扣除已知的大訊號後，還要解釋日週期殘差及長期穩定性。

## 先備理論

- Sagnac 效應、縱模頻率與干涉
- 旋轉矩陣與地球姿態參數
- 頻譜與 Allan 方差

## 形式系統

```text
fS = [4A/(λP)] Ω · n̂
```

- A 為腔面積，P 為周長，λ 為波長，n̂ 為環面單位法向。S=4A/(λP) 是幾何比例因子。
- Ω 及 n̂ 必須在同一坐標系表示。頻率 fS 的單位為 Hz。

假設：
- 先使用理想環形腔的一階轉動近似，再校正實際雷射回散射、光學色散與儀器傾斜。

同一個拍頻只觀察角速度在環面法向的一個投影。

## 核心理論推導

### 1. 從反向傳播讀出旋轉投影

```text
Δt ≃ 4A (Ω·n̂)/c²，Δf ≃ 4A(Ω·n̂)/(λP)
```

反向傳播的兩束光在旋轉環內取得相反的傳播時間修正。用腔往返時間 P/c 和光頻 c/λ 將時間差轉成共振頻率差。 [1](<https://doi.org/10.1126/sciadv.adx6634>)

成立條件：旋轉速度相對光速很小；實際環形雷射的有效比例須用作者的光學修正。

### 2. 將傾斜與比例漂移分開

```text
f=SΩcosθ ⇒ δf/f ≈ δS/S + δΩ/Ω − tanθ δθ
```

對拍頻取對數微分，θ 是當地環面法向與轉軸夾角。局部傾斜可產生看似自轉的同頻變化，作者以共置傾斜儀約束。 [1](<https://doi.org/10.1126/sciadv.adx6634>)

成立條件：展開點須有非零投影，各變化只留一階。

### 3. 先變換參考架，再計算拍頻

```text
n̂_C(t)=Q(t)R(t)W(t)n̂_T，fmod(t)=S′Ω_C(t)·n̂_C(t)
```

依 IERS 由地固指向天球的慣例，極移、地球角旋轉與天極運動按序作用。不同坐標系的向量直接點乘會把周期性姿態變化帶入殘差。 [1](<https://doi.org/10.1126/sciadv.adx6634>) [4](<https://iers-conventions.obspm.fr/chapter5.php>) [3](<https://zenodo.org/records/15650985>)

成立條件：此為讀解投影的簡式。作者以 Bernese 產生方向時序，再加各儀器與定向校正；旋轉順序依使用的矩陣方向定義。

### 4. 用省略項實驗識別姿態訊號

```text
rfull=fobs−ffull；r−prec−rfull=ffull−f−prec
```

在同一批觀測上比較完整模型和拿掉歲差的模型，差中消去觀測值。圖 2c 顯示省略歲差會留下日週期和約 −100 ppb 位移；拿掉章動則得到另一組週期。 [1](<https://doi.org/10.1126/sciadv.adx6634>) [3](<https://zenodo.org/records/15650985>)

成立條件：兩次計算使用相同曆元、其他模型項及零點。這個差分反映模型貢獻而非獨立新增資料。

### 5. 區別取樣殘差與時間穩定度

```text
RMS=√mean[(fobs−fmodel)²]；σA²(τ)=½〈(ȳₖ₊₁−ȳₖ)²〉
```

前者比較同一曆元的觀測與指定模型，後者比較相鄰時間窗的平均相對角速度。兩者有不同單位和參考量，可以揭露不同類型的漂移。 [1](<https://doi.org/10.1126/sciadv.adx6634>) [3](<https://zenodo.org/records/15650985>)

成立條件：使用規則分窗時採教科書形式。本文程式從作者 Stable32 已輸出的欄選最小值，不從短樣本重新合成全時段 ADEV。

## 證據與結果

圖 1b 中，完整轉換後 250 天角速率殘差的標準差為 48 ppb。圖 3b 的短期穩定度進入數個十億分之一的區間。 [1](<https://doi.org/10.1126/sciadv.adx6634>) [2](<https://portal.fis.tum.de/en/publications/gyroscope-measurements-of-the-precession-and-nutation-of-earths-a/>)

證據閱讀範圍：full-text
限制：48 ppb 描述相對 IERS 模型的長時標殘差。Allan 偏差的低點對應另一項統計量。

作者 v2 檔案的 399 筆示例跨 49.8306 天。觀測減去強迫章動模型的 RMS 為 6.3853 µHz。另在完整 Stable32 表的中央欄取得最低值 4.5127×10⁻⁹，τ=0.088889 日。 [3](<https://zenodo.org/records/15650985>) [1](<https://doi.org/10.1126/sciadv.adx6634>)

證據閱讀範圍：full-text
限制：399 筆只含一段示例和指定模型。此核對使用作者整理後的資料，未由原始拍頻與全部儀器校正重建 48 ppb。

## 方法

- 單軸環形雷射角速率量測
- 天球／地固姿態轉換
- 完整模型與省略項殘差比較

## 未解問題

- 若潮汐與局部熱傾斜在日週期附近重疊，哪些獨立傾斜儀或氣壓量測能將兩者的振幅分開？（編輯延伸提案）[1](<https://doi.org/10.1126/sciadv.adx6634>) [4](<https://iers-conventions.obspm.fr/chapter5.php>)
- 將時間窗從數小時推到數天，能否以分段估計及相關誤差區間判定 Allan 偏差的上升來自漂移還是時段異質性？（編輯延伸提案）[1](<https://doi.org/10.1126/sciadv.adx6634>) [3](<https://zenodo.org/records/15650985>)

## 重現研究設計：核查作者公開的強迫章動觀測與穩定度輸出

輸入：兩個原始 TXT 與本站 check_ring.py 放同目錄。

1. 執行 python3 check_ring.py，先核查 MD5。
2. 逐列以第三欄減第二欄，保留 Hz，從首末曆元計算跨期。
3. 以差值平方平均開根號，乘 10⁶ 換算成 µHz。
4. 在 Stable32 表比較中央欄並讀出同列時間尺度及區間。

基線：v2 的示例序列與 Stable32 中央欄，圖 3b 的穩定度量級。

診斷：
- 確認只用實測曆元，時間軸為 MJD。
- 確認上下界含中央估計，時間尺度單位為日。

交付：
- 兩份原始純文字檔及來源雜湊
- 可離線執行的比對程式

計算資源：Python 3 標準函式庫。
範圍：已重算公開示例殘差與穩定度輸出低點。
預期用途：取得示例 RMS 與全資料穩定度表的最小中央值。

## 已執行的數值核對

使用作者 v2 資料，399 點的指定模型殘差 RMS 為 6.3853 µHz。全時段 Allan 偏差表最低中央值為 4.5127×10⁻⁹。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G04-005/check_ring.py)

## 本機來源材料

材料清單：sources/global-frontier/G04-005/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [4](<https://iers-conventions.obspm.fr/chapter5.php>) 定義兩套參考架及旋轉方向。
- [1](<https://doi.org/10.1126/sciadv.adx6634>) 對照省略歲差與省略章動後的殘差曲線。
- [3](<https://zenodo.org/records/15650985>) 以檔案的實際時間跨度檢查範例與全觀測期的差別。

## 參考文獻

[1] K. Ulrich Schreiber, Urs Hugentobler, Jan Kodet, Simon Stellmer, Thomas Klügel, Jon-Paul R. Wells. Gyroscope measurements of the precession and nutation of Earth’s axis. 2025. 已同儕審查. https://doi.org/10.1126/sciadv.adx6634
DOI: 10.1126/sciadv.adx6634
查核範圍：核對圖 1–3、比例因子、全模型 250 天殘差與省略項比較。

[2] Technical University of Munich. Gyroscope measurements of the precession and nutation of Earth’s axis — TUM research record. 2025. 校方成果目錄. https://portal.fis.tum.de/en/publications/gyroscope-measurements-of-the-precession-and-nutation-of-earths-a/
DOI: 未提供
查核範圍：核對機構、作者與摘要報告的長期量測範圍。

[3] K. Ulrich Schreiber, Urs Hugentobler. Ring Laser transformation between ICRF and ITRF including applicable data files, v2. 2025. 作者資料與 LabVIEW 程式，CC BY 4.0. https://zenodo.org/records/15650985
DOI: 10.5281/zenodo.15650985
查核範圍：核對作者說明、兩份讀取檔的 MD5、頻率欄及 Stable32 的中央和邊界欄。

[4] IERS Conventions Centre. IERS Conventions (2010), Chapter 5: Transformation between the ITRS and the GCRS. 2010. 參考系轉換標準與更新索引. https://iers-conventions.obspm.fr/chapter5.php
DOI: 未提供
查核範圍：查對地固、地球旋轉與天球極移矩陣的方向慣例。


---

# 岩漿裡只有約 1% 的奈米晶體，為什麼黏度能增加近一個數量級？

Separating suspension and melt chemistry in the viscosity of nanolite-bearing rhyolite

學門：E01, C03, P04
機構：慕尼黑大學（LMU）地球與環境科學系／化學系
關係：原文列 LMU 地球與環境科學系及化學系為參與單位。研究亦聯合智利 Universidad Católica del Maule、夏威夷大學及巴伐利亞自然科學典藏單位，LMU 保存已刊版本。
機構 ni2026-105：原文列 LMU 地球與環境科學系及化學系為參與單位。研究亦聯合智利 Universidad Católica del Maule、夏威夷大學及巴伐利亞自然科學典藏單位，LMU 保存已刊版本。 [1](<https://doi.org/10.1038/s41467-024-44850-x>) [3](<https://epub.ub.uni-muenchen.de/134033/>)
狀態：已從作者原始工作簿重算圖 4 的 875 °C 微壓入量測平均
查核：2026-12-01

## 研究問題

如何量化總黏度變化中，顆粒懸浮與熔體失鐵所能各自解釋的部分？

氧化物奈米晶體出現時，同時改變懸浮顆粒濃度與剩餘熔體成分。作者把磁性、拉曼、量熱及黏度量測放到同一個冷卻歷程中比較，再以不同鐵含量的合成熔體檢驗化學效應。

## 前沿意義

接近玻璃轉換的矽質岩漿對成分與溫度極敏感。若只用晶體含量建立流變律，會把成分演化誤歸因於黏滯懸浮作用。這也改變了估計何種應變率會跨過脆性破裂門檻的方式。

## 先備理論

- 矽酸鹽熔體與玻璃轉換
- 黏彈性鬆弛與 Maxwell 時間
- 質量分率、體積分率與對數黏度

## 形式系統

```text
Δlog₁₀ηbulk = log₁₀(ηbulk/ηresidual) + log₁₀(ηresidual/ηinitial)
```

- ηbulk 是含晶岩漿整體黏度，ηresidual 是結晶後剩餘熔體黏度，ηinitial 為初始熔體黏度。
- 各值須在同一溫度比較。表中 log η 均以 Pa·s 為單位再取常用對數。

假設：
- 量測組別與成分模型能近似各階段的材料。兩個熔體黏度係由溫度擬合外推。

對數相加等價於實際黏度比相乘，可把兩種效應放到同一個刻度比較。

## 核心理論推導

### 1. 在質量平衡中分出氧化物與殘餘液

```text
wFe,bulk=fmass wFe,crystal+(1−fmass)wFe,liquid
```

鐵進入晶體會改寫殘餘熔體的總鐵含量。表 1 正規化總 Fe₂O₃ 的整體值約 3.31 wt%，對 1.12 vol% 奈米晶體所模擬的殘餘熔體約 1.03 wt%。 [1](<https://doi.org/10.1038/s41467-024-44850-x>)

成立條件：fmass 是質量分率。將 1.12 vol% 代入質量平衡前必須先用各相密度換算；殘餘熔體數字來自模型。

### 2. 用稀懸浮極限建立力學量級

```text
ηsusp/ηliquid ≈ 1+(5/2)ϕ ≈ 1.028（ϕ=0.0112）
```

把體積分率乘上球形剛性粒子的稀懸浮內禀黏度 2.5，得到僅數個百分點的量級。這個簡化基線解釋為何需要測量剩餘液相本身。 [1](<https://doi.org/10.1038/s41467-024-44850-x>)

成立條件：編輯對照採不聚集、近球形的稀薄牛頓懸浮液。粒子形狀及相互作用會破壞此近似。

### 3. 共同溫度比較需要外推

```text
log₁₀η(T)=A+B/(T−C)
```

不同冷卻歷程使玻璃轉換溫度不同。作者以非 Arrhenius 的 VFT 曲線將量熱得到的熔體黏度移到 875 °C，結晶前後分別預測 8.15 與 8.99 個對數單位。 [1](<https://doi.org/10.1038/s41467-024-44850-x>) [4](<https://doi.org/10.1016/j.epsl.2008.03.038>)

成立條件：T、C 必須採相同溫標。VFT 擬合外推比在實測溫度內插入更多參數不確定度。

### 4. 從圖 4 的原始工作表還原整體黏度

```text
(9.07+9.16)/2=9.115 → 9.12
```

在 875 °C 微壓入列，只取有效的受控緩冷樣本。中間三列標為量測錯誤，快淬樣本有不同熱歷程。取兩個對數讀值算術平均，四捨五入後重現正文。 [1](<https://doi.org/10.1038/s41467-024-44850-x>) [2](<https://doi.org/10.6084/m9.figshare.24949119.v1>)

成立條件：兩個讀值的單位均為 log₁₀(Pa·s)。這是幾何平均黏度的對數。

### 5. 化學效應與懸浮差額落在不同尺度

```text
9.115−8.99=0.125；8.99−8.15=0.84；10^(9.115−8.15)=9.226
```

結晶後液相相對初始液相增加約 0.84 log 單位，整體量測相對結晶後液相僅高約 0.13。相減使用未四捨五入的整體平均。 [1](<https://doi.org/10.1038/s41467-024-44850-x>) [2](<https://doi.org/10.6084/m9.figshare.24949119.v1>)

成立條件：0.13 是特定樣本與擬合下歸給懸浮效應的最大差額。原文微壓入讀數的不確定度約 ±0.1 log 單位。

### 6. 把流變差異傳至破裂條件

```text
τM=η/G∞，應變率臨界值 ε̇c=κG∞/η
```

若黏度增為原來的約九倍，達到同一鬆弛時間／形變時間比值所需的應變率約降為九分之一。原文圖 5 採 κ=0.01、G∞=10 GPa 演示條件移動。 [1](<https://doi.org/10.1038/s41467-024-44850-x>)

成立條件：門檻是模型，岩漿中的氣泡、揮發物與真實應力歷程需另行約束。

## 證據與結果

作者資料表重算出 875 °C 的受控緩冷樣本 log₁₀η 平均 9.115，按正文位數為 9.12。與原文初始熔體擬合值的比為 9.226。 [1](<https://doi.org/10.1038/s41467-024-44850-x>) [2](<https://doi.org/10.6084/m9.figshare.24949119.v1>)

證據閱讀範圍：full-text
限制：本站重算兩筆微壓入量測的平均；8.15 及 8.99 直接取自作者 VFT 外推，並未重新擬合。

圖 3 結合顯微及磁學方法估得，微壓入分析後緩冷樣本的結晶度約 1.12 vol%，原先快淬樣本約 0.61 vol%。溫度相同時，成分改變可解釋黏度增加的主要部分。 [1](<https://doi.org/10.1038/s41467-024-44850-x>)

證據閱讀範圍：full-text
限制：結論限於這批流紋岩與熱歷程；成分、晶體形狀和結晶速度在其他火山系統可顯著不同。

## 方法

- 差示掃描量熱與磁滯、拉曼檢定
- 熱歷程控制與微壓入黏度測量
- 共同溫度的熔體／整體黏度對照

## 未解問題

- 在相同總鐵含量與溫度下，氧逸度改變鐵價態後，哪一組獨立光譜能協助辨認黏度變化來自成分還是鍵結結構？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-024-44850-x>) [4](<https://doi.org/10.1016/j.epsl.2008.03.038>)
- 若把 VFT 外推不確定度及兩次微壓入量測誤差共同傳播，純顆粒效應 0.13 log 單位的可解析範圍是多少？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-024-44850-x>) [2](<https://doi.org/10.6084/m9.figshare.24949119.v1>)

## 重現研究設計：重算圖 4A 的受控冷卻樣本平均值

輸入：source-data.xlsx 與 check_viscosity.py 置同一目錄，需 openpyxl。

1. 安裝 openpyxl 並執行 python3 check_viscosity.py。
2. 核對來源 MD5 及 Fig. 4 Viscosity MP 的欄名。
3. 在 875 °C 受控冷卻組讀取兩筆數值，逐一對照其餘錯誤列。
4. 先在對數尺度平均，再用正文的兩個獨立液相外推值計算差額。

基線：正文的 9.12±0.1 與結晶後熔體擬合值 8.99。

診斷：
- 排除原資料明列 measurement error 的列。
- 確認快淬樣本與合成樣本沒有進入緩冷組平均。

交付：
- 未修改的來源工作簿
- 可離線執行的微壓入平均值程式

計算資源：Python 3 與 openpyxl。
範圍：已重算微壓入組的平均值及由正文外推值換算的比值。
預期用途：兩個原始讀值重建出 9.12，並呈現兩種熔體基準的差額。

## 已執行的數值核對

由作者 875 °C 的兩筆有效緩冷樣本讀值重算 log₁₀η=9.115，取兩位小數得 9.12。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G04-006/check_viscosity.py)

## 本機來源材料

材料清單：sources/global-frontier/G04-006/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-024-44850-x>) 先分辨量測的 bulk 黏度與擬合的液相黏度。
- [2](<https://doi.org/10.6084/m9.figshare.24949119.v1>) 以原始欄名辨認有效測量及錯誤列。
- [4](<https://doi.org/10.1016/j.epsl.2008.03.038>) 檢查組成預測模型在這個樣本的適用程度。

## 參考文獻

[1] Francisco Cáceres, Kai-Uwe Hess, Michael Eitel, Markus Döblinger, Kelly N. McCartney, Mathieu Colombier, Stuart A. Gilder, Bettina Scheu, Melanie Kaliwoda, Donald B. Dingwell. Oxide nanolitisation-induced melt iron extraction causes viscosity jumps and enhanced explosivity in silicic magma. 2024. 已同儕審查. https://doi.org/10.1038/s41467-024-44850-x
DOI: 10.1038/s41467-024-44850-x
查核範圍：核對表 1、圖 3–5、875 °C 比較、流變外推及碎裂判據。

[2] Francisco Cáceres 等. Source Data for the oxide nanolitisation viscosity study (v1). 2024. 作者原始數據，CC BY 4.0. https://doi.org/10.6084/m9.figshare.24949119.v1
DOI: 10.6084/m9.figshare.24949119.v1
查核範圍：下載並核對檔案 43925244 的 MD5，查讀圖 4 微壓入、同軸圓筒及量熱衍生黏度工作表。

[3] LMU München. LMU Open Access repository — oxide nanolitisation and viscosity. 2024. 機構典藏. https://epub.ub.uni-muenchen.de/134033/
DOI: 未提供
查核範圍：對照正式出版紀錄與 LMU 地球與環境科學、化學單位。

[4] Daniele Giordano, J. K. Russell, D. B. Dingwell. Viscosity of magmatic liquids: A model. 2008. 已同儕審查之模型論文. https://doi.org/10.1016/j.epsl.2008.03.038
DOI: 10.1016/j.epsl.2008.03.038
查核範圍：作為圖 4 中基於組成預測熔體黏度的比較方法，與本次 DSC 曲線外推分開閱讀。


---

# 一座地震站如何推估整個火星每年形成多少新隕石坑？

From a single-station marsquake catalogue to a global impact rate

學門：E06, E02, M06
機構：蘇黎世聯邦理工學院（ETH Zürich）／InSight 合作團隊
關係：共同第一作者 Géraldine Zenhäusern 和多位作者隸屬 ETH Zürich 地球物理研究所或瑞士地震局，Natalia Wójcicka 任職 Imperial College London。分析使用 NASA InSight 的 SEIS 地震儀與軌道影像確認的小型撞擊。
機構 ni2026-022：共同第一作者 Géraldine Zenhäusern 和多位作者隸屬 ETH Zürich 地球物理研究所或瑞士地震局，Natalia Wójcicka 任職 Imperial College London。分析使用 NASA InSight 的 SEIS 地震儀與軌道影像確認的小型撞擊。 [1](<https://doi.org/10.1038/s41550-024-02301-z>) [2](<https://space.ethz.ch/new-class-of-mars-quakes-reveals-daily-meteorite-strikes/>)
狀態：已重算表 1 的兩種方法、兩個坑徑門檻之全球中心值
查核：2026-12-01

## 研究問題

哪些假設讓區域性地震紀錄支持全球撞擊率？若很高頻事件中有構造地震，哪個推論會最先受影響？

一個站點在安靜時能聽到較遠的撞擊，噪音較大時只能看到附近的大事件。將很高頻的震動事件當成撞擊候選後，必須將震級換成坑徑，再為每段直徑範圍估算實際搜尋過多大面積、多久。

## 前沿意義

軌道影像發現新坑的能力受地表亮度和重複拍攝影響。地震方法有不同的選擇偏差，兩者的差異可用來檢查小坑形成率及地表定年所需的通量模型。

## 先備理論

- 地震矩與矩震級
- 累積冪律與計數抽樣
- 地震波衰減、噪音與偵測距離

## 形式系統

```text
Nglobal(≥D)=4πR² k(D/1 m)^(−bᵢ)
```

- R 取火星平均半徑，單位 km。k 為每 km²、每年的累積通量尺度。
- D 為有效坑徑，bᵢ 控制坑徑門檻提高時累積數量下降的速率。

假設：
- 適用於原文研究的小坑範圍與背景模型。震動候選分類及空間、時間選擇效應的校正會影響 k 與 bᵢ。

整體年率是校正後的面通量乘以行星面積。

## 核心理論推導

### 1. 由少數已知撞擊建立尺寸轉換

```text
M₀=(8.1±3.0)×10⁸ (D/1 m)^3.3 N·m
```

以六個小型已確認撞擊校準振幅尺度，指數 3.3 取不同地面材質預測的中間值，再由地震矩反推坑徑。 [1](<https://doi.org/10.1038/s41550-024-02301-z>)

成立條件：六個小撞擊的傳播路徑、地層與撞擊效率若不具代表性，外推會帶有共同系統誤差。

### 2. 將震級斜率傳給坑徑斜率

```text
Mᵥ=(2/3)log₁₀ M₀+常數；N(≥Mᵥ)∝10^(−bₛMᵥ) ⇒ bᵢ=(2/3)·3.3·bₛ
```

把 M₀∝D³·³ 代入震級與 Gutenberg–Richter 關係，常數進截距，斜率乘上 2.2。第一條路徑由地震事件的整體分布推得坑徑分布。 [1](<https://doi.org/10.1038/s41550-024-02301-z>)

成立條件：符號 Mᵥ 在此表示矩震級 M_W。冪律僅在選定範圍近似有效。

### 3. 從振幅閾值推導可見距離

```text
vpeak∝D^3.3 x^(−1.56) ⇒ xmax∝D^(3.3/1.56)
```

固定背景噪音閾值，較大的坑可在更遠的地方留下可見訊號。若沒有此修正，把觀測到的大小坑直接相除，就會低估較小的坑。 [1](<https://doi.org/10.1038/s41550-024-02301-z>)

成立條件：原文式 (7)–(9) 以特定頻帶、距離定標與傳播模型校準；不宜向全球所有區域無限外推。

### 4. 逐組估算有效暴露面積與時間

```text
ATFⱼ=∫dt ∫dA pdet(Dⱼ,x,t)，Fⱼ ≈ nⱼ/ATFⱼ
```

第二條路徑先把每個震動換成估計坑徑，再對各個直徑箱計數。將噪音與距離的可見範圍整合成 km²·年，以 nⱼ 除之才是單位面積年率。 [1](<https://doi.org/10.1038/s41550-024-02301-z>) [3](<https://doi.org/10.12686/a18>)

成立條件：此積分是讀解 ATF 的通式。原文使用衰減曲線、任務期間噪音統計與區域上限，細節列於 Methods 與補充表。

### 5. 由單位面積擬合還原全球年率

```text
R=3389.50 km；N₈=4πR²k·8^(−bᵢ)
```

以表 1 的坑計數法 k=3.9×10⁻⁴、bᵢ=2.55 得 280.33 次／年。地震法取 3.7×10⁻⁴、2.40 得 363.30，原表分別報 280 與 362。 [1](<https://doi.org/10.1038/s41550-024-02301-z>) [4](<https://ssd.jpl.nasa.gov/planets/phys_par.html>)

成立條件：k 和斜率均使用作者已取整的中央估計。實際坑徑以公尺除以 1 m，使用平均半徑而非赤道半徑。

### 6. 區分歸一化與斜率的不確定度

```text
δ ln N ≈ δk/k − ln(D/1 m) δbᵢ + 2δR/R
```

較大門檻時，斜率的不確定度被對數坑徑放大。同一批事件同時決定 k 與 bᵢ，若需區間應保留二者的共變異。 [1](<https://doi.org/10.1038/s41550-024-02301-z>) [4](<https://ssd.jpl.nasa.gov/planets/phys_par.html>)

成立條件：一階局部近似，沒有從已取整的獨立邊際誤差重建表 1 的聯合分布。

## 證據與結果

表 1 的地震法與坑計數法分別報告每年 362±170、280±99 個直徑至少 8 m 的新坑。兩條方法使用不同估計步驟，但都依賴候選高頻事件的解釋。 [1](<https://doi.org/10.1038/s41550-024-02301-z>)

證據閱讀範圍：full-text
限制：若部分候選高頻事件與撞擊無關，歸給撞擊的總率可偏高；兩個方法結果不宜視為兩個獨立樣本。

用表列 k、bᵢ 及 JPL 平均半徑重算，在 8 m 得 363.301、280.328，在 100 m 得 0.84661、0.44725 次／年。四個中心值與表列值的相對差皆小於 0.8%。 [1](<https://doi.org/10.1038/s41550-024-02301-z>) [4](<https://ssd.jpl.nasa.gov/planets/phys_par.html>)

證據閱讀範圍：full-text
限制：這是以出版精度重做尺度換算。未從地震波形重新判定震源、重新擬合斜率或重算不確定度。

## 方法

- 高頻波形分類與撞擊校準
- 依坑徑分組的面積時間校正
- 頻度–震級擬合與全球面積換算

## 未解問題

- 造成很高頻事件延長尾波的傳播機制，是否取決於能困住地震波的區域性地殼分層？若是，如何約束觀測區域以外的有效面積？（來源提出）[1](<https://doi.org/10.1038/s41550-024-02301-z>)
- 僅取有前後影像識別的撞擊當校準資料，以時間分層的交叉驗證檢查偵測率，能將候選污染與季節噪音的影響分開多少？（編輯延伸提案）[1](<https://doi.org/10.1038/s41550-024-02301-z>) [3](<https://doi.org/10.12686/a18>) [2](<https://space.ethz.ch/new-class-of-mars-quakes-reveals-daily-meteorite-strikes/>)

## 重現研究設計：從表 1 的公布係數核對兩個坑徑門檻

輸入：check_flux.py 內含表 1 的兩組中央係數、原值及 JPL 參考半徑。

1. 執行 python3 check_flux.py。
2. 用平均半徑換算整個火星的表面積。
3. 對兩組 k 與 bᵢ 分別代入 8 m、100 m。
4. 保留計算精度至最後一位，比對原表中心值與相對差。

基線：原表依序列出 362、0.84、280、0.45 次／年。

診斷：
- 單位為 km² 乘 km⁻²·年⁻¹。
- 2% 為捕捉已公布係數的取整誤差所設檢核，實際最大相對差為 0.79%。

交付：
- 四組原文與核算的並列表
- 含輸入常數與來源說明的 Python 程式

計算資源：Python 3 標準函式庫。
範圍：已實跑中央值換算。目錄篩選、波形校準與原始參數推論待獨立重作。
預期用途：讀者可量化有限印刷精度引入的差異，再檢查不同直徑下的斜率敏感度。

## 已執行的數值核對

從表 1 的冪律係數重算 8 m 與 100 m 門檻的四個全球年率。與論文中央值的最大相對差為 0.79%。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G04-007/check_flux.py)

## 本機來源材料

材料清單：sources/global-frontier/G04-007/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://space.ethz.ch/new-class-of-mars-quakes-reveals-daily-meteorite-strikes/>) 確認單站觀測與影像兩種證據的關係。
- [1](<https://doi.org/10.1038/s41550-024-02301-z>) 先讀圖 3 的校準，再逐列對照表 1。
- [3](<https://doi.org/10.12686/a18>) 追溯原作者選用的地震事件資料版本。
- [4](<https://ssd.jpl.nasa.gov/planets/phys_par.html>) 確認面積換算所使用的半徑。

## 參考文獻

[1] Géraldine Zenhäusern, Natalia Wójcicka, Simon C. Stähler, Gareth S. Collins, Ingrid J. Daubar, Martin Knapmeyer, Savas Ceylan, John F. Clinton, Domenico Giardini. An estimate of the impact rate on Mars from statistics of very-high-frequency marsquakes. 2024. 已同儕審查. https://doi.org/10.1038/s41550-024-02301-z
DOI: 10.1038/s41550-024-02301-z
查核範圍：核對方程 (1)–(3)、(7)–(9)、圖 3–4、表 1、ATF 與區域性尾波限制。

[2] ETH Zürich Space. New class of Mars quakes reveals daily meteorite strikes. 2024. 校方研究紀錄. https://space.ethz.ch/new-class-of-mars-quakes-reveals-daily-meteorite-strikes/
DOI: 未提供
查核範圍：核對 ETH、Imperial 參與者與 InSight 任務脈絡。

[3] InSight Marsquake Service. Mars Seismic Catalogue, InSight Mission, V12. 2022. 作者指定的事件目錄版本. https://doi.org/10.12686/a18
DOI: 10.12686/a18
查核範圍：依原文 Data Availability 定位 V12。提供獨立重建事件篩選的起點，本站核查使用表 1。

[4] NASA Jet Propulsion Laboratory, Solar System Dynamics. Planetary Physical Parameters — Mars volumetric mean radius. 頁面未標年份. 行星物理參考表. https://ssd.jpl.nasa.gov/planets/phys_par.html
DOI: 未提供
查核範圍：取 Mars 的 volumetric mean radius 3389.50 km 供球面面積換算。使用欄位區別赤道半徑 3396.19 km。


---

# 五千天的水槽訊號，能辨認來自歷代超新星的反微中子嗎？

A joint spectral search for the diffuse supernova neutrino background

學門：P08, E05, M06
機構：The University of Tokyo (UTokyo)
關係：超級神岡合作組的署名包含東京大學宇宙線研究所神岡觀測所。東京大學與合作組先於 2026 年 6 月介紹初步結果，10 月預印本給出六期完整曝光與擬合方法。
機構 ni2026-016：超級神岡合作組的署名包含東京大學宇宙線研究所神岡觀測所。東京大學與合作組先於 2026 年 6 月介紹初步結果，10 月預印本給出六期完整曝光與擬合方法。 [1](<https://arxiv.org/html/2610.35619v1>) [2](<https://www.icrr.u-tokyo.ac.jp/en/news/18046/>)
狀態：已執行論文指定數值核對
查核：2026-12-01

## 研究問題

哪些觀測量能把反貝塔衰變從大氣微中子與偶然符合中分離？同一組事件為何對計數和能譜分析提供不同的統計力度？

歷代核心塌縮超新星形成一個微弱的全天反微中子背景。水中反貝塔衰變留下正子與延遲中子兩個訊號；不同操作期能否標出中子的效率不同。導讀以六期資料的共同訊號強度為線索，追蹤能譜、偵測效率與背景側帶如何一起決定顯著度。

## 前沿意義

將純水和摻釓期接合，要同時估計共享的大氣背景誤差與每期的標記效率。最新資料在指定能譜下對背景假設給出 2.6σ 張力，全球超新星率與平均能譜的退化仍限制物理解讀。

## 先備理論

- 宇宙紅移與單位體積核心塌縮率
- 反貝塔衰變、契忍可夫光與中子俘獲
- 非分箱延伸概似與干擾參數

## 形式系統

```text
λⱼ(x)=Tⱼ[μsⱼ(x)+Σₖ βⱼₖbⱼₖ(x)]
```

- j 是操作期或事件子樣本，x 包含重建能量、角區間與中子標記。T 是活時間；s、b 是含效率的微分率。
- μ 為各期共用的訊號強度，β 為各背景強度的縮放。

假設：
- 將每個事件按唯一選樣區間歸類；訊號能譜形狀取一個指定超新星模型。

只有同時正確描述訊號區與控制區的組合，才可能由能量分布約束共同通量。

## 核心理論推導

### 1. 對宇宙塌縮率做紅移積分

```text
dΦ/dE = c ∫ [Rcc(z)/H(z)] (dN/dE′)|E′=(1+z)E dz
```

以共動體積率 Rcc 計算到達頻率時有 1/(1+z) 的時間伸長，發射能量寬度 dE′=(1+z)dE 則補回。塌縮率和每次發射譜同時影響結果。 [4](<https://doi.org/10.1103/PhysRevD.79.083013>) [1](<https://arxiv.org/html/2610.35619v1>)

成立條件：Rcc 按源端時間定義，發射譜採已計入味轉換的有效譜。

### 2. 把天體通量轉成可觀測譜

```text
dNⱼ/dx = Np Tⱼ ∫ dE Φ′(E) σIBD(E) εⱼ(E) Rⱼ(x|E)
```

反應 ν̄ₑ+p→e⁺+n 生成提示光與延遲俘獲訊號。若 x 指正子重建動能，Eν 約為 Erec+1.8 MeV；動能門檻及能量解析度決定可見範圍。 [1](<https://arxiv.org/html/2610.35619v1>) [3](<https://arxiv.org/abs/2511.02222>)

成立條件：忽略小的核子反沖才有簡單的能量平移。回應核及效率應按操作期處理。

### 3. 預測偶然符合的尺度行為

```text
Pacc=1−exp(−rΔt) ≃ rΔt
```

若偶然背景是平穩泊松過程，提示訊號後開窗越久，誤配機率越大。摻釓增加俘獲訊號能量並縮短捕獲時間，改變真、假符合可分性。 [1](<https://arxiv.org/html/2610.35619v1>) [2](<https://www.icrr.u-tokyo.ac.jp/en/news/18046/>)

成立條件：此式是估算，不替代合作組依各期建立的偶然符合樣本；誤觸發也受辨識閾值影響。

### 4. 從事件強度寫出聯合概似

```text
log L = Σⱼ[−∫λⱼ(x)dx+Σᵢ log λⱼ(xᵢ)] − ½ηᵀV⁻¹η
```

負積分約束總事件數，對數項保留每個事件在能譜與分類中的識別力。共享的大氣及散裂背景參數跨期傳遞資訊，各期偶然符合另有干擾參數。 [1](<https://arxiv.org/html/2610.35619v1>)

成立條件：末項示意高斯約束，實際包含正規化、分類遷移與譜形誤差。

### 5. 比較零通量與可變通量

```text
q₀=−2 log[L(0,η̂₀)/L(μ̂,η̂)]；p=½ erfc(Z/√2)
```

分別在兩個假設下重新最佳化干擾參數。作者用剖面概似得 Z=2.6；單側常態尾積分給 0.00466119。由擬合通量除以對稱誤差，無法取代零點附近的概似曲線。 [1](<https://arxiv.org/html/2610.35619v1>)

成立條件：p 換算使用作者提供的 Z。本站未使用事件清單重做顯著度推斷。

## 證據與結果

2026 年 10 月的預印本在 Eν>13.3 MeV、Horiuchi 等人 6 MeV 譜形下得到通量 3.6（+1.6、−1.5）cm⁻²s⁻¹，對零通量假設為 2.6σ。 [1](<https://arxiv.org/html/2610.35619v1>) [4](<https://doi.org/10.1103/PhysRevD.79.083013>)

證據閱讀範圍：full-text
限制：這是單側指標。只用摻釓期或純水期時，文中分別報告 2.2σ 與 1.4σ。不同模型下數值可變。

六期活時間相加得 3349.3 日純水與 1653.7 日摻釓，合計 5003.0 日。將 Z 轉成單側信賴水準得 99.5339%，吻合文中所列 99.5%。 [1](<https://arxiv.org/html/2610.35619v1>) [2](<https://www.icrr.u-tokyo.ac.jp/en/news/18046/>)

證據閱讀範圍：full-text
限制：核對涵蓋曝露帳與已報告顯著度的表示法；事件篩選、背景模擬與非分箱擬合仍需事件資料。

## 方法

- 正子與中子符合選樣
- 多區間非分箱延伸概似
- 跨操作期共享干擾參數
- 源能譜與探測器回應摺積

## 未解問題

- 若將 Horiuchi 譜形的固定平均能量一併估計，哪些能量區間能區分塌縮率與能譜改變？（編輯延伸提案）[1](<https://arxiv.org/html/2610.35619v1>) [4](<https://doi.org/10.1103/PhysRevD.79.083013>)
- 能否用純水和摻釓期的控制區單獨預測對方時期的背景譜，檢驗跨期共用的大氣模型？（編輯延伸提案）[1](<https://arxiv.org/html/2610.35619v1>) [3](<https://arxiv.org/abs/2511.02222>)

## 重現研究設計：重算六期活時間及單側尾積分

輸入：預印本 Detector 段落的六期日數、結果段落的 Z，以及 check_exposure.py。

1. 按水質狀態將 IV、V 與其餘四期分組。
2. 執行 python3 check_exposure.py，檢查總和與文中精度。
3. 從已報告的 Z 取單側常態補累積機率。
4. 比對背景專屬計數檢驗與完整能譜分析的定義。

基線：5003.0 日與 99.5%（單側）。

診斷：
- 操作期 VII.5 及 VIII 必須計入。
- 切換成雙側機率會多出一倍。

交付：
- 純水、摻釓分組與總日數。
- 單側 p 與百分比形式。

計算資源：Python 3 標準函式庫。
範圍：已核對曝光量與顯著度換算。合作組的非分箱擬合仍待事件級資料與完整似然。
預期用途：可解釋六月速報的約數與十月完整分析，以及何者能由公開輸入直接驗算。

## 已執行的數值核對

六期共 5003.0 日；2.6σ 對應單側 p=0.00466119，信賴水準 99.5339%。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G04-008/check_exposure.py)

## 本機來源材料

材料清單：sources/global-frontier/G04-008/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [4](<https://doi.org/10.1103/PhysRevD.79.083013>) 先讀塌縮率到通量的映射。
- [3](<https://arxiv.org/abs/2511.02222>) 找出摻釓子樣本的門檻與背景。
- [1](<https://arxiv.org/html/2610.35619v1>) 檢查六期聯合的共享參數及剖面概似。

## 參考文獻

[1] K. Abe 等，Super-Kamiokande Collaboration. Indication of Electron Antineutrinos from the Diffuse Supernova Neutrino Background. 2026. 預印本 v1. https://arxiv.org/html/2610.35619v1
DOI: 10.48550/arXiv.2610.35619
查核範圍：核對偵測器六期、表 3、圖 2 與結果段落。

[2] Institute for Cosmic Ray Research, University of Tokyo, Super-Kamiokande Collaboration. Super-Kamiokande Reports the First Indication of the Diffuse Supernova Neutrino Background. 2026. 機構公告. https://www.icrr.u-tokyo.ac.jp/en/news/18046/
DOI: 未提供
查核範圍：核對合作組、先行速報與摻釓偵測說明。

[3] Super-Kamiokande Collaboration. Search for Diffuse Supernova Neutrino Background with 956.2 Days of Super-Kamiokande Gadolinium Dataset. 2026. 已刊論文的作者稿. https://arxiv.org/abs/2511.02222
DOI: 10.3847/1538-4357/ae6c20
查核範圍：前一階段的摻釓資料與能量範圍。

[4] Shunsaku Horiuchi, John F. Beacom, Eli Dwek. Diffuse supernova neutrino background is detectable in Super-Kamiokande. 2009. 同儕審查期刊論文. https://doi.org/10.1103/PhysRevD.79.083013
DOI: 10.1103/PhysRevD.79.083013
查核範圍：核對作者以核心塌縮率與發射譜預測 DSNB 的研究。


---

# 晶體仍是單晶，分子的左右手性如何在加熱時重新排列？

Tracking spontaneous chiral symmetry breaking in a single crystal

學門：C03, C04, P07
機構：The University of Osaka (UOsaka)
關係：共同第一作者 Ryusei Oketani、Musashi Okada 與通訊作者 Ichiro Hisaki 署名大阪大學基礎工學研究科。結構鑑定與偏振光學量測是跨組合作成果。
機構 ni2026-094：共同第一作者 Ryusei Oketani、Musashi Okada 與通訊作者 Ichiro Hisaki 署名大阪大學基礎工學研究科。結構鑑定與偏振光學量測是跨組合作成果。 [1](<https://doi.org/10.1039/D5SC02623G>) [2](<https://resou.osaka-u.ac.jp/en/research/2025/20250819_1>)
狀態：已執行論文指定數值核對
查核：2026-12-01

## 研究問題

空間群、熱訊號與圓偏振發光分別測到什麼？哪一項證據能連起熱驅動的分子重排與晶體手性？

同一分子可形成含兩種手性的晶型 II，也可形成單一手性的晶型 I。作者將熱量測與繞射、單晶轉換和光譜對照，追蹤手性從分子構形變成整顆晶體可讀的訊號。讀者可以直接從作者公開的光譜與熱流曲線，檢查不同「相變溫度」讀值。

## 前沿意義

單一晶體的轉換保留了起始晶面與產物方位之間的關係，使研究者能比較手性反轉、成核方向與轉換前緣。晶體的選向與成核歷史仍可能共同影響結果。

## 先備理論

- 空間群、滑移面與手性晶體
- 多晶型與單晶繞射
- 差示掃描量熱和圓偏振發光

## 形式系統

```text
g_lum = 2(I_L−I_R)/(I_L+I_R)
```

- I_L、I_R 是相同波長下左右圓偏振發光的強度。
- 以 η=(N_R−N_S)/(N_R+N_S) 描述一個取樣體積的手性組成；η 與 g_lum 是不同量。

假設：
- 兩個偏振通道的光學增益需有校準，樣品的線性各向異性需另作控制。

晶體手性允許非零 g_lum，其大小還依賴躍遷與測量方向。空間群或熱流訊號個別都不能直接決定 g_lum。

## 核心理論推導

### 1. 從空間群制約手性

```text
η ⟶ −η（反射或滑移）；等量配對時 η=0
```

晶型 II 的 Pna2₁ 具有反轉局部手性的滑移對稱，使 R 與 S 位置成對。晶型 I 的 P2₁ 只含保向操作，結合作者的單晶結構精修可辨認其單一手性排列。 [1](<https://doi.org/10.1039/D5SC02623G>) [4](<https://doi.org/10.26434/chemrxiv-2025-2cb9k>)

成立條件：僅由 P2₁ 群名不能推明每個樣品皆為單一手性；需要實際佔位與分子構形。

### 2. 從晶胞與構形找重排座標

```text
Δθ = 149.58°−135.57°=14.01°
```

比較兩種晶型的吩噻嗪骨架彎折角，辨認轉換所需的構形柔性。作者也觀察到取向重新排列，單一彎折角只能作為投影座標。 [1](<https://doi.org/10.1039/D5SC02623G>) [4](<https://doi.org/10.26434/chemrxiv-2025-2cb9k>)

成立條件：兩角均取作者報告的晶體結構，角差無法直接給出自由能障。

### 3. 將熱掃描轉為相變焓

```text
ΔH = [1/(nβ)]∫(P(T)−P₀(T))dT
```

掃描速率 β=dT/dt，把扣除基線的功率對溫度積分，再除以莫耳數。比較晶型 II 首、次升溫可定位僅首掃出現的轉換。峰頂、切線外推起始溫度和結構開始轉換可有不同值。 [1](<https://doi.org/10.1039/D5SC02623G>) [3](<https://doi.org/10.6084/m9.figshare.28746668.v1>)

成立條件：要重算莫耳焓需知道樣品質量及採用基線。本文只重算未扣基線的熱流極小位置。

### 4. 為兩種手性建立最小對稱模型

```text
F(η)=aη²/2+bη⁴/4−hη；∂F/∂η=aη+bη³−h
```

對互為鏡像且外場為零的兩種狀態，最低階自由能須為偶函數，a<0 且 b>0 時有兩個對稱極小。種晶可在接觸處偏好一個成核方向。 [1](<https://doi.org/10.1039/D5SC02623G>) [2](<https://resou.osaka-u.ac.jp/en/research/2025/20250819_1>)

成立條件：此為導讀的對稱性模型。晶型轉換含晶格與分子重排，此模型沒有擬合實際轉換溫度或相變階數。

### 5. 把左右發光差換成可比較的無因次量

```text
I_L/I_R=(2+g_lum)/(2−g_lum)
```

由不對稱因子定義反解通道比。g_lum 約 10⁻³ 時，亮度差只有平均強度的千分之一量級；原文另測線性二色性以檢查假訊號。資料表提供已處理的 g_lum 與 ΔI。 [1](<https://doi.org/10.1039/D5SC02623G>) [3](<https://doi.org/10.6084/m9.figshare.28746668.v1>)

成立條件：標為 R/S 的列是兩種樣品手性。未校準的兩支儀器輸出不能直接帶入公式。

## 證據與結果

圖 S7 工作表在 500 nm 的晶型 I R、S 樣品分別為 +0.000891168 和 −0.000538323。R 列取二位有效數得 8.9×10⁻⁴，符合論文數值。轉換後兩列為 +0.000204797、−0.000194342。 [1](<https://doi.org/10.1039/D5SC02623G>) [3](<https://doi.org/10.6084/m9.figshare.28746668.v1>)

證據閱讀範圍：full-text
限制：數值取自作者處理後的 g_lum 光譜，兩種手性符號相反而絕對值有差。未由儀器的兩通道原始光子數重建。

圖 3a 晶型 II 首次升溫 145–175 °C 區間的原始取樣點中，熱流極小位於 162.138 °C；正文將這個吸熱特徵標為 159 °C，相差 3.138 °C。 [1](<https://doi.org/10.1039/D5SC02623G>) [3](<https://doi.org/10.6084/m9.figshare.28746668.v1>)

證據閱讀範圍：full-text
限制：該區間是本站為此核對固定的搜尋窗，正文未在所查段落明定 159 °C 的取點算法。這個差異不足以據此推翻相變鑑定。

## 方法

- 單晶與變溫粉末繞射
- 首掃與複掃量熱曲線比較
- 圓二色性及圓偏振發光
- 定波長擷取與區間極值搜尋

## 未解問題

- 若逐顆晶體記錄缺陷與轉換前緣的位置，能否以成核率解釋不同晶體過熱程度及種晶接觸處的選向？（編輯延伸提案）[1](<https://doi.org/10.1039/D5SC02623G>) [4](<https://doi.org/10.26434/chemrxiv-2025-2cb9k>)
- 相同晶體多個方向的 g_lum 和偏振背景改變多少？角度平均能否分離晶域比例和儀器各向異性的貢獻？（編輯延伸提案）[1](<https://doi.org/10.1039/D5SC02623G>) [3](<https://doi.org/10.6084/m9.figshare.28746668.v1>)

## 重現研究設計：核對光譜的 500 nm 讀值與首掃熱流極小

輸入：Figshare v1 的 Figure3a_DSC.xlsx、FigureS7_CPLproperties.xlsx 與 check_spectra.py，置於同一目錄。

1. 安裝 openpyxl，執行 python3 check_spectra.py。
2. 核對原檔 SHA-256，依完整欄名配對各波長與 g 值。
3. 四個樣品各取唯一 500 nm 的取樣點，檢查 R 晶對正文數字的有效位數。
4. 在首掃 145–175 °C 視窗取最低熱流點，再與正文標值分別列出。

基線：原文 g_lum=8.9×10⁻⁴（500 nm），正文轉換熱特徵標為 159 °C。

診斷：
- 分開 R/S 樣品與 afterST 處理標籤。
- 將極小點、基線切線與焓積分三種讀取規則分開。

交付：
- 四列 g_lum 及極小溫度。
- 兩份原始工作表、授權及雜湊。

計算資源：Python 3、openpyxl，已離線執行。
範圍：核對作者公開曲線，尚未重建單晶繞射精修、量熱基線或光譜校準。
預期用途：能指出哪個實際資料系列重現 8.9×10⁻⁴，以及熱相變讀值對定義的敏感性。

## 已執行的數值核對

核對 500 nm 的四條 g_lum 曲線。R 晶為 8.91168×10⁻⁴；晶型 II 首掃的局部熱流極小為 162.138 °C，與正文標示的 159 °C 保留 3.138 °C 差異。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G04-009/check_spectra.py)

## 本機來源材料

材料清單：sources/global-frontier/G04-009/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://resou.osaka-u.ac.jp/en/research/2025/20250819_1>) 先區分晶體手性與分子手性。
- [1](<https://doi.org/10.1039/D5SC02623G>) 以結構、熱流與偏振三種訊號交叉閱讀。
- [3](<https://doi.org/10.6084/m9.figshare.28746668.v1>) 依欄名與波長追溯用來比較的原值。

## 參考文獻

[1] Ryusei Oketani, Musashi Okada, Kentaro Takaji, Hajime Shigemitsu, Toshiyuki Kida, Takuya Nakashima, Ichiro Hisaki. Spontaneous chiral symmetry breaking in a single crystal. 2025. 同儕審查期刊論文. https://doi.org/10.1039/D5SC02623G
DOI: 10.1039/D5SC02623G
查核範圍：晶型、彎折角、圖 3 至 4 及 500 nm 的 g_lum 數值。

[2] The University of Osaka. Scientists discover new phenomenon in chiral symmetry breaking. 2025. 機構公告. https://resou.osaka-u.ac.jp/en/research/2025/20250819_1
DOI: 未提供
查核範圍：核對大阪大學團隊與單晶轉換。

[3] Ryusei Oketani. Spontaneous chiral symmetry breaking in a single crystal — source data. 2025. 作者存放的資料 v1，CC BY 4.0. https://doi.org/10.6084/m9.figshare.28746668.v1
DOI: 10.6084/m9.figshare.28746668.v1
查核範圍：查核 Figshare 授權與檔案 MD5，實際讀取圖 3a、S7 工作表。

[4] Ryusei Oketani 等. Spontaneous chiral symmetry breaking in a single crystal — author preprint. 2025. 期刊前作者稿. https://doi.org/10.26434/chemrxiv-2025-2cb9k
DOI: 10.26434/chemrxiv-2025-2cb9k
查核範圍：核讀晶型空間群、種晶條件、圖 3 溫度與圖 4 量測設計。


---

# 同一段增亮，為何能把第二顆行星的質量比改變一個數量級？

Topology-dependent planet mass ratios in KMT-2022-BLG-1818

學門：E06, P06, M06
機構：Tsinghua University
關係：共同第一作者 Hongyu Li 與 Jiyuan Zhang 署名北京清華大學天文系。清華團隊參與 LCO 高倍率追蹤，KMTNet、OGLE、MOA、μFUN 等合作團隊提供觀測。
機構 ni2026-008：共同第一作者 Hongyu Li 與 Jiyuan Zhang 署名北京清華大學天文系。清華團隊參與 LCO 高倍率追蹤，KMTNet、OGLE、MOA、μFUN 等合作團隊提供觀測。 [1](<https://doi.org/10.3847/1538-3881/ae1b8f>) [2](<https://astro.tsinghua.edu.cn/en/info/1026/2794.htm>)
狀態：已執行論文指定數值核對
查核：2026-12-01

## 研究問題

為什麼把第一顆行星從愛因斯坦環內移至環外，會系統性改變第二顆行星由光變推得的質量？

背景星短暫增亮時出現三個小峰。主行星的兩種位置都能產生相似的中心焦散，但改變主行星分支後，第二顆行星得以不同的質量比補回殘差。這個例子說明，局部最佳擬合的窄區間仍可能漏掉另一個物理解。

## 前沿意義

兩顆行星的訊號強度相差懸殊，第一顆行星模型的微小變動可與較弱訊號互換。密集取樣使本事件能比較不同拓撲，但相同問題會限制取樣稀疏的多行星調查。

## 先備理論

- 多點質量的引力透鏡方程
- 焦散、有限光源與投影分離度
- 非線性迴歸、參數退化及多峰概似

## 形式系統

```text
ζ=z−Σⱼ εⱼ/(z̄−z̄ⱼ)，A=Σ影像 |det J|⁻¹
```

- ζ、z 及 zⱼ 是光源、像與質點在愛因斯坦角半徑單位中的複座標。εⱼ 是各透鏡的歸一化質量。
- q₂、q₃ 定義為兩顆行星分別對母星的質量比，s₂、s₃ 為投影分離度。

假設：
- 點質量與薄透鏡近似，近焦散的實際光變需積分有限光源。

許多鏡像幾何可能產生相近的總放大率，觀測只量得沿光源路徑的亮度投影。

## 核心理論推導

### 1. 從光線映射到單一光度點

```text
det J = 1−|Σⱼ εⱼ/(z̄−z̄ⱼ)²|²；Fⱼ(t)=Fₛ,ⱼ A(t)+Fᵦ,ⱼ
```

對複透鏡方程微分求像面到源面的面積比，再把所有影像絕對放大率相加。同一個 A(t) 必須在不同望遠鏡的混光、零點與誤差調整下比較。 [1](<https://doi.org/10.3847/1538-3881/ae1b8f>) [3](<https://arxiv.org/html/2505.05093v2>)

成立條件：近 det J=0 時，作者實際擬合的有限源會抹平點源發散。

### 2. 從中心焦散的近似看出兩個拓撲

```text
Δξc ≃ 4q/(s−1/s)²，故 Δξc(s)=Δξc(1/s)
```

行星質量遠小於母星時，中心焦散的領先尺度在投影間距倒數變換下不變，產生環內與環外兩種候選模型。更細的焦散形狀仍可能留下不同殘差。 [1](<https://doi.org/10.3847/1538-3881/ae1b8f>) [3](<https://arxiv.org/html/2505.05093v2>)

成立條件：此為小 q 且遠離 s≈1 共振區的尺度式，不應逐點取代三透鏡光變。

### 3. 把模型誤差投影到弱行星

```text
δq₃ ≈ (J₃ᵀWJ₃)⁻¹J₃ᵀWδF₂
```

固定其他參數，在第二顆行星的候選解附近線性化，J₃ 是通量對 q₃ 的偏導。主行星分支改變留下的殘差 δF₂ 若與 J₃ 同向，便能被 q₃ 吸收。 [3](<https://arxiv.org/html/2505.05093v2>)

成立條件：此為導讀的局部最小平方法示意。多峰分支的完整解仍應分別搜尋各局部極小。

### 4. 剖面比較四組行星構型

```text
Δχ²=min(χ²wide-close, χ²wide-wide)−min(χ²close-close, χ²close-wide)
```

兩個標籤依序指第一顆、第二顆行星。對每組再取兩個衝擊參數符號的最佳視差擬合。表 4、5 的最佳主行星環內及環外解分別為 10557.7 和 10583.7。 [1](<https://doi.org/10.3847/1538-3881/ae1b8f>) [3](<https://arxiv.org/html/2505.05093v2>)

成立條件：比較視差模型的同類欄位，固定資料與自由度。Δχ² 本身不是兩種非巢狀拓撲的後驗機率。

### 5. 計算弱行星依賴分支的幅度

```text
u₀>0：10.09/1.14=8.85；7.91/0.51=15.51
```

前一比值固定第二顆行星在環內，後一比值固定它在環外。分子與分母都以 10⁻³ 為單位，因此單位消去。乘上母星質量才得到物理質量。 [3](<https://arxiv.org/html/2505.05093v2>) [4](<https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/171/41>)

成立條件：這些是作者表格中特定視差欄的中心值比。q 與 s、路徑角及視差共變，不可把比值當成獨立信賴界。

## 證據與結果

作者表 4、5 的視差模型中，兩個主行星拓撲的最佳 χ² 差為 26.0，環內分支較佳。 [1](<https://doi.org/10.3847/1538-3881/ae1b8f>) [3](<https://arxiv.org/html/2505.05093v2>)

證據閱讀範圍：full-text
限制：數值只使用表內已最佳化的結果。重新擬合需處理全部測光、各站誤差縮放、有限源與取樣。

固定 u₀>0 後，主行星換到環外使 q₃ 中心估計增為原來的 8.85 倍或 15.51 倍，視第三透鏡的拓撲而定。 [3](<https://arxiv.org/html/2505.05093v2>)

證據閱讀範圍：full-text
限制：兩個比值來自不同分支，不能平均當作精確的質量修正因子。

## 方法

- 多站差分測光與誤差縮放
- 三透鏡單光源的拓撲格點搜尋
- 有限源放大率與視差 MCMC
- 逐分支概似與參數耦合診斷

## 未解問題

- 依序拿掉覆蓋第一及第二峰的測站後，主行星拓撲的 Δχ² 和 q₃ 的邊際區間會如何改變？（編輯延伸提案）[1](<https://doi.org/10.3847/1538-3881/ae1b8f>) [4](<https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/171/41>)
- 若在相同取樣時刻注入強弱比不同的雙行星訊號，哪些幾何條件最容易把弱行星誤分類至錯誤的質量區間？（編輯延伸提案）[1](<https://doi.org/10.3847/1538-3881/ae1b8f>) [3](<https://arxiv.org/html/2505.05093v2>)

## 重現研究設計：由作者表 4 與表 5 重算拓撲差與質量比

輸入：check_lens.py 內標註的已發表 χ² 與 q₃，另附 CDS 作者光變資料入口。

1. 列出 4 組拓撲的正、負 u₀ 視差欄。
2. 執行 python3 check_lens.py，先逐組取最低 χ²，再比較主行星環內與環外。
3. 固定第三透鏡拓撲和 u₀ 符號，計算 q₃ 的跨分支比值。
4. 對照資料庫的光變曲線，標記最密集的峰段，評估下一次事件級重擬合所需輸入。

基線：摘要所述 Δχ²=26、質量比出現約一個數量級的分支依賴。

診斷：
- 不要把同表的靜態與視差 χ² 混在一起。
- 把 10⁻³ 乘在兩個質量比上後檢查比值不變。

交付：
- 拓撲分組的四個 χ² 最小值。
- 兩個條件化質量比及其解讀。

計算資源：Python 3 標準函式庫。
範圍：已核對作者表格；未重做事件測光、三透鏡光變格點或 MCMC。
預期用途：能由表列數字判別分支改變與同一分支內的不確定度。

## 已執行的數值核對

由表 4、5 重得 Δχ²=26.0；固定 u₀>0 和第二顆行星拓撲時，兩個 q₃ 比值分別為 8.85 與 15.51。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G04-010/check_lens.py)

## 本機來源材料

材料清單：sources/global-frontier/G04-010/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://astro.tsinghua.edu.cn/en/info/1026/2794.htm>) 先讀三峰相對各測站的觀測時段。
- [3](<https://arxiv.org/html/2505.05093v2>) 逐分支讀取表 4、5 與 §VI 的退化討論。
- [4](<https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/171/41>) 追索事件級測光的儲存位置。

## 跨學門比較閱讀

- 由 599 筆掃描重建 Gaia BH3：看不見的伴星有多重？（G04-014）：雙行星微透鏡與 Gaia 暗伴星軌道都從間接訊號估質量。分別固定幾何分支或亮星質量再重新估參數，觀察哪一種額外量測能解除各自的退化。

## 參考文獻

[1] Hongyu Li, Jiyuan Zhang, Cheongho Han 等. KMT-2022-BLG-1818Lb,c: A Cold Super-Jupiter with a Saturn Sibling. 2025. 2025 年 12 月線上發表，收入 2026 年 AJ 171 卷. https://doi.org/10.3847/1538-3881/ae1b8f
DOI: 10.3847/1538-3881/ae1b8f
查核範圍：期刊條目及清華公告核對發表日，表格核算使用作者全文版本。

[2] Department of Astronomy, Tsinghua University. A Newly Identified Degeneracy in Microlensing Two-Planet Systems. 2026. 清華大學天文系研究公告. https://astro.tsinghua.edu.cn/en/info/1026/2794.htm
DOI: 未提供
查核範圍：核對共同第一作者、LCO 追蹤與多機構參與。

[3] Hongyu Li 等. KMT-2022-BLG-1818Lb,c: A Cold Super-Jupiter with a Saturn Sibling — author version. 2025. 作者稿 v2. https://arxiv.org/html/2505.05093v2
DOI: 10.48550/arXiv.2505.05093
查核範圍：全文 §III–VI、表 2 至 5、q₃ 與視差各分支。

[4] Hongyu Li 等, CDS VizieR. Light curves of KMT-2022-BLG-1818Lb,c (J/AJ/171/41). 2026. 作者測光資料目錄. https://cdsarc.cds.unistra.fr/viz-bin/cat/J/AJ/171/41
DOI: 未提供
查核範圍：核對目錄標識、觀測產品與其關聯期刊。本站的核算使用表列擬合值。


---

# 已知如何製備一個量子態，為什麼仍難複製測量後的同一系綜成員？

Sample versus time complexity of cloning a projected quantum ensemble

學門：X05, M06, P05
機構：Peking University (PKU)
關係：通訊作者之一 Xiao Yuan 署名北京大學前沿計算研究中心與計算機學院。主文的其他合作者來自香港大學及清華大學等單位；論證為團隊共同成果。
機構 ni2026-006：通訊作者之一 Xiao Yuan 署名北京大學前沿計算研究中心與計算機學院。主文的其他合作者來自香港大學及清華大學等單位；論證為團隊共同成果。 [1](<https://www.nature.com/articles/s41467-026-74924-x>) [2](<https://cfcs.pku.edu.cn/english/people/faculty/xiaoyuan/index.htm>)
狀態：已核讀證明與適用條件
查核：2026-12-01

## 研究問題

如果能取用許多份系綜的純化態，甚至知道其製備電路，在哪些假設下仍無法有效生成相同條件態的兩份副本？

對糾纏環境量測一次，會在子系統留下依結果而異的純態。把整個實驗重做兩次容易得到兩個不同結果，研究者想取得的卻是同一次隨機結果所對應狀態的兩份副本。這個差別出現在二階矩中，也改變了完成任務所需的樣本數與運算時間。

## 前沿意義

論文區分三種資源：未知純化的副本、已知製備門數上界、以及完整電路描述。這三者分別導出資訊論下界、樣本數上界與條件式計算時間下界，影響對測量誘導多體現象的實驗詮釋。

## 先備理論

- 張量積、部分跡與 Born 機率
- 跡距、交換算符與純度
- 量子演算法的樣本與時間複雜度

## 形式系統

```text
σψ⁽²⁾ = Σ_z p_z (ψ_z⊗ψ_z) ⊗ |z⟩⟨z|
```

- ψ_z 是給定結果 z 的純態密度矩陣。p_z 為其發生機率。
- σ 包含經典量測標籤；將標籤跡掉後得到系綜二階矩 M₂。

假設：
- 在既定計算基底測量 B。複製任務的目標和容許誤差以原文的跡距定義。

這個輸出在兩份子系統之間保留同一個隨機標籤，是非線性統計量所需的相關性。

## 核心理論推導

### 1. 從純化態取得條件分布

```text
|v_z⟩=(I_A⊗⟨z|)|Ψ⟩，p_z=⟨v_z|v_z⟩，ψ_z=|v_z⟩⟨v_z|/p_z
```

將純態振幅投影到環境基底，再用 Born 機率正規化。直接在 A 上觀測只能取得 ρ_A=Σp_z ψ_z 的一階統計。 [1](<https://www.nature.com/articles/s41467-026-74924-x>) [3](<https://arxiv.org/html/2606.27756v1>)

成立條件：只對 p_z>0 定義條件態，零機率標籤對總和沒有貢獻。

### 2. 由兩次獨立抽樣看到缺少的相關性

```text
M₂ = Σp_z ψ_z⊗ψ_z；ρ_A⊗ρ_A = Σp_z p_w ψ_z⊗ψ_w
```

第二式允許 z≠w，而第一式每對副本都共享同一標籤。因此重新製備同一個全系統電路兩次無法直接替代系綜複製。 [1](<https://www.nature.com/articles/s41467-026-74924-x>) [3](<https://arxiv.org/html/2606.27756v1>)

成立條件：比較的是二階矩密度矩陣。原文較強的複製目標還要求輸出標籤。

### 3. 直接用一個雙量子位例子拆開兩種矩

```text
|Ψ⟩=(|00⟩+|11⟩)/√2；Tr[(Z⊗Z)M₂]=1，Tr[(Z⊗Z)(ρ_A⊗ρ_A)]=0
```

對環境做 Z 量測後，條件態為 |0⟩ 或 |1⟩，兩份同標籤的自旋符號乘積總為 +1。兩份獨立製備則正、負號抵消。 [3](<https://arxiv.org/html/2606.27756v1>)

成立條件：此為本站的可手算示例，不能用兩量子位驗證漸近複雜度下界。式中第二項指對兩份 ρ_A 的張量積取期望。

### 4. 說明只留相同標籤有何代價

```text
P(z₁=z₂)=Σp_z²；P(z|相同)=p_z²/Σp_w²
```

若環境標籤近似均勻分布於 2ⁿᴮ 種結果，兩次獨立測量恰好相同的機率是 2⁻ⁿᴮ。對非均勻分布單純挑出重複標籤還會扭曲系綜權重。 [1](<https://www.nature.com/articles/s41467-026-74924-x>) [3](<https://arxiv.org/html/2606.27756v1>)

成立條件：這只是直觀瓶頸。定理 1 的下界對任意跨副本聯合量測亦成立，不能由碰撞法的代價直接證明。

### 5. 比較資訊論下界和有先驗時的學習上界

```text
未知純化、常數誤差：N ≥ 2^Ω(n_B)；門數 ≤G：N=Θ̃(k²G/ε²)
```

定理 1 複製部分對 Haar 隨機純化取平均，估計部分取最壞輸入及指定類觀察量。定理 2 利用純化的門數上界，以多項式份數學習 k 階目標的近似描述。 [1](<https://www.nature.com/articles/s41467-026-74924-x>) [3](<https://arxiv.org/html/2606.27756v1>)

成立條件：上界以跡距 ε 計，波浪號隱藏對數項。先驗不同，兩個界並無衝突。

### 6. 從樣本數轉向計算時間的困難性

```text
n_A,n_B=Ω(nᶜ)，0<c≤1；ε<1/10，δ<1/3
```

定理 3 的完整電路輸入分支指出：若 LWE 對量子多項式時間仍困難，就沒有能普遍在多項式時間估計指定二階觀察量的演算法。門數先驗有助節省副本，未必足以節省後處理時間。 [1](<https://www.nature.com/articles/s41467-026-74924-x>) [3](<https://arxiv.org/html/2606.27756v1>)

成立條件：這裡是有密碼學假設的最壞情況結論；精確門檻、電路輸入與觀察量的效率條件見原文定理 3。

## 證據與結果

定理 1 在可做任意跨副本測量的模型下仍有指數級樣本障礙。複製任務的定理涵蓋 Haar 純化的平均情況，對某些二階觀察量的估計則是最壞情況。 [1](<https://www.nature.com/articles/s41467-026-74924-x>) [3](<https://arxiv.org/html/2606.27756v1>)

證據閱讀範圍：full-text
限制：此結論適用小常數誤差及相應系統尺度。特定可解系綜可容許高效率方法。

定理 2 的有界製備門數情形將樣本需求控制在 Θ̃(k²G/ε²)。定理 3 的電路描述版本則在量子 LWE 困難的假設下給出超多項式時間下界。 [1](<https://www.nature.com/articles/s41467-026-74924-x>) [3](<https://arxiv.org/html/2606.27756v1>)

證據閱讀範圍：full-text
限制：前者是得到近似目標描述所需的樣本，後者是最壞情況演算時間，兩者資源口徑不同。

## 方法

- 條件量子態與系綜矩
- Haar 對稱性下的樣本下界
- 有界門數純化態的學習
- 以計算困難性歸約界定最壞情況

## 未解問題

- 如果能直接取得 k=poly(n) 階系綜矩，計算能力能否對應於具有後選擇的量子計算 PostBQP？這是作者在討論計算層級時提出的問題。（來源提出）[3](<https://arxiv.org/html/2606.27756v1>)
- 對具有守恆量或淺層局部結構的製備電路，何種可量測的結構資訊能同時降低二階矩估計的樣本與時間成本？（編輯延伸提案）[1](<https://www.nature.com/articles/s41467-026-74924-x>) [3](<https://arxiv.org/html/2606.27756v1>)

## 重現研究設計：手算貝爾對系綜，再逐項核對三條定理的量詞

輸入：貝爾對、Pauli Z 與論文定理 1 至 3。

1. 在環境的 Z 基底展開純化，列出兩個純條件態。
2. 明寫同標籤 M₂ 與獨立抽樣 ρ_A⊗ρ_A 的四個對角元素。
3. 以 Z⊗Z 驗算兩種期望，再用非均勻 p 檢查配對後權重。
4. 逐一定義輸入、誤差、成功率、樣本數、時間及密碼學假設，畫出定理適用區域。

基線：同標籤期望為 1，獨立抽樣為 0。

診斷：
- 檢驗每個矩陣跡等於 1。
- 區分帶結果標籤的目標與跡掉標籤的矩。

交付：
- 兩份顯式密度矩陣與觀察量計算。
- 三條定理的輸入模型及資源比較。

計算資源：紙筆矩陣計算。
範圍：這是解析閱讀實作。未重建補充材料中的完整複雜度歸約。
預期用途：能用一個觀察量展示同標籤的必要性，並辨識何處引入計算假設。

## 本機來源材料

材料清單：sources/global-frontier/G04-011/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [4](<https://doi.org/10.1038/299802a0>) 先列傳統未知態複製機的輸入與輸出。
- [3](<https://arxiv.org/html/2606.27756v1>) 以式 (1) 定義新任務，再比較定理 1、2、3。
- [1](<https://www.nature.com/articles/s41467-026-74924-x>) 核對正式出版資訊及共同作者的分工。

## 參考文獻

[1] Zhenyu Du, Siyuan Cheng, Qi Zhao, Xiongfeng Ma, Xiao Yuan. No cloning of quantum ensembles. 2026. 同儕審查期刊論文. https://www.nature.com/articles/s41467-026-74924-x
DOI: 10.1038/s41467-026-74924-x
查核範圍：出版資料、機構署名、定理與作者版本對讀。

[2] Peking University. Xiao Yuan — Center on Frontiers of Computing Studies, Peking University. 頁面未標年份. 機構研究者頁. https://cfcs.pku.edu.cn/english/people/faculty/xiaoyuan/index.htm
DOI: 未提供
查核範圍：核對北大研究者及所屬研究中心。

[3] Zhenyu Du, Siyuan Cheng, Qi Zhao, Xiongfeng Ma, Xiao Yuan. No Cloning of Quantum Ensembles — author version. 2026. 作者預印本 v1. https://arxiv.org/html/2606.27756v1
DOI: 10.48550/arXiv.2606.27756
查核範圍：§II 的式 (1)、定理 1–3、§II.4 與討論的後續問題。

[4] William K. Wootters, Wojciech H. Zurek. A single quantum cannot be cloned. 1982. 同儕審查期刊論文. https://doi.org/10.1038/299802a0
DOI: 10.1038/299802a0
查核範圍：對讀傳統未知單一量子態不可複製的輸入前提。


---

# 高維接吻數如何提高下界？從球冠面積到硬球冠模型

Kissing numbers from spherical cap area and the hard cap model

學門：M04, M08, P04
機構：華威大學數學研究所／DIMAP 與合作者
關係：Irene Gil Fernández 與 Oleg Pikhurko 在作者稿列華威大學數學研究所及 DIMAP，與 Jaehoon Kim、Hong Liu 合作。華威著錄的期刊版刊於 2025 年，早期預印本於 2021 年公開。
機構 ni2026-349：Irene Gil Fernández 與 Oleg Pikhurko 在作者稿列華威大學數學研究所及 DIMAP，與 Jaehoon Kim、Hong Liu 合作。華威著錄的期刊版刊於 2025 年，早期預印本於 2021 年公開。 [1](<https://doi.org/10.1353/ajm.2025.a966288>) [2](<https://arxiv.org/pdf/2111.01255v3>) [3](<https://wrap.warwick.ac.uk/id/eprint/181274/>)
狀態：已核對定理 1.1、1.2、4.2 及球冠漸近式，已執行定理常數與積分核算
查核：2026-12-01

## 研究問題

如何從幾何限制得到高維接吻數的下界？相較於前作，常數增益藏在球面碼計數的哪一步？

若等半徑球都接觸中央球，它們的球心方向必須彼此相隔至少六十度。研究者用球冠面積衡量一個方向會排除多少其他方向，再用隨機球面碼的平均大小證明至少有一組排列比單純覆蓋論證更大。

## 前沿意義

這個問題把球面幾何接到統計物理的配分函數。漸近下界中的指數底數、維度的冪次與乘法常數分別來自不同步驟，可以逐一核查。

## 先備理論

- 球面面積元與高維漸近
- 組合極值與球面碼
- 機率配分函數與對數導數

## 形式系統

```text
K(d) ≥ (1+o(1)) [√(3π)/(4√2)] log(3/2) d^(3/2) (2/√3)^d
```

- K(d) 是 d 維單位球可同時接觸的等大、內部不相交球的最大數。
- s_d(θ) 是單位球面上角半徑 θ 的球冠所佔面積比例，log 為自然對數。

假設：
- θ 固定且 0<θ<π/2，再令 d→∞。接吻問題採 θ=π/3。

單純球冠覆蓋給出 1/s_d，硬球冠模型補上與 d 成正比的因子，改善後的常數出自條件可用空間的估計。

## 核心理論推導

### 1. 將接觸與不重疊化為內積限制

```text
中心 2u、2v 滿足 |2u−2v|≥2 ⇔ ⟨u,v⟩≤1/2
```

把中央球心設為原點。每個外球的球心距原點等於兩倍半徑，除以 2 後都落在單位球面。因此原問題等於尋找最小夾角 π/3 的最大球面碼。 [2](<https://arxiv.org/pdf/2111.01255v3>)

成立條件：所有球半徑相同，允許在邊界相切。

### 2. 由極大碼導出第一個體積界

```text
A(d,θ) s_d(θ) ≥ 1
```

一組無法再加點的碼，其每個碼字周圍的 θ 球冠合起來必覆蓋球面，否則可在未覆蓋處添一點。聯集測度不超過各球冠測度和，得到粗下界。 [1](<https://doi.org/10.1353/ajm.2025.a966288>) [2](<https://arxiv.org/pdf/2111.01255v3>)

成立條件：極大指無法擴充，碼長可小於最大值 A。邊界為零測集。

### 3. 從球面面積元抽出指數尺度

```text
s_d(θ)=∫₀^θ sin(t)^(d−2)dt / ∫₀^π sin(t)^(d−2)dt ∼ sin(θ)^(d−1)/(√(2πd) cos θ)
```

在分子做端點拉普拉斯估計，因 θ 小於 π/2，最大值在積分上端。分母在赤道附近作高斯近似。這給出固定 θ 下球冠的指數與平方根因子。 [2](<https://arxiv.org/pdf/2111.01255v3>)

成立條件：θ 必須和 π/2 保持固定距離。逼近赤道時需另做一致估計。

### 4. 把存在性轉成隨機碼的平均大小

```text
Z(λ)=Σₖ λᵏ/k! ∫1[所有點對夾角≥θ]dσᵏ；E|X|=λ∂λ log Z
```

σ 採歸一化球面測度，λ 為活度。將配分函數逐項微分會抽出構形中的點數 k。既然樣本最多 A 個點，控制期望的下界就足以證明同樣大的碼存在。 [2](<https://arxiv.org/pdf/2111.01255v3>) [4](<https://doi.org/10.1016/j.aim.2018.07.001>)

成立條件：同一無序構形在積分中有 k! 種排列，需除以此數。

### 5. 找出改良常數出現的位置

```text
A(d,θ) ≥ (1+o(1)) log[sin θ/(√2 sin(θ/2))] d/s_d(θ)
```

原稿式 (21) 先固定隨機方向 v，把 v 周圍球冠中仍能容許新增碼字的部分記為 T。作者控制外部碼字如何截去 T，再以定理 4.2 下界估計平均碼長。這一步才帶來新的係數。 [1](<https://doi.org/10.1353/ajm.2025.a966288>) [2](<https://arxiv.org/pdf/2111.01255v3>) [4](<https://doi.org/10.1016/j.aim.2018.07.001>)

成立條件：此處引用硬球冠定理；獨立均勻撒點後直接套一個平均重疊率，無法推出該定理。

### 6. 代入六十度，拆開維度冪與改善倍率

```text
log[sin(π/3)/(√2 sin(π/6))]=½ log(3/2)；c新/c舊=log(3/2)/log(9/8)
```

將上一式乘上球冠面積倒數的端點近似。d 和面積倒數的 √d 組成 d^(3/2)，sin(π/3) 的倒數產生 (2/√3)^d。兩篇的相同因子約掉，係數比約 3.44247。 [2](<https://arxiv.org/pdf/2111.01255v3>) [4](<https://doi.org/10.1016/j.aim.2018.07.001>)

成立條件：比較的是所引前作的漸近下界，不能把比值用於宣稱某一有限維的最優碼長。

## 證據與結果

2025 年期刊版證明高維接吻數至少達到上述漸近量。相對於文中比較的 Jenssen、Joos、Perkins 下界，乘法常數比為 3.44247460。 [1](<https://doi.org/10.1353/ajm.2025.a966288>) [2](<https://arxiv.org/pdf/2111.01255v3>) [4](<https://doi.org/10.1016/j.aim.2018.07.001>)

證據閱讀範圍：full-text
限制：此結果是存在性下界。維度 d 的最優整數值、有限維的誤差閾值仍需額外資訊。

在 θ=π/3，直接積分的球冠面積與漸近近似之比分別為 0.8883526、0.9627462、0.9896769，對應 d=16、64、256。 [2](<https://arxiv.org/pdf/2111.01255v3>)

證據閱讀範圍：full-text
限制：這三項為本站對解析公式的有限維核算。它們驗證面積近似的尺度，沒有產生新的球面碼構形。

## 方法

- 球冠覆蓋與極值論證
- 端點拉普拉斯估計與球面積分
- 硬球冠配分函數與條件期望

## 未解問題

- 能否從定理 4.2 證明用到的各個誤差項，算出一個可用在指定維度的 ε 與 d₀？這與單獨估計球冠面積的誤差相差多少？（編輯延伸提案）[1](<https://doi.org/10.1353/ajm.2025.a966288>) [2](<https://arxiv.org/pdf/2111.01255v3>)
- 若角半徑隨 d 向 π/2 靠近，在哪個尺度端點近似會失準？能否用球面一個座標的常態極限定理得到過渡區的面積近似？（編輯延伸提案）[2](<https://arxiv.org/pdf/2111.01255v3>) [4](<https://doi.org/10.1016/j.aim.2018.07.001>)

## 重現研究設計：核算漸近係數與有限維球冠積分

輸入：check_cap.py 以 Python 標準函式庫執行。

1. 從定理中抽出 d 依賴及新舊係數。
2. 以 d=3 時的解析球冠面積檢查數值積分。
3. 對三個維度將 Simpson 積分面板數加倍，比較兩次結果。
4. 輸出面積對近似的比值與新舊係數比。

基線：三維球冠的 (1−cos θ)/2 和原稿摘要求出的 3.442… 倍。

診斷：
- 加倍積分面板的相對差須小於 10⁻⁷。
- θ=π/3 使用弧度，兩次積分使用同一個面積規範。

交付：
- 可重跑的 Python 檔
- 三組有限維面積及係數比

計算資源：已於本機以 Python 3 執行。
範圍：核對定理係數與面積公式，定理的機率估計須回到證明。
預期用途：得到 3.44247460，並可讀出球冠面積的有限維偏差。

## 已執行的數值核對

離線數值積分確認三個維度的球冠尺度，另算得兩篇漸近係數比 3.44247460。執行 python3 check_cap.py。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G04-012/check_cap.py)

## 本機來源材料

材料清單：sources/global-frontier/G04-012/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [3](<https://wrap.warwick.ac.uk/id/eprint/181274/>) 確認論文所屬版本與團隊。
- [4](<https://doi.org/10.1016/j.aim.2018.07.001>) 了解線性維度因子來自哪項機率估計。
- [2](<https://arxiv.org/pdf/2111.01255v3>) 對照定理 1.2 與 4.2，推回 θ=π/3。
- [1](<https://doi.org/10.1353/ajm.2025.a966288>) 核對期刊版結論與書目。

## 跨學門比較閱讀

- 三維掛谷集合為何一定有三維？從細管聯集推到豪斯多夫維度（G03-012）：兩篇都從球面方向集出發。高維接吻數要排除夾角太小的點對，三維掛谷問題要控制各方向細管在空間中的重疊。對照兩篇，找出球冠面積估計足以處理哪一步，以及哪一步還需要高階交集資訊。

## 參考文獻

[1] Irene Gil Fernández, Jaehoon Kim, Hong Liu, Oleg Pikhurko. New lower bounds on kissing numbers and spherical codes in high dimensions. 2025. American Journal of Mathematics 147(4), 901–925. https://doi.org/10.1353/ajm.2025.a966288
DOI: 10.1353/ajm.2025.a966288
查核範圍：已對照作者稿、期刊與華威的出版資訊。

[2] Irene Gil Fernández, Jaehoon Kim, Hong Liu, Oleg Pikhurko. New lower bounds on kissing numbers and spherical codes in high dimensions. 2023. 作者修訂稿 v3. https://arxiv.org/pdf/2111.01255v3
DOI: 10.48550/arXiv.2111.01255
查核範圍：查閱作者隸屬、式 (5)、定理 1.1、1.2、4.2 與引理 4.3。

[3] University of Warwick. WRAP record for New lower bounds on kissing numbers and spherical codes in high dimensions. 2025. 華威大學研究典藏. https://wrap.warwick.ac.uk/id/eprint/181274/
DOI: 未提供
查核範圍：核對卷期、頁碼、作者與早期公開稿的關係。

[4] Matthew Jenssen, Felix Joos, Will Perkins. On kissing numbers and spherical codes in high dimensions. 2018. Advances in Mathematics，前作. https://doi.org/10.1016/j.aim.2018.07.001
DOI: 10.1016/j.aim.2018.07.001
查核範圍：對照硬球冠方法、原先的維度因子與後作比較的下界。


---

# 三種離子電荷如何量出同一個電子捕獲能量？

A three-charge-state check of the holmium-163 electron-capture energy

學門：X06, P08, P05
機構：馬克斯普朗克核物理研究所／海德堡大學與 PENTATRAP 團隊
關係：Christoph Schweiger 等作者隸屬海德堡的馬克斯普朗克核物理研究所。海德堡大學理論物理所的 Martin Braß、Maurits Haverkort 等人參與原子結構分析，合作團隊聯合發表。
機構 ni2026-005：Christoph Schweiger 等作者隸屬海德堡的馬克斯普朗克核物理研究所。海德堡大學理論物理所的 Martin Braß、Maurits Haverkort 等人參與原子結構分析，合作團隊聯合發表。 [1](<https://www.nature.com/articles/s41567-024-02461-9>) [2](<https://arxiv.org/pdf/2402.06464v1>) [3](<https://www.mpi-hd.mpg.de/mpi/en/research/scientific-divisions-and-groups/stored-and-cooled-ions/research/pentatrap>)
機構 ni2026-141：Christoph Schweiger 等作者隸屬海德堡的馬克斯普朗克核物理研究所。海德堡大學理論物理所的 Martin Braß、Maurits Haverkort 等人參與原子結構分析，合作團隊聯合發表。 [1](<https://www.nature.com/articles/s41567-024-02461-9>) [2](<https://arxiv.org/pdf/2402.06464v1>) [3](<https://www.mpi-hd.mpg.de/mpi/en/research/scientific-divisions-and-groups/stored-and-cooled-ions/research/pentatrap>)
狀態：已由兩份作者表格重算三個束縛能校正與最終能量估計
查核：2026-12-01

## 研究問題

頻率比、原子束縛能與共同系統誤差，如何進入 ¹⁶³Ho 電子捕獲能量及其不確定度？

兩個中性原子的微小質量差決定電子捕獲能釋放多少能量。實驗量的卻是少了數十個電子的離子。研究團隊在三個電荷態各量一次，再計算移除電子所改變的束縛能。三次不同的校正應當還原同一個中性原子質量差。

## 前沿意義

對數千電子伏特的衰變能做次電子伏特定標，可給量熱法的譜端點提供獨立參照。頻率比的精度已使多電子理論的誤差直接影響最後結果。

## 先備理論

- 回旋運動與 Penning trap 本徵模
- 原子總結合能與離子化能
- 逆方差平均與共變異數

## 形式系統

```text
Q_E = (R_q−1)m(Dyᵠ⁺)c² + I_Dy(q) − I_Ho(q)
```

- Q_E 定義為中性 Ho 和 Dy 原子質量差乘 c²，以 eV 表示。原論文亦用 eV/c² 表示質量差。
- R_q=νc(Dyᵠ⁺)/νc(Hoᵠ⁺)。I_X(q) 是由中性原子移除 q 個電子所需的總能量。

假設：
- 比較同一 q 的兩個物種，能量零點採電子在無限遠靜止。離子參考質量與理論電子態必須相容。

R_q 本身量到的是帶電離子的質量比。兩種元素的移除電子能量不同，需補回差額才能連到中性原子。

## 核心理論推導

### 1. 重建未受困束的回旋頻率

```text
νc²=ν₊²+νz²+ν₋²，理想自由頻率 νc=qB/(2πm)
```

受困離子有兩個徑向模態與一個軸向模態。實驗以本徵頻率的不變關係重建自由回旋頻率，並在兩個量測阱間交替比較兩核種。 [2](<https://arxiv.org/pdf/2402.06464v1>) [3](<https://www.mpi-hd.mpg.de/mpi/en/research/scientific-divisions-and-groups/stored-and-cooled-ions/research/pentatrap>)

成立條件：不變定理可抵消一階特定阱缺陷；真實的磁場漂移仍需時間插值和系統誤差評估。

### 2. 利用同電荷消去共同磁場

```text
R_q = νc(Dyᵠ⁺)/νc(Hoᵠ⁺) = m(Hoᵠ⁺)/m(Dyᵠ⁺)
```

比較相同電荷，同一磁場項從頻率比中消去。用比值偏離 1 的微小量乘參考質量，避免將兩個原子完整質量分別作差。 [2](<https://arxiv.org/pdf/2402.06464v1>)

成立條件：磁場由交替量測估到相同時刻。同時段的共用漂移會影響相鄰比值的相關性。

### 3. 從離子質量換回中性原子

```text
m(Xᵠ⁺)=M(X)−q mₑ+I_X(q)/c²
```

將移除的電子送至無限遠要輸入正能量，所以帶電離子及自由電子的總質量比原中性原子略大。對 Ho 與 Dy 各列一式並相減，得到形式系統中的 Q_E。 [2](<https://arxiv.org/pdf/2402.06464v1>)

成立條件：兩個核種失去相同數目的電子，q mₑ 在差中相消。此符號約定不能和負的電子軌域能直接混用。

### 4. 分三種電荷態求原子校正

```text
ΔI_q = Σ wⱼ ΔI_qⱼ / Σ wⱼ，wⱼ=1/uⱼ²
```

表 1 採組態交互作用（CI）及多組態 Dirac–Hartree–Fock（MCDHF）的加權中心，保留第三種方法作交叉比對。相同權重規則下，三種電荷態得到 37.398、1147.285、1115.685 eV。 [2](<https://arxiv.org/pdf/2402.06464v1>) [1](<https://www.nature.com/articles/s41567-024-02461-9>)

成立條件：作者另檢查理論分歧；表中最後的不確定度有自己的選取程序，不能直接把同一理論輸入當成三個獨立量測。

### 5. 比較量測與理論各貢獻多少誤差

```text
u²(Q_q) ≈ [m(Dyᵠ⁺)c²]² u²(R_q) + u²(ΔI_q)
```

對兩項做一階傳播。比值雖接近 1，參考質量的靜能很大，使 10⁻¹² 級的頻率比誤差仍能變成可觀的能量誤差。三個電荷態的最終能量高度接近。 [1](<https://www.nature.com/articles/s41567-024-02461-9>) [2](<https://arxiv.org/pdf/2402.06464v1>)

成立條件：此式將頻率與原子計算視為獨立；多個電荷態共用的理論近似會改變跨態的共變異。

### 6. 以表列量形成共同估計

```text
Q̂=(1ᵀV⁻¹q)/(1ᵀV⁻¹1)，u(Q̂)=(1ᵀV⁻¹1)^(−½)
```

先取 V 對角線為表 2 所列誤差平方。以 2863.4、2863.2、2863.2 eV 和 1.5、0.9、0.9 eV 核算，共同能量 2863.23051 eV、不確定度 0.58585 eV。 [2](<https://arxiv.org/pdf/2402.06464v1>) [1](<https://www.nature.com/articles/s41567-024-02461-9>)

成立條件：這項重算使用作者已四捨五入的三列；若要分析共同理論偏移，必須另給 V 的非對角元。

## 證據與結果

三個電荷態經電子結構校正後，作者報告電子捕獲的中性原子質量差 2863.2±0.6 eV/c²。 [1](<https://www.nature.com/articles/s41567-024-02461-9>) [2](<https://arxiv.org/pdf/2402.06464v1>)

證據閱讀範圍：full-text
限制：此量作為端點能量標尺，微中子質量則要從衰變能譜另行估計。

用表 2 的數字得到加權殘差 χ²=0.01507（2 個自由度）。重算最終均值及標準差，在原文顯示精度上均吻合。 [2](<https://arxiv.org/pdf/2402.06464v1>)

證據閱讀範圍：full-text
限制：很小的 χ² 表示三個已校正中心彼此接近。它沒有檢驗所有電荷態都受相同偏移的可能性。

## 方法

- 陷阱內三種本徵模與頻率比
- 多組態電子束縛能計算
- 跨電荷態的加權殘差檢查

## 未解問題

- 若三種電荷態的理論誤差有一個共同分量，怎樣以正定共變異矩陣重算最終區間？何種共同分量幾乎不改變三組殘差，卻會改變合併精度？（編輯延伸提案）[1](<https://www.nature.com/articles/s41567-024-02461-9>) [2](<https://arxiv.org/pdf/2402.06464v1>)
- 將獨立測得的 Q_E 作為量熱端點先驗時，端點參數與微中子質量平方的相關會如何改變？請明列原子終態模型與儀器解析度兩個必要輸入。（編輯延伸提案）[1](<https://www.nature.com/articles/s41567-024-02461-9>) [4](<https://arxiv.org/abs/1604.04210>)

## 重現研究設計：由兩張公開表格重算三項電子校正與最終 Q_E

輸入：check_q_value.py 包含表 1、2 的指定列與原文定位。

1. 先用 CI 與 MCDHF 各自的誤差為三個電荷態求中心。
2. 分別對照表 1 的最終校正欄。
3. 用表 2 最後一欄建立三個 Q_E 的逆方差平均。
4. 算出兩個自由度的殘差平方和，並以作者報告的位數比較結果。

基線：研究論文的 2863.2±0.6 eV/c²。

診斷：
- 三個束縛能校正須各自吻合至 0.1 eV。
- 輸出平方法殘差及其自由度，區分共同偏差與方法間離散。

交付：
- 可執行的試算程式
- 各電荷態校正和最後合併的數值

計算資源：Python 3 標準函式庫，可離線執行。
範圍：已重算表列組合，原始離子頻率時間列及多電子波函數未重新估計。
預期用途：重算 2863.23051±0.58585 eV，取原精度即得已刊數值。

## 已執行的數值核對

執行 python3 check_q_value.py 可由表列值重算三項電子校正，以及 2863.23051±0.58585 eV 的合併結果。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G04-013/check_q_value.py)

## 本機來源材料

材料清單：sources/global-frontier/G04-013/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [3](<https://www.mpi-hd.mpg.de/mpi/en/research/scientific-divisions-and-groups/stored-and-cooled-ions/research/pentatrap>) 辨認裝置測得的頻率。
- [4](<https://arxiv.org/abs/1604.04210>) 對照上一代質量差約束。
- [2](<https://arxiv.org/pdf/2402.06464v1>) 由式 (1) 依序重建表 1、表 2。
- [1](<https://www.nature.com/articles/s41567-024-02461-9>) 回到正式出版的結論與定標用途。

## 跨學門比較閱讀

- TUM／KATRIN｜如何從 β 衰變端點的曲率，為微中子質量定上限？（G02-005）：KATRIN 用氚 β 衰變的電子端點限制微中子質量，PENTATRAP 則給出鈥電子捕獲的中性原子質量差。對照兩個端點的能量預算，區分直接量得的物理量和必須從譜形推斷的參數。

## 參考文獻

[1] Christoph Schweiger, Martin Braß, Vincent Debierre, Klaus Blaum 等. Penning-trap measurement of the Q value of electron capture in ¹⁶³Ho for the determination of the electron neutrino mass. 2024. Nature Physics，已同儕審查. https://www.nature.com/articles/s41567-024-02461-9
DOI: 10.1038/s41567-024-02461-9
查核範圍：核對研究團隊、實驗目的、出版日期、表 1 和最終能量。

[2] Christoph Schweiger 等. Penning-trap measurement of the Q-value of the electron capture in ¹⁶³Ho for the determination of the electron neutrino mass. 2024. 作者稿 v1. https://arxiv.org/pdf/2402.06464v1
DOI: 10.48550/arXiv.2402.06464
查核範圍：核對式 (1)、三模頻率、表 1、表 2 和式 (4) 的合併方式。

[3] Max Planck Institute for Nuclear Physics. PENTATRAP. 頁面未標年份. 研究所實驗設施. https://www.mpi-hd.mpg.de/mpi/en/research/scientific-divisions-and-groups/stored-and-cooled-ions/research/pentatrap
DOI: 未提供
查核範圍：核對量測設施與機構關係。

[4] S. Eliseev 等. Direct Measurement of the Mass Difference of ¹⁶³Ho and ¹⁶³Dy Solves the Q-Value Puzzle for the Neutrino Mass Determination. 2016. 前一代 SHIPTRAP 研究的作者稿. https://arxiv.org/abs/1604.04210
DOI: 10.48550/arXiv.1604.04210
查核範圍：查閱摘要中既有的直接質量差尺度，與本研究及量熱端點的分工對讀。


---

# 由 599 筆掃描重建 Gaia BH3：看不見的伴星有多重？

Refitting the Gaia BH3 orbit from individual along-scan CCD positions

學門：E05, M02, X01
機構：法國國家科學研究中心（CNRS）／Gaia Collaboration
關係：通訊作者 Pasquale Panuzzo 列巴黎天文台、PSL、CNRS 的 GEPI 實驗室。Gaia 合作組提供發現論文與軌道，ESA 公開同一系統的逐時量測及分析範例；研究由多國團隊共同完成。
機構 ni2026-009：通訊作者 Pasquale Panuzzo 列巴黎天文台、PSL、CNRS 的 GEPI 實驗室。Gaia 合作組提供發現論文與軌道，ESA 公開同一系統的逐時量測及分析範例；研究由多國團隊共同完成。 [1](<https://doi.org/10.1051/0004-6361/202449763>) [2](<https://news.cnrs.fr/articles/gaia-bh3-the-black-hole-that-shouldnt-exist>) [3](<https://github.com/esa/gaia-bhthree/blob/c5c7165bd13ca7bdad0454719b10c5637b4b2d32/Gaia_BH3_fit_astrometric_orbit.ipynb>)
狀態：已由 ESA 原始逐次掃描資料獨立擬合作者範例的純天體測量軌道
查核：2026-12-01

## 研究問題

怎樣從一維掃描中將自行、周年視差和多年軌道分離？為何同一系統有兩個略為不同、各有明確定義的質量估計？

Gaia 在每次掃描只精確量到天空中一個方向的位置。把各次掃描方向、視差因子和量測時間合併，便能辨識亮星繞暗伴星的橢圓運動。本站從公開 CCD 位置重新擬合，先檢查純天體測量，再與論文的光譜聯合解對讀。

## 前沿意義

暗伴星的質量來自可見星的反射運動，避免依賴吸積輻射。時間基線短於完整軌道時，週期、半長軸及視差之間的共變異會直接進入推論。

## 先備理論

- 橢圓軌道與克卜勒方程
- 掃描幾何、視差與自行
- 加權最小平方與非線性反演

## 形式系統

```text
f(M)=(a₀/ϖ)³/(P/年)²=M₂³/(M₁+M₂)²
```

- a₀ 是光心軌道的角半長軸，與視差 ϖ 使用相同的角度單位。比值給出以 AU 計的線性半長軸。
- M₁ 是可見星質量，M₂ 是暗伴星質量，兩者以太陽質量表示。

假設：
- 暗伴星在 Gaia 光帶對光心貢獻可忽略，以雙體克卜勒問題近似，展式中的軌道週期換算為儒略年。

f(M) 提供質量下限。要解出 M₂，還需要對 M₁ 的獨立估計；這裡採用論文的 0.76 個太陽質量。

## 核心理論推導

### 1. 先寫單星的沿掃描模型

```text
wᵢ = sinψᵢ(Δα*+μα* tᵢ) + cosψᵢ(Δδ+μδ tᵢ) + pᵢϖ
```

每一列只量到天球切平面位移在掃描方向的投影。五個線性參數由全部時刻的設計矩陣共同估計。若忽略軌道，視差會吸收一部分軌道位移。 [3](<https://github.com/esa/gaia-bhthree/blob/c5c7165bd13ca7bdad0454719b10c5637b4b2d32/Gaia_BH3_fit_astrometric_orbit.ipynb>) [4](<https://raw.githubusercontent.com/esa/gaia-bhthree/c5c7165bd13ca7bdad0454719b10c5637b4b2d32/epochast.dat>)

成立條件：ψ 用 ESA 的掃描角定義，t 以 J2017.5 為零點，此式的自行單位為 mas/年。

### 2. 從時間產生橢圓上的兩個座標

```text
E−e sin E=2π(t−Tₚ)/P，X=cos E−e，Y=√(1−e²) sin E
```

給定週期 P、偏心率 e 與近日點時刻 Tₚ，以牛頓法解偏近點角。X、Y 的零點與尺度固定，軌道大小和投影方向留給下一步的線性係數。 [1](<https://doi.org/10.1051/0004-6361/202449763>) [3](<https://github.com/esa/gaia-bhthree/blob/c5c7165bd13ca7bdad0454719b10c5637b4b2d32/Gaia_BH3_fit_astrometric_orbit.ipynb>)

成立條件：橢圓軌道滿足 0≤e<1，時間與週期都轉成日。

### 3. 把四個投影係數從非線性搜尋中消去

```text
w軌,ᵢ = cosψᵢ(A Xᵢ+F Yᵢ) + sinψᵢ(B Xᵢ+G Yᵢ)
```

A、B、F、G 是 Thiele–Innes 係數。固定三個時間軌道參數時，連同單星的五個係數一次求加權線性最小平方；再只對三個非線性參數更新。 [3](<https://github.com/esa/gaia-bhthree/blob/c5c7165bd13ca7bdad0454719b10c5637b4b2d32/Gaia_BH3_fit_astrometric_orbit.ipynb>) [4](<https://raw.githubusercontent.com/esa/gaia-bhthree/c5c7165bd13ca7bdad0454719b10c5637b4b2d32/epochast.dat>) [1](<https://doi.org/10.1051/0004-6361/202449763>)

成立條件：本站用公布的位置誤差除每列殘差，沿用範例的零額外抖動；並未引入未公開的 CCD 相關矩陣。

### 4. 從線性係數恢復真軌道角尺度

```text
σmax([[A,F],[B,G]])=a₀；σmin=a₀ |cos i|
```

矩陣表示先在軌道平面旋轉，再投影傾斜角 i，最後在天空平面旋轉。兩次旋轉不改變奇異值。因此大奇異值給出半長軸，沒有把天球投影橢圓的某條弦誤當半長軸。 [1](<https://doi.org/10.1051/0004-6361/202449763>) [3](<https://github.com/esa/gaia-bhthree/blob/c5c7165bd13ca7bdad0454719b10c5637b4b2d32/Gaia_BH3_fit_astrometric_orbit.ipynb>)

成立條件：X、Y 已包含偏心率。此分解只給 |cos i|，節點與視向速度的方向需額外資訊。

### 5. 由角尺度與週期回推質量函數

```text
a₁=a₀/ϖ，a₁=a_rel M₂/(M₁+M₂)，a_rel³/P²=M₁+M₂
```

用視差換距離，再將可見星的軌道半徑換成雙星相對半徑，代入克卜勒第三定律。所得 f(M) 對 M₂ 單調，固定 M₁ 後可用二分法解正根。 [1](<https://doi.org/10.1051/0004-6361/202449763>) [3](<https://github.com/esa/gaia-bhthree/blob/c5c7165bd13ca7bdad0454719b10c5637b4b2d32/Gaia_BH3_fit_astrometric_orbit.ipynb>)

成立條件：採 AU、年及太陽質量。若兩個天體都發光，光心受光度比影響，不能直接代入此式。

### 6. 分別檢查模型選擇與質量不確定度

```text
d log f = 3 d log a₀ − 3 d log ϖ − 2 d log P
```

同一批 599 筆資料，單星視差為 0.71520 mas，加入克卜勒軌道後為 1.680807 mas。論文在推算 f 的不確定度時保留軌道半長軸與週期等參數的相關，另以徑向速度提供線性軌道尺度。 [1](<https://doi.org/10.1051/0004-6361/202449763>) [3](<https://github.com/esa/gaia-bhthree/blob/c5c7165bd13ca7bdad0454719b10c5637b4b2d32/Gaia_BH3_fit_astrometric_orbit.ipynb>) [4](<https://raw.githubusercontent.com/esa/gaia-bhthree/c5c7165bd13ca7bdad0454719b10c5637b4b2d32/epochast.dat>)

成立條件：兩個中心值的變動屬模型差異。本站重算中心估計與殘差；文中聯合解的誤差來自作者分析。

## 證據與結果

ESA 的固定版本含 622 筆 CCD 位置，依旗標取 599 筆後獨立擬合 P=4235.861 日、e=0.728239、a₀=27.30380 mas。得到 f=31.87227、M₂=33.34183 個太陽質量，與作者筆記本顯示的 31.87、33.34 吻合。 [3](<https://github.com/esa/gaia-bhthree/blob/c5c7165bd13ca7bdad0454719b10c5637b4b2d32/Gaia_BH3_fit_astrometric_orbit.ipynb>) [4](<https://raw.githubusercontent.com/esa/gaia-bhthree/c5c7165bd13ca7bdad0454719b10c5637b4b2d32/epochast.dat>)

證據閱讀範圍：full-text
限制：這是 ESA 教學筆記本的純天體測量解。中央值受擬合程序和輸入資料集影響；本次未重作完整發現流水線或誤差重抽樣。

發現論文表 2 另報純天體測量質量函數 32.03±0.64、聯合質量函數 31.23±0.81 個太陽質量；作者據聯合解推得暗伴星 32.70±0.82 個太陽質量。 [1](<https://doi.org/10.1051/0004-6361/202449763>) [2](<https://news.cnrs.fr/articles/gaia-bh3-the-black-hole-that-shouldnt-exist>)

證據閱讀範圍：full-text
限制：31.23 是質量函數，32.70 是採可見星質量之後的伴星質量。聯合解使用徑向速度並以角軌道與線性尺度推得視差。

## 方法

- 逐次掃描的誤差加權擬合
- 線性參數剖面化及非線性最小平方
- Thiele–Innes 矩陣奇異值分解
- 雙體質量函數反解

## 未解問題

- 若同一次凌日的 CCD 誤差有共同分量，週期與質量的區間會如何改變？以 transit_id 為群分別重抽樣，與逐 CCD 獨立重抽樣比較。（編輯延伸提案）[1](<https://doi.org/10.1051/0004-6361/202449763>) [3](<https://github.com/esa/gaia-bhthree/blob/c5c7165bd13ca7bdad0454719b10c5637b4b2d32/Gaia_BH3_fit_astrometric_orbit.ipynb>) [4](<https://raw.githubusercontent.com/esa/gaia-bhthree/c5c7165bd13ca7bdad0454719b10c5637b4b2d32/epochast.dat>)
- 將可見星光帶中的伴星光度比當成自由參數時，單靠天體測量可識別哪些質量與光度的組合？需要多強的光譜或多波段約束，才能限定對 M₂ 的偏差？（編輯延伸提案）[1](<https://doi.org/10.1051/0004-6361/202449763>) [2](<https://news.cnrs.fr/articles/gaia-bh3-the-black-hole-that-shouldnt-exist>)

## 重現研究設計：由 ESA 的逐次 CCD 量測重新估軌

輸入：下載 epochast.dat 與 check_orbit.py 置於同一目錄。環境需要 Python 3 與 NumPy。

1. 執行 python3 check_orbit.py，讀取原始資料並排除 outlier_flag=1 的列。
2. 以五參數模型求單星解，再加入克卜勒的 X、Y 基底。
3. 從兩組不同的週期與偏心率初值估計三個非線性參數，比對收斂點。
4. 從線性係數的奇異值取角半長軸，套入視差與暗伴星質量方程，比對 ESA 筆記本。

基線：ESA c5c7165b 的 astrometry-only 輸出，週期約 4236 日，M₂=33.34 M☉。

診斷：
- 兩個起始點的最佳解須相容。
- 檢查純天體測量與聯合解欄位、單星基線、週期、視差與質量容差。

交付：
- 622 筆公開原始資料與完整授權
- 可獨立執行的軌道擬合程式與殘差檢查

計算資源：已在本機使用 Python 3 與 NumPy，直接求解帶權線性系統。
範圍：重作逐時天體測量的軌道與質量中心值。光譜、恆星演化、RV 聯合解及完整後驗均另列為原論文結果。
預期用途：單星 χ² 約 1,835,661，軌道模型約 538.84；得到約 33.34 M☉。

## 已執行的數值核對

兩組初值對 599 筆 CCD 量測重作軌道擬合，得到週期 4235.861 日、伴星質量 33.34183 M☉。將原始資料與程式放在同一目錄，使用 NumPy 執行。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G04-014/check_orbit.py)

![Gaia BH3 逐次掃描的標準化殘差。上圖單星模型達正負約 150，下圖加入雙體軌道後落在正負約 3。](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G04-014/gaia-bh3-residuals.png)

同一批 599 筆有效 CCD 位置。橫軸是距 J2017.5 的日數，縱軸是觀測減擬合再除以該筆標準誤。上下圖各自標度，同次掃描中的多筆 CCD 量測在圖上成簇。以 python3 check_orbit.py --plot 和 gnuplot 可重繪。

## 本機來源材料

材料清單：sources/global-frontier/G04-014/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1051/0004-6361/202449763>) 先在表 2 標明天體測量及聯合解各自的觀測量。
- [2](<https://news.cnrs.fr/articles/gaia-bh3-the-black-hole-that-shouldnt-exist>) 追蹤觀測團隊與地面光譜的分工。
- [4](<https://raw.githubusercontent.com/esa/gaia-bhthree/c5c7165bd13ca7bdad0454719b10c5637b4b2d32/epochast.dat>) 辨讀每筆 CCD 量測的方向、單位與旗標。
- [3](<https://github.com/esa/gaia-bhthree/blob/c5c7165bd13ca7bdad0454719b10c5637b4b2d32/Gaia_BH3_fit_astrometric_orbit.ipynb>) 核對資料選擇和基線模型，再與獨立擬合交叉檢查。
- [5](<https://cdsarc.cds.unistra.fr/viz-bin/ReadMe/J/A+A/686/L2>) 進一步取得徑向速度做聯合模型。

## 跨學門比較閱讀

- 同一段增亮，為何能把第二顆行星的質量比改變一個數量級？（G04-010）：雙行星微透鏡與 Gaia 暗伴星軌道都從間接訊號估質量。分別固定幾何分支或亮星質量再重新估參數，觀察哪一種額外量測能解除各自的退化。

## 參考文獻

[1] Gaia Collaboration, P. Panuzzo 等. Discovery of a dormant 33 solar-mass black hole in pre-release Gaia astrometry. 2024. Astronomy & Astrophysics 686, L2. https://doi.org/10.1051/0004-6361/202449763
DOI: 10.1051/0004-6361/202449763
查核範圍：查閱表 2、§2.2–2.3、附錄 B 及可見星質量，區分兩種擬合。

[2] CNRS. Gaia BH3, the black hole that shouldn’t exist. 2024. CNRS 訪談與機構紀錄. https://news.cnrs.fr/articles/gaia-bh3-the-black-hole-that-shouldnt-exist
DOI: 未提供
查核範圍：查核作者隸屬、調查流程及跨團隊的發現歸屬。

[3] European Space Agency, Gaia Collaboration. Gaia BH3 fit astrometric orbit — ESA reproducibility notebook. 2024. ESA 作者公開程式，固定 Git 修訂. https://github.com/esa/gaia-bhthree/blob/c5c7165bd13ca7bdad0454719b10c5637b4b2d32/Gaia_BH3_fit_astrometric_orbit.ipynb
DOI: 未提供
查核範圍：比對旗標、設計矩陣、時間原點、純天體測量軌道與作者保存的數值輸出。

[4] European Space Agency, Gaia Collaboration. Gaia BH3 along-scan epoch astrometry, epochast.dat. 2024. 固定版本的逐次掃描資料. https://raw.githubusercontent.com/esa/gaia-bhthree/c5c7165bd13ca7bdad0454719b10c5637b4b2d32/epochast.dat
DOI: 未提供
查核範圍：實際讀取全部 622 筆，第八欄剔除 23 筆；校驗原始資料雜湊。

[5] Centre de données astronomiques de Strasbourg, Gaia Collaboration. Dormant 33 solar-masses black hole (Gaia Collaboration+, 2024), J/A+A/686/L2. 2024. VizieR 配套目錄. https://cdsarc.cds.unistra.fr/viz-bin/ReadMe/J/A+A/686/L2
DOI: 未提供
查核範圍：定位兩份逐時資料表，區分 sky scan 與 radial velocity。


---

# 史丹佛的冰層雷達模型如何區分晶體織構與定向融水？

When can aligned melt mimic ice-crystal fabric in polarimetric radar?

學門：E02, P02, P03
機構：Stanford University
關係：第一作者 Annie H. Cheng 與合作者 Dustin M. Schroeder 署名史丹佛大學。論文列明作者單位，Schroeder 的史丹佛研究者頁面亦收錄同題成果。
機構 ni2026-021：第一作者 Annie H. Cheng 與合作者 Dustin M. Schroeder 署名史丹佛大學。論文列明作者單位，Schroeder 的史丹佛研究者頁面亦收錄同題成果。 [1](<https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2025GL120182>) [2](<https://profiles.stanford.edu/dustin-schroeder>)
狀態：已核對作者公開原始碼，以 Python 重算圖 2 在無耗散近似下的主軸反射率範圍
查核：2026-12-01

## 研究問題

若融水量、形狀與冰晶方向皆未知，哪些偏振量測足以辨認造成雙折射的機制？

冰晶優選方向會使兩種線偏振的雷達波累積不同相位。Cheng 等人從含水冰的混合理論預測，即使冰本身各向同性，一群方向一致的細長水體也能產生類似訊號。讀者可沿著一條因果鏈，把水體形狀、有效介電常數、反射強度和隨深度變化的相位連起來。

## 前沿意義

含水量的反演仰賴冰層電性模型。能模仿晶體訊號的另一種材料結構，會改變單靠極化雷達判讀冰流史與水文的可信區間。

## 先備理論

- 橢球的去極化場與介電混合理論
- Fresnel 邊界條件、複折射率與 Jones 矩陣
- 相位纏繞和欠定逆問題

## 形式系統

```text
εⱼ = h + f d [(1+Nⱼ)εⱼ−Nⱼh]/(εⱼ+Nⱼd)
```

- h 是乾冰的複相對介電常數，d=ε水−h，f 是液態水體積率。
- Nⱼ 是沿橢球主軸 j 的無因次去極化因子，εⱼ 是該方向的有效介電常數。

假設：
- 水體尺寸比波長小，且具有共同形狀與取向。
- 反射圖例採平面界面與垂直入射。

同一體積率可以對應多個主軸折射率，使相位與反射強度同時依賴天線方位。

## 核心理論推導

### 1. 由橢球形狀選定主軸

```text
Nₐ+Nᵦ+N𝒸=1
```

球形的三軸皆為 1/3，理想細針沿長軸趨於 0，另外兩軸各趨於 1/2。將形狀代入各軸的同一混合式，即可產生介電張量。 [1](<https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2025GL120182>)

成立條件：正文第 2 節與圖 1。各水體對齊且形狀相同。

### 2. 解出有效介電常數的物理解

```text
e² + [Nd−h−fd(1+N)]e − hNd(1−f) = 0
```

在式 (4) 同乘分母並移項，所得二次方程對每個主軸各解一次。從 f=0 的乾冰解起連續追蹤，可排除純由代數展開引入的根。 原始碼 mixing_models.wl 內，CP1 的代數式與論文式 (4) 相同；另有作者標為 Bruggeman 的 Ba1，分母為 (1−N)e+Nε水。兩式在 N=0 時一致。 [1](<https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2025GL120182>) [3](<https://doi.org/10.5281/zenodo.18452673>)

成立條件：第 2 節式 (4)。檢查回代原有理式的分母，使用與作者一致的耗散符號。

### 3. 將主軸介電常數帶到界面

```text
rⱼ=(√h−√εⱼ)/(√h+√εⱼ)，Rⱼ=|rⱼ|²
```

沿界面法向入射時，兩個水平主軸各有不同的振幅反射係數。若以分貝畫功率，比值需取 10 log₁₀。 [1](<https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2025GL120182>)

成立條件：第 2.2 節式 (6)、第 3.1 節圖 2。平方根採被動介質分支，介質相對磁導率取 1。

### 4. 把主軸基底旋轉到天線方向

```text
r同=rₐ cos²φ+r𝒸 sin²φ，r交=(rₐ−r𝒸)sinφ cosφ
```

將入射場投影到兩個主軸，分別反射後再投影回收訊天線。同、交極化功率相加可得 |rₐ|²cos²φ+|r𝒸|²sin²φ。 [1](<https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2025GL120182>)

成立條件：圖 2 的 φ 是水平偏振與長軸的方位差。此式採正交理想天線，交極化符號依基底方向而定。

### 5. 由雙程傳播導出相位週期

```text
ΔΦ=2ωz Re(√εₐ−√ε𝒸)/c，Δz₂π=c/[2ν |Re(√εₐ−√ε𝒸)|]
```

兩偏振波數差乘上下行路徑 2z 便得相對相位。兩種微結構若給出相同折射率差，在均勻層內就有相同的相位斜率。 [1](<https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2025GL120182>) [4](<https://tc.copernicus.org/articles/16/1719/2022/>)

成立條件：圖 4 的均勻層比較，忽略軸向隨深度旋轉及額外反射相位。 本式的 Δz 是雙程相位週期；正文式 (20) 的 L 採傳播長度慣例。

### 6. 檢查相位反演的可識別性

```text
δΔn=(∂Δn/∂f)δf+(∂Δn/∂N)δN
```

以導讀的線性化檢驗圖 4。只量得單一相位斜率時，一個純量方程通常容許連續的形狀與含水量組合。加入不同方向的反射功率後可用雅可比矩陣的最小奇異值量化改善。 [1](<https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2025GL120182>)

成立條件：正文第 4 節的物理歧義。導數檢驗限於模型可微的區域。

## 證據與結果

作者圖 2 在 150 MHz、273.15 K 且 f=0.1 的模型中，理想長橢球隨偏振方位變化的反射率範圍約 16 dB，中等伸長的案例約 8 dB。 [1](<https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2025GL120182>)

證據閱讀範圍：full-text
限制：數值依圖中的形狀、方向分布與界面條件而定。

圖 4 以 ε=3.15±0.00177 的兩個晶體主值作基準。作者找到體積率 4.53×10⁻⁵ 的理想長橢球含水模型，可模擬該案例的雙折射相位特徵。 [1](<https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2025GL120182>)

證據閱讀範圍：full-text
限制：這是合成雷達觀測中的對應解。天然冰層的水量與織構仍須獨立觀測約束。

依圖 2 的純水端點 −3.35 dB 反推無耗散介電常數比，再取 f=0.1。以程式庫 Ba1 的方程重算理想、中等與球形的方位極差分別為 15.773、8.239、0 dB，四捨五入後與文中 16、8、0 dB 一致。 [1](<https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2025GL120182>) [3](<https://doi.org/10.5281/zenodo.18452673>)

證據閱讀範圍：full-text
限制：用正文式 (4)／程式庫 CP1，在相同近似下則得 14.939、7.867、0 dB。這項檢查能比較兩套方程對摘要數值的敏感度。缺少實際產圖呼叫與完整材料參數，無法由此判定作者產圖分支。

## 方法

- 先取 f=0 與 f=1 測試混合式端點及複根連續性。
- 逐角度保留複振幅，再轉換為同極化、交極化功率。
- 用獨立冰晶雷達研究對照場址假設、有效深度與觀測幾何。

## 未解問題

- 如何聯合地震波與不同方位雷達量測，辨別晶體方向性及定向融水對雙折射的相對貢獻？（來源提出）[1](<https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2025GL120182>) [4](<https://tc.copernicus.org/articles/16/1719/2022/>)
- 若水體方向呈有限寬度的分布，增加多少個偏振角和頻率能使含水量與形狀對應的兩個靈敏度方向可分辨？（編輯延伸提案）[1](<https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2025GL120182>) [3](<https://doi.org/10.5281/zenodo.18452673>)

## 重現研究設計：用作者的兩個混合公式核對圖 2 的方位極差

輸入：正文式 (4)、(6)、圖 2 的純水反射率 −3.35 dB、三種幾何與 f=0.1，另附 Zenodo 原始 Wolfram 函式庫。

1. 執行 check_reflectivity.py。把乾冰介電常數歸一成 1，並假設兩介質均無耗散。
2. 令 a=10^(−3.35/20)，以 ε水/ε冰=[(1+a)/(1−a)]² 得 27.55964。這一步以圖 2 的端點校準。
3. 對應原始碼 CP1 與 Ba1，分別解有效介電常數，再由 Fresnel 振幅計算 θ=0 與 π/2 的功率極差。
4. 依圖 2 取 Nₐ=0、0.15、1/3，搭配 N𝒸=(1−Nₐ)/2。逐列記錄未取整值，再比對作者四捨五入的極差。

基線：球形混合物在各方位的反射功率相等。

診斷：
- f=0 時同介質界面反射為零，對數軸須另外處理。
- 檢查方位角定義與複數平方根連續性。

交付：
- 兩種方程、三種形狀的已執行極差數值。
- CC BY 4.0 原始函式庫及校驗碼。

計算資源：本站 Python 3 標準函式庫即可核對兩個端點。作者存檔使用 Wolfram Language。
範圍：本站執行 Python 獨立重算兩種混合方程，並以 SHA-256 保存作者的三個函式庫。原存檔提供底層函式，這項檢查採無耗散近似與摘要端點，未執行作者的完整產圖工作流程。
預期用途：CP1 得 14.939、7.867、0 dB。Ba1 得 15.773、8.239、0 dB。兩組中的球形對方位都不敏感。

## 已執行的數值核對

使用原文圖 2 的純水端點與兩條公開混合方程，執行無耗散近似核對。Ba1 得 15.773、8.239、0 dB，CP1 得 14.939、7.867、0 dB。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G03-001/check_reflectivity.py)

## 本機來源材料

材料清單：sources/global-frontier/G03-001/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [4](<https://tc.copernicus.org/articles/16/1719/2022/>) 先讀冰晶織構的野外反演方法，辨認待解釋的觀測量。
- [1](<https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2025GL120182>) 按式 (4)、式 (6)、圖 2、圖 4 檢查另一種微結構能解釋哪些訊號。
- [3](<https://doi.org/10.5281/zenodo.18452673>) 核對 mixing_models.wl 內 Ba1 與 CP1 的精確分母，再以本站程式比較圖 2 的極差。

## 跨學門比較閱讀

- 能登半島抬升之後，三座重力站還剩下多少地下質量訊號？（G03-008）：冰層雷達以介電性質推估液態水，震後重力則用重力變化約束地下質量重新分布。各寫出一對能產生近似訊號的不同模型，再列出能區分它們的額外觀測。

## 參考文獻

[1] Annie H. Cheng, Dustin M. Schroeder 等. Anisotropic Melt Inclusions as a Confounding Signal for Ice-Penetrating Radar Observations. 2026. peer-reviewed. https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2025GL120182
DOI: 10.1029/2025GL120182
查核範圍：核對署名、正文混合公式、反射圖 2、相干相位圖 4 及作者存檔聲明。

[2] Stanford University. Dustin Schroeder — Stanford Profiles. 頁面未標年份. official. https://profiles.stanford.edu/dustin-schroeder
DOI: 未提供
查核範圍：核對研究者的史丹佛隸屬與同題論文編目。

[3] Annie Cheng, Dustin Schroeder, Natalie Wolfenbarger, Riley Shaper, Cassandra Seltzer, Benjamin Hills. Mixing models for "Anisotropic melt inclusions as a confounding signal for ice-penetrating radar observations" (Cheng et al., 2026). 2026. author-archive. https://doi.org/10.5281/zenodo.18452673
DOI: 10.5281/zenodo.18452673
查核範圍：已查核 CC BY 4.0 與三個原始 Wolfram Language 檔案的存檔校驗和。逐式對照 mixing_models.wl 的 Ba1、CP1、EMcoef.wl 的 Fresnel 函式及 birefringence.wl 的雙程相位。

[4] M. Reza Ershadi, Reinhard Drews 等. Polarimetric radar reveals the spatial distribution of ice fabric at domes and divides in East Antarctica. 2022. peer-reviewed. https://tc.copernicus.org/articles/16/1719/2022/
DOI: 10.5194/tc-16-1719-2022
查核範圍：對讀東南極冰穹和冰分水嶺的極化觀測與晶體織構反演。


---

# 柏克萊如何從北落師門兩個塵雲的位置，檢驗微行星碰撞假說？

Testing two dust-producing collisions in the Fomalhaut debris system

學門：E06, E05, P03
機構：University of California, Berkeley (UC Berkeley)
關係：第一作者 Paul Kalas 與合作者 Thomas Esposito 署名加州大學柏克萊分校天文系。柏克萊的作者訪談與論文署名可交叉核對。
機構 ni2026-025：第一作者 Paul Kalas 與合作者 Thomas Esposito 署名加州大學柏克萊分校天文系。柏克萊的作者訪談與論文署名可交叉核對。 [1](<https://doi.org/10.1126/science.adu6266>) [3](<https://news.berkeley.edu/2025/12/18/astronomers-see-fireworks-from-violent-collisions-around-nearby-star/>)
狀態：已執行發現位置、可見角域與塵雲尺度的數值核對
查核：2026-12-01

## 研究問題

兩次發現的方向是否比隨機碰撞預期更接近？使用不同觀測遮罩、投影幾何及訊號門檻，如何改變答案？

哈伯 2023 年的影像在北落師門碎屑盤附近顯出一個新的緊緻光源 cs2，和 2004 年發現的 cs1 在天球上相距約 1.26 角秒。Kalas 等人將兩者解釋為微行星碰撞的塵埃。此案例把影像中可直接定位的現象、軌道共面假設，以及由散射面積回推膨脹速度的模型分成三項可檢驗推論。

## 前沿意義

兩次事件就足以挑戰明亮碰撞塵雲極其罕見的預期，卻不足以獨立決定微行星群的碰撞率。漏檢、視野與塵雲可見壽命都進入觀測選擇函數。

## 先備理論

- 日冕儀、點擴散函數及殘留散斑
- 天球極座標、視差與傾斜圓環的投影
- 光學深度、有效散射截面與條件機率

## 形式系統

```text
s²=ρ₁²+ρ₂²−2ρ₁ρ₂ cos(PA₂−PA₁)，τ≈A/(πR²)
```

- ρ 是相對恆星的角距，PA 為文中由北起算的位置角。s 是兩次發現位置在天球切平面上的角距。
- A 是塵粒總幾何截面的估計量，R 為均勻投影雲半徑，τ 為平均光學深度。

假設：
- 切平面尺度小，位置已相對同一恆星對齊。
- 以幾何截面近似消光，估計速度時採特定起始時刻。

前式只需兩組已發表位置，後式額外仰賴塵粒模型，兩者的誤差來源不同。

## 核心理論推導

### 1. 從天球極座標重算兩次發現的間距

```text
x=ρ sin(PA)，y=ρ cos(PA)，s=√[(Δx)²+(Δy)²]
```

將 cs1 的 12.58″、316.93° 與 cs2 的 12.76″、311.27° 投影到切平面，得 1.2640″。角距本身只差 0.18″，方位差是兩點實際分離的主要來源。 [1](<https://doi.org/10.1126/science.adu6266>) [2](<https://arxiv.org/pdf/2512.15861v1>)

成立條件：作者稿正文的發現位置及圖 1。使用不同曆元的恆星中心相對位置。

### 2. 區分天球投影與盤面距離

```text
s投影[au]=s[arcsec] D[pc]，y盤=y短軸/cos i
```

乘以距離約 7.7 pc 可得約 9.7 au 的投影間距。先將座標旋轉至盤的長、短軸，再對短軸解除傾角壓縮，作者得到兩發現位置在共面模型中相距 23.4 au。 [2](<https://arxiv.org/pdf/2512.15861v1>)

成立條件：正文塵雲位置比較。後半步採用盤面傾角、方位及兩天體共面的假設。

### 3. 以可觀測角域條件化鄰近機率

```text
P(|Δλ|≤8.1° | 可見)=2×8.1°/162°=0.100
```

補充資料將可搜範圍換算成約 162° 盤面經度。以第一位置為中心計算落在相鄰經度內的比例，可以重得作者的幾何估計。 [2](<https://arxiv.org/pdf/2512.15861v1>)

成立條件：補充資料偵測範圍與聚集討論。假定可見角域內均勻，且角窗位於搜尋區內。此值隨選擇函數而變。

### 4. 用散射截面估算光學深度轉折

```text
τ≈A/(πR²)，Rτ≈√(A/π)
```

對 cs1 使用 A≈5×10²² cm²。將截面均攤到圓盤，取 τ=1 得半徑約 1.26×10⁶ km。若塵粒團集、效率依粒徑而變，轉折半徑也會不同。 [2](<https://arxiv.org/pdf/2512.15861v1>)

成立條件：作者稿塵雲膨脹討論。使用 cs1 文獻截面估值，未將其當成 cs2 的實測。

### 5. 從轉折時間換算特徵膨脹速度

```text
v≈Rτ/Δt≈4.997 m/s，Δt=8 yr
```

只要起始半徑遠小於末態半徑，等速膨脹即可由半徑除以時間估平均速度。把初始碰撞時間前移會降低這個估值。 [2](<https://arxiv.org/pdf/2512.15861v1>)

成立條件：正文採用約八年的時間例作尺度估計。實作取一年 365.25 天。

### 6. 將後續微弱候選體的角位移轉成自行

```text
μ候選≈0.110″/(357.7/365.25 yr)≈0.112″/yr
```

若 2024 年的微弱光源是同一目標，將位置差除以時差便能檢查它的移動量級。若訊號來自殘留噪聲，跨年軌跡推論就失去前提。 [2](<https://arxiv.org/pdf/2512.15861v1>)

成立條件：補充資料對 2024 年約 3σ 候選體及約 110 mas 位移的討論。位移與日期均有取位。

## 證據與結果

2023 年有四種資料處理流程在相近位置找回 cs2，訊噪比約 7–9。 [1](<https://doi.org/10.1126/science.adu6266>) [2](<https://arxiv.org/pdf/2512.15861v1>)

證據閱讀範圍：full-text
限制：這些流程處理同一批影像，系統誤差可能相關。2024 年較弱候選體的連結仍具條件性。

公開座標給出 1.2640″ 的投影間距。按作者搜尋角域與均勻假設，可重算 0.100 的條件角窗比例。 [2](<https://arxiv.org/pdf/2512.15861v1>)

證據閱讀範圍：full-text
限制：兩數值描述不同幾何空間。後者無法直接轉成「兩次碰撞源於同一機制」的機率。

## 方法

- 從正文擷取兩次發現的位置與曆元，保留原有的角秒和角度。
- 讀補充資料中四種獨立處理流程、遮罩與注入回收檢查的角色。
- 將純幾何量、對盤面取向敏感的量及塵粒散射模型的量分欄。

## 未解問題

- 後續 HST 或 JWST 觀測能否追蹤塵雲的運動、尺度及亮度演化，進一步檢驗碰撞解釋？（來源提出）[1](<https://doi.org/10.1126/science.adu6266>) [3](<https://news.berkeley.edu/2025/12/18/astronomers-see-fireworks-from-violent-collisions-around-nearby-star/>)
- 若依方位、星距及亮度分層注入合成光源，以回收率取代均勻經度分布後，±8.1° 角窗的條件機率會怎麼改變？（編輯延伸提案）[2](<https://arxiv.org/pdf/2512.15861v1>) [4](<https://mast.stsci.edu/search/ui/#/hst>)

## 重現研究設計：重算兩次發現位置、角域比例與條件膨脹速度

輸入：作者正文與補充資料的兩組天球位置、可搜尋角域、cs1 截面估值及八年例。

1. 下載本站 Python 程式 check_geometry.py。
2. 用 Python 3 執行程式，檢查 cos 函數的輸入已由度換為弧度。
3. 將 1.2640″ 取至小數二位核對發現位置的 1.26″。另記錄角域比例 0.100。
4. 由 cm² 換到 km，再用儒略年換算 m/s，比對作者約 5 m/s 的估值。若要進一步重做影像分析，可到 MAST 按 HST proposal ID 17139 下載曝光檔。

基線：正文發現位置間距約 1.26″，補充資料幾何比例約 10%。

診斷：
- 角位置與天球投影距離須區分。
- 速度估值隨採用的截面平方根成正比，隨膨脹期間成反比。

交付：
- 程式輸出的投影間距及角域比例。
- 光學深度轉折半徑、速度與假設對照。

計算資源：Python 3 標準函式庫，離線可執行。
範圍：已實際重算論文幾何與模型數字。沒有從 HST 曝光檔重做日冕儀資料處理或獨立偵測 cs2。
預期用途：應得 1.2640″、0.100、1,261,566 km、4.997 m/s。

## 已執行的數值核對

已從論文座標重算兩次發現位置相距 1.2640″，角域條件比例為 0.100。cs1 的八年膨脹例給出 4.997 m/s。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G03-002/check_geometry.py)

## 本機來源材料

材料清單：sources/global-frontier/G03-002/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1126/science.adu6266>) 先辨識觀測發現、碰撞解釋與適用的曆元。
- [2](<https://arxiv.org/pdf/2512.15861v1>) 核對正文的兩組位置與補充資料的可見角域、2024 候選體。
- [4](<https://mast.stsci.edu/search/ui/#/hst>) 用計畫編號追查 STIS 原始曝光與校準產品。

## 參考文獻

[1] Paul Kalas, Jason J. Wang, Maxwell A. Millar-Blanchaer, Thomas M. Esposito 等. A second planetesimal collision in the Fomalhaut system. 2025. peer-reviewed. https://doi.org/10.1126/science.adu6266
DOI: 10.1126/science.adu6266
查核範圍：依 2025 年 12 月 18 日線上出版日期登錄，核對作者署名與兩個塵雲的解釋。

[2] Paul Kalas, Jason J. Wang, Maxwell A. Millar-Blanchaer, Thomas M. Esposito 等. A second planetesimal collision in the Fomalhaut system（作者全文與補充材料）. 2025. author-manuscript. https://arxiv.org/pdf/2512.15861v1
DOI: 10.48550/arXiv.2512.15861
查核範圍：核對兩次發現的天球座標、盤面角距、HST 計畫編號、2024 候選體與角域機率。

[3] University of California, Berkeley. Astronomers see fireworks from violent collisions around nearby star. 2025. official. https://news.berkeley.edu/2025/12/18/astronomers-see-fireworks-from-violent-collisions-around-nearby-star/
DOI: 未提供
查核範圍：柏克萊訪問研究團隊，核對機構角色及預定的後續觀測。

[4] Space Telescope Science Institute. MAST — Hubble Space Telescope archive, proposals 17139, 12576, 13037 and 13726. 頁面未標年份. official-archive. https://mast.stsci.edu/search/ui/#/hst
DOI: 未提供
查核範圍：2023–2024 觀測可依計畫 17139 查詢。較早年度的計畫編號來自作者資料可用性段落。本次重算直接使用論文刊載的摘要量。


---

# NIST 如何用單顆鋁離子光鐘建立 5.5×10⁻¹⁹ 的系統不確定度預算？

Auditing the frequency-shift budget of a single aluminum-ion optical clock

學門：X06, P05, M06
機構：National Institute of Standards and Technology (NIST)
關係：第一作者 Mason C. Marshall 與通訊作者 David B. Hume 署名美國國家標準暨技術研究院時間與頻率部門。合作團隊亦包括 JILA 與科羅拉多大學波德分校。
機構 ni2026-335：第一作者 Mason C. Marshall 與通訊作者 David B. Hume 署名美國國家標準暨技術研究院時間與頻率部門。合作團隊亦包括 JILA 與科羅拉多大學波德分校。 [1](<https://journals.aps.org/prl/abstract/10.1103/hb3c-dk28>) [2](<https://arxiv.org/html/2504.13071v1>) [3](<https://www.nist.gov/news-events/news/2025/07/nist-ion-clock-sets-new-record-most-accurate-clock-world>)
狀態：已執行表 I 的頻移加總、刊載精度區間及穩定度外推核對
查核：2026-12-01

## 研究問題

如何從運動、磁場和光場的量測得到各分率頻移，並驗證刊載至有限位數的表 I 能支持多精確的總不確定度？

以一顆鋁離子提供窄線寬鐘躍遷，再用同阱的鎂離子冷卻與讀出。Marshall 等人改善真空、離子阱與雷射穩定度之後，影響頻率的最大項與限制準確度的最大項來自不同機制。從逐項頻移走到最後的不確定度，需要追蹤校正量、相關性和表格取位。

## 前沿意義

在 10⁻¹⁹ 的分率尺度，二階運動效應與局部射頻磁場的估計都進入誤差預算。這裡可以分別檢查對時鐘速率的物理修正，以及比較兩座鐘所需的平均時間。

## 先備理論

- 相對論時間膨脹與受困離子正常模
- 量子邏輯讀出、邊帶冷卻與 Zeeman 分裂
- Allan 變異數與協方差傳播

## 形式系統

```text
y=(ν−ν₀)/ν₀=Σᵢ yᵢ，u²(y)=Σᵢⱼ Cov(yᵢ,yⱼ)
```

- ν₀ 是理想無擾動鐘頻率，yᵢ 是表 I 慣例下各物理效應的帶符號分率頻移。
- u 是標準不確定度。σᵧ(τ) 表示以 τ 為平均時間的 Allan 偏差。

假設：
- 小頻移下採一階可加近似。
- 忽略共變異才可將標準不確定度直接平方和開根。

總頻移決定補償的大小與方向，標準不確定度描述補償後殘留的不確定性。

## 核心理論推導

### 1. 由時間膨脹寫出運動頻移

```text
dτ/dt=√(1−v²/c²)≈1−v²/(2c²)，y運動≈−⟨v²⟩/(2c²)
```

第二階的速度平均始終降低實驗室看到的躍遷頻率。將速度拆成慢速阱模與射頻微運動，可辨認表 I 的兩個動力學來源。 [1](<https://journals.aps.org/prl/abstract/10.1103/hb3c-dk28>) [2](<https://arxiv.org/html/2504.13071v1>)

成立條件：正文表 I、附錄 Secular motion 與 Excess micromotion。非相對論極限，平均跨越運動週期。

### 2. 以邊帶激發約束模態能量

```text
R紅/藍≈n̄/(n̄+1)，n̄≈R/(1−R)
```

弱激發且呈熱分布時，紅邊帶強度按 n 加權，藍邊帶按 n+1 加權。藉各模佔據數、離子參與率與加熱率，可估鐘探測期間的平均動能。導讀公式說明測溫構想，作者另擬合完整邊帶資料。 [2](<https://arxiv.org/html/2504.13071v1>)

成立條件：作者稿附錄 I 與正文圖 2。簡式限於 Lamb–Dicke、弱激發及熱分布，近基態冷卻後需檢驗分布。

### 3. 透過對稱鐘躍遷隔離磁頻移

```text
(ν₊+ν₋)/2≈ν₀+C₂⟨B²⟩，(ν₊−ν₋)/2≈C₁⟨B⟩
```

交替探測對向磁子能階後取平均消去一階磁頻移。二階項保留，因此直流偏壓和射頻磁場的均方值仍須分別量測。 [1](<https://journals.aps.org/prl/abstract/10.1103/hb3c-dk28>) [2](<https://arxiv.org/html/2504.13071v1>)

成立條件：正文表 I 與附錄 II。兩次取樣之間磁場須夠穩定，C₁ 已包含所選躍遷的磁量子數。

### 4. 核對帶符號頻移總和

```text
Σ yᵢ = −6502.84 × 10⁻¹⁹
```

直接使用表 I 的分項數字。二階直流 Zeeman 頻移主導總和，依表列精度取位後得到 −6502.8。若用於回推無擾動頻率，應補回被扣去的量。 [1](<https://journals.aps.org/prl/abstract/10.1103/hb3c-dk28>) [2](<https://arxiv.org/html/2504.13071v1>)

成立條件：表 I 使用分率單位 10⁻¹⁹。採原表號誌，所有只給上限的三列，其中心頻移列為 0。

### 5. 找出表列精度留下的不確定度範圍

```text
u獨立=√(Σuᵢ²)，u相關²=u獨立²+2Σᵢ<ⱼCovᵢⱼ
```

八個明列不確定度的中心值給 5.5627；另三項只刊出小於 1。因此單取表面數字無法精確逆推出 5.5。讓各項在印刷取位半單位內變動並保留三個上限，便可檢驗相容範圍。 [1](<https://journals.aps.org/prl/abstract/10.1103/hb3c-dk28>) [2](<https://arxiv.org/html/2504.13071v1>)

成立條件：表 I，編輯重算的範圍採獨立、最近位取整，單位 10⁻¹⁹。範圍代表取位可能性，沒有信心水準的含義。

### 6. 把頻率穩定度換算成平均時間

```text
σᵧ²(τ)=½⟨(ȳₖ₊₁−ȳₖ)²⟩，τ交會=(3.5×10⁻¹⁶/5.5×10⁻¹⁹)² s
```

圖 1(b) 顯示與鍶鐘比較的穩定度。僅就白頻率噪聲擬合式延伸，統計不穩定度達到所列系統不確定度需約 4.69 天。 [1](<https://journals.aps.org/prl/abstract/10.1103/hb3c-dk28>) [2](<https://arxiv.org/html/2504.13071v1>)

成立條件：圖 1(b) 的 1/√τ 區間。外推假定有效連續平均與相同噪聲律，未計停機、漂移及參考鐘限制。

## 證據與結果

表 I 的有號頻移刊為 −6502.8×10⁻¹⁹，分項重算為 −6502.84×10⁻¹⁹。最大不確定度項是離子世俗運動，列為 3.8×10⁻¹⁹。 [1](<https://journals.aps.org/prl/abstract/10.1103/hb3c-dk28>) [2](<https://arxiv.org/html/2504.13071v1>)

證據閱讀範圍：full-text
限制：重算以表面精度為準。系統總不確定度 5.5×10⁻¹⁹ 是論文公布值，無法由刊出的有限位數唯一還原。

作者用 1 秒探測脈衝實現 3.5×10⁻¹⁶/√(τ/s) 的分率頻率穩定度，並將 ²⁵Mg⁺ 用於 ²⁷Al⁺ 的協同冷卻及量子邏輯讀出。 [1](<https://journals.aps.org/prl/abstract/10.1103/hb3c-dk28>) [2](<https://arxiv.org/html/2504.13071v1>)

證據閱讀範圍：full-text
限制：穩定度描述不同平均時間下的統計起伏。把它外推成絕對準確度，還要評估表 I 的系統效應。

## 方法

- 對照表 I 將頻移數值與不確定度放入不同欄，標記只給上界的項目。
- 用運動模態與直流、交流磁場的量測追蹤主導項，記錄各項是否共用校準。
- 以白頻率噪聲斜率核對 Allan 圖，再與上一代鋁離子鐘的量測條件對照。

## 未解問題

- 作者提出以更穩定的雷射延長探測，或同時量測數顆鋁離子。走向 10⁻¹⁹ 時，低溫環境對運動、背景氣體及黑體輻射三項不確定度能有多大改善？（來源提出）[1](<https://journals.aps.org/prl/abstract/10.1103/hb3c-dk28>) [2](<https://arxiv.org/html/2504.13071v1>)
- 若冷卻光強隨時間變動，同時改變冷卻光 Stark 頻移與模態溫度，分時重複校準能給出多大的共變異界限？（編輯延伸提案）[2](<https://arxiv.org/html/2504.13071v1>)

## 重現研究設計：逐項核對表 I 的總頻移與取位影響

輸入：期刊及作者稿表 I 的八項數值不確定度、三個小於 1 的上限，與圖 1(b) 的白頻率噪聲係數。

1. 下載本站 check_budget.py，再用 Python 3 執行。
2. 先用原號誌加總表 I 的頻移，與論文列出的 −6502.8 比較。
3. 以各分項最末位的半單位估算印刷取位範圍，將三個僅有上限的項容許在 0 至 1 間變動。
4. 在獨立近似下用平方和求得合成值區間，檢查與公布 5.5 取位區間是否相交，再計算白噪聲交會時間。

基線：中心值重算為 −6502.84。八個明列標準不確定度直接平方和開根得 5.5627。

診斷：
- 頻移直接加總，不確定度以平方和處理。
- 零中心頻移和不確定度上限具有不同含義，原表的上限不能一律當成實測零。

交付：
- 帶符號頻移和與刊載精度檢查。
- 取位容許區間、交會時間與假設清單。

計算資源：Python 3 標準函式庫，離線可執行。
範圍：已執行表 I 數值核對。沒有重取鐘頻時間序列、重做模態校準或獨立確認系統不確定度。
預期用途：取位與上限容許範圍約 5.4480 至 5.9365，與作者公布的 5.5 相容。白頻率噪聲外推約 4.687 天。

## 已執行的數值核對

已從表 I 重算 −6502.84×10⁻¹⁹。八項不確定度的中心值平方和開根為 5.5627×10⁻¹⁹，取位和三個上限與公布總值 5.5×10⁻¹⁹ 相容。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G03-003/check_budget.py)

## 本機來源材料

材料清單：sources/global-frontier/G03-003/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [4](<https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.123.033201>) 先了解上一代鋁離子光鐘的穩定度與讀出架構。
- [1](<https://journals.aps.org/prl/abstract/10.1103/hb3c-dk28>) 對照圖 1(b) 的統計平均與表 I 的系統校正。
- [2](<https://arxiv.org/html/2504.13071v1>) 從補充資料跟進有最大不確定度的運動項以及交流磁場量測。

## 跨學門比較閱讀

- 慕尼黑大學與馬普量子光學所｜用兩條氫光譜線求質子半徑，再用第三筆觀測檢驗理論（G03-006）：光鐘和氫原子光譜都要從量測頻率扣除系統偏移。對照 NIST 的不確定度預算與氫光譜的掃描遮罩，辨認校準修正與資料篩選各作用在哪一層。

## 參考文獻

[1] Mason C. Marshall, Daniel A. Rodriguez Castillo, David B. Hume 等. High-Stability Single-Ion Clock with 5.5×10⁻¹⁹ Systematic Uncertainty. 2025. peer-reviewed. https://journals.aps.org/prl/abstract/10.1103/hb3c-dk28
DOI: 10.1103/hb3c-dk28
查核範圍：核對 PRL 135, 033201、發表日期、直接實驗量及表 I。

[2] Mason C. Marshall, David B. Hume 等. High-Stability Single-Ion Clock with 5.5×10⁻¹⁹ Systematic Uncertainty（作者稿與補充推導）. 2025. author-manuscript. https://arxiv.org/html/2504.13071v1
DOI: 10.48550/arXiv.2504.13071
查核範圍：核對署名、圖 1–2、表 I 與附錄 I–V 的運動、磁場及光場校準。

[3] National Institute of Standards and Technology. NIST Ion Clock Sets New Record for Most Accurate Clock in the World. 2025. official. https://www.nist.gov/news-events/news/2025/07/nist-ion-clock-sets-new-record-most-accurate-clock-world
DOI: 未提供
查核範圍：由研究機構訪談核對鋁、鎂離子的角色、光纖參考與團隊分工。

[4] Samuel M. Brewer 等. ²⁷Al⁺ Quantum-Logic Clock with a Systematic Uncertainty below 10⁻¹⁸. 2019. peer-reviewed. https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.123.033201
DOI: 10.1103/PhysRevLett.123.033201
查核範圍：對照前一代鋁鐘的穩定度 1.2×10⁻¹⁵/√(τ/s)。該文另有勘誤，DOI 10.1103/PhysRevLett.131.059901。


---

# 巴黎理工 LadHyX｜柱陣為什麼特別容易把中等長度的纖維推向側面？

Length-selective migration in a tilted pillar array

學門：P01, X03
機構：Institut Polytechnique de Paris
關係：共同作者 Blaise Delmotte 隸屬 LadHyX。École polytechnique 說明該流體力學實驗室由該校、CNRS 與 IP Paris 共同設立。實驗及模擬由 LadHyX、PMMH 等團隊合作完成。

狀態：研究導讀，原始軌跡尚未重算
查核：2026-12-01

## 研究問題

柱距、纖維長度及彎曲時間尺度如何決定單次前端跨柱，進而改變跨越整個陣列後的方向？

把兩條一長一短的柔性纖維送進斜柱陣，兩者都可能近乎沿主流離開。圖 3 的繞柱、脫柱過程解釋了圖 4 的峰值為何出現在中間長度。

## 前沿意義

同一根纖維各段可同時受不同局部流向與固體柱約束。只追蹤質心，會把反覆彎曲和平移後幾乎相同的終點混為一類。

## 先備理論

- Stokes 流與細長體近似
- 不可伸長彈性桿
- 軌跡分箱與抽樣誤差

## 形式系統

```text
χ=L/λ，τᵦγ̇∼ζ⊥γ̇L⁴/B，β=atan2(Δy,Δx)
```

- λ 為柱陣週期，R 為柱半徑，γ̇ 為特徵剪切率。
- β 以主流方向為零點。

假設：
- 低雷諾數、纖維稀薄、單根運動居主導。

幾何參數決定端點能否接觸下一柱，彈黏參數決定接觸前後纖維如何彎曲；兩者共同影響最終輸運。

## 核心理論推導

### 1. 由弧長描述形狀

```text
|∂ₛr|=1，Rₑₑ=|r(L)−r(0)|≤L
```

L 是輪廓長。端點距離在前端纏上柱面時會縮短，可區分幾何彎曲與實際伸長。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12890945/>)

成立條件：忽略軸向伸長。二維投影量到的端距還會受出平面運動影響。

### 2. 比較彎曲與流動時間

```text
τᵦ ∼ ζ⊥L⁴/B，τᵦγ̇ ∼ ζ⊥γ̇L⁴/B
```

長尺度擾動的彎曲力密度約 Br/L⁴；令它平衡黏滯阻力 ζ⊥∂ₜr，便得到四次方的長度敏感性。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12890945/>)

成立條件：此為小振幅的尺度推導。B 為彎曲剛性，ζ⊥ 為單位長度的橫向阻力。

### 3. 沿中心線平衡黏滯力、彎矩和張力

```text
ζ·(∂ₜr−u)≈−B∂ₛ⁴r+∂ₛ(T∂ₛr)+f壁
```

跨過停滯區時，流速沿纖維不均產生張力；前端接觸點改變後，張力可拉動後段脫離原柱。這是讀圖 3 的連續體對照。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12890945/>) [2](<https://arxiv.org/html/2508.19166v1>)

成立條件：局部阻力為教學近似。原作使用離散珠鏈及流場耦合，柱面附近的潤滑阻力與排斥須另行處理。

### 4. 以柱距判讀哪一端可遇到下一根柱

```text
χ=L/λ，ρ=λ/R
```

固定傾角和 ρ，χ 小時纖維在相鄰柱間繞行；在 35° 陣列中，1.3<χ≲2 時，自由端可跨到鄰近流線群。長纖維可同時覆蓋數柱，脫離與繞行又交錯發生。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12890945/>)

成立條件：χ 的作用由該幾何和柔順度觀察得到。接觸機率還取決於初始橫向位置。

### 5. 由晶格位移預測跨柱角度

```text
βjump=35°−atan(λ/2λ)≈8.43°
```

若每隔一柱再次纏繞，柱座標中的一個週期位移為 (2λ,λ)。扣掉其方向與主流的夾角，得到圖 5 連續跨柱的幾何預測，與約 8° 的中段偏轉比較。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12890945/>) [2](<https://arxiv.org/html/2508.19166v1>)

成立條件：兩次跨柱之間需回到等效幾何態，長纖維間歇轉回繞行時不能套用此單一角度。

### 6. 從軌跡換算出口偏轉角

```text
βᵢ=atan2(yᵢ,f−yᵢ,0，xᵢ,f−xᵢ,0)，β̄=Σᵢβᵢ/N
```

將 x 正向選在平均流向；先對各根纖維算角，再對相同長度箱取平均。圖 4A 的分箱寬度為 Δ(L/λ)=0.12。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12890945/>)

成立條件：以入口為座標原點，沿流位移為正。跨柱次數相同也可能因停留時間不同而得到不同角度。

## 證據與結果

圖 4A 在傾角 35°、λ/R=3 的兩套陣列上得到相似的非單調分布。柱距由 30 增至 45 µm，以 L/λ 比較時，中段比兩端有較大的側向偏轉。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12890945/>)

證據閱讀範圍：full-text
限制：長纖維端受到可取得的纖維長度限制。各組長度的軌跡數及誤差不可互換。

圖 4B 的數值結果對各長度平均 50 次。圖 3 把中等長度纖維跨柱時的形狀及張力變化與顯微影像對照。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12890945/>)

證據閱讀範圍：full-text
限制：張力分布取自模擬。顯微影像可驗證形狀與跨柱事件，對張力的比較仍依賴模型。

## 方法

- 黏滯與彈性尺度分析
- 顯微軌跡量測
- 格子波茲曼流場與珠鏈耦合模擬

## 未解問題

- 若保持 L/λ 不變而改變 B，遷移峰的位置與峰寬是否以同一個彈黏參數縮放？可用兩種剛性作交叉預測。（編輯延伸提案）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12890945/>)
- 以入口橫向位置條件化後，單次跨柱機率能否推算多排後的角度分布？若連續兩次跨柱有相關性，獨立事件模型會在哪段長度失效？（編輯延伸提案）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12890945/>)

## 重現研究設計：重建圖 4 的長度與角度關係

輸入：圖 4A、B 與補充影片。逐根原始顯微軌跡需依資料聲明向作者索取。

1. 記錄圖 4A 各符號的 λ、R、傾角與橫軸尺度。
2. 數位化各組平均角和誤差棒，分開保存位圖解析度所引入的讀值誤差。
3. 沿補充影片追蹤可見的個別前端與質心，用固定座標軸分類跨柱和繞行。
4. 在兩個柱距分別比較峰值附近及長短端，以可辨峰寬和可見樣本數描述不確定度。

基線：圖 4A 的兩套幾何與圖 4B 的模擬分開比較。

診斷：
- 長度分箱邊界
- 手動讀圖的像素誤差
- 影片軌跡的選樣偏差

交付：
- 兩種幾何的疊圖與讀值表
- 含時間戳的跨柱事件表

計算資源：繪圖、讀圖與逐格追蹤可用一般 CPU。
範圍：進行圖級驗證時，可估讀公開平均值；計算軌跡變異和多排相關性需要逐根資料。
預期用途：本次核對圖說、來源與原始資料取得條件，保留上述重建步驟供讀者執行。

## 本機來源材料

材料清單：sources/global-frontier/G03-004/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12890945/>) 先讀圖 3 的繞柱順序，再讀圖 4 的長度分箱與角度。方法與資料聲明說明軌跡攝錄及取用條件。
- [2](<https://arxiv.org/html/2508.19166v1>) 對照作者稿對跨柱、流向及終點偏角的定義。比較時保留版本，以期刊版圖號為準。
- [3](<https://www.polytechnique.edu/en/news/new-microfluidic-separation-technique>) 讀 LadHyX 的聯合隸屬與研究人員分工，將 IP Paris 的參與對應到具名作者。
- [4](<https://pubs.rsc.org/en/content/articlehtml/2020/sm/d0sm00390e>) 以早期的數值研究比較彈性纖維的捕捉、滑行與跨柱；讀兩篇作者如何分別用色層距離及出口偏角定義分離效果。
- [5](<https://researchportal.ip-paris.fr/en/publications/a-microfluidic-band-pass-filter-for-flexible-fiber-separation/>) 以機構出版紀錄核對作者、期刊與 DOI，再回到期刊全文核對量測。

## 參考文獻

[1] Zhibo Li, Clément Bielinski, Anke Lindner, Blaise Delmotte, Olivia du Roure. A microfluidic band-pass filter for flexible fiber separation. 2026. peer-reviewed. https://pmc.ncbi.nlm.nih.gov/articles/PMC12890945/
DOI: 10.1073/pnas.2520537123
查核範圍：先讀圖 3 的繞柱順序，再讀圖 4 的長度分箱與角度。方法與資料聲明說明軌跡攝錄及取用條件。

[2] Zhibo Li, Clément Bielinski, Anke Lindner, Blaise Delmotte, Olivia du Roure. A microfluidic band-pass filter for flexible fiber separation (author preprint v1). 2025. preprint. https://arxiv.org/html/2508.19166v1
DOI: 10.48550/arXiv.2508.19166
查核範圍：對照作者稿對跨柱、流向及終點偏角的定義。比較時保留版本，以期刊版圖號為準。

[3] École polytechnique. A new microfluidic separation technique. 2026. official. https://www.polytechnique.edu/en/news/new-microfluidic-separation-technique
DOI: 未提供
查核範圍：讀 LadHyX 的聯合隸屬與研究人員分工，將 IP Paris 的參與對應到具名作者。

[4] Brato Chakrabarti, Charles Gaillard, David Saintillan. Trapping, gliding, vaulting: transport of semiflexible polymers in periodic post arrays. 2020. peer-reviewed. https://pubs.rsc.org/en/content/articlehtml/2020/sm/d0sm00390e
DOI: 10.1039/D0SM00390E
查核範圍：以早期的數值研究比較彈性纖維的捕捉、滑行與跨柱；讀兩篇作者如何分別用色層距離及出口偏角定義分離效果。

[5] Institut Polytechnique de Paris. IP Paris Research Portal — A microfluidic band-pass filter for flexible fiber separation. 2026. official. https://researchportal.ip-paris.fr/en/publications/a-microfluidic-band-pass-filter-for-flexible-fiber-separation/
DOI: 未提供
查核範圍：以機構出版紀錄核對作者、期刊與 DOI，再回到期刊全文核對量測。


---

# 慕尼黑工大｜用一層鑽石量出水樣本每個像素的核磁頻譜

Dipolar fields and spectral inference in widefield NV-NMR microscopy

學門：X06, P02, C04
機構：Technical University of Munich
關係：Briegel、Allert、von Grafenstein、Draeger 與 Bucher 的研究隸屬 TUM 及 Munich Center for Quantum Science and Technology。共同作者 Blümler 來自美因茲大學。
機構 ni2026-083：Briegel、Allert、von Grafenstein、Draeger 與 Bucher 的研究隸屬 TUM 及 Munich Center for Quantum Science and Technology。共同作者 Blümler 來自美因茲大學。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11790880/>) [5](<https://www.tum.de/en/news-and-events/all-news/press-releases/details/a-completely-new-type-of-microscopy-based-on-quantum-sensors>)
狀態：研究導讀，原始影像尚未重算
查核：2026-12-01

## 研究問題

如何從相機逐像素的螢光時間序列辨別水中質子的局部進動頻率，並量化感測層厚度與通道形狀造成的混合？

同一條裝水流道轉彎後，振幅在截面上的對稱性會改變。圖 4 同時展示振幅、相位、頻率及線寬，讓讀者利用四種觀測量辨認幾何、局部磁場與去相干的影響。

## 前沿意義

一個相機像素接收的訊號取決於附近整個磁化體積。將振幅直接換算成質子濃度，會把偶極場的幾何效應寫入濃度圖。

## 先備理論

- 拉莫爾進動與自旋回波
- 傅立葉轉換與複數頻譜
- 磁偶極場與卷積

## 形式系統

```text
fL=γₚB₀/(2π)，Γ=1/(2πT₂*)，S(f)∝eⁱφ/[Γ+i(f₀−f)]
```

- B₀ 為外場，Γ 為式 (1) 的半寬參數，φ 為訊號相位；複數頻譜符號依傅立葉約定。

假設：
- 單一水質子共振，取一個像素內的有效相位及衰減常數。

從峰位換算磁場，從振幅與相位檢查投影幾何；只有在指定線形與場均勻條件下，線寬才對應單一弛豫時間。

## 核心理論推導

### 1. 把質子進動轉換為磁場量尺

```text
fL=(γₚ/2π)B₀，∂ₓfL=(γₚ/2π)∂ₓB₀
```

取 γₚ/2π≈42.58 MHz/T。圖 4d 的場梯度約 6 nT/µm，換算成頻率梯度約 0.26 Hz/µm，這是由作者場梯度換算的量。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11790880/>)

成立條件：樣本為單一水質子共振，局部化學位移及取向變化在此估算忽略。

### 2. 先算一個像素能感應到的偶極場

```text
bₙ=(μ₀/4π)∫ n·[3r̂(r̂·M)−M]r⁻³ dV
```

對通道中的磁化分布積分，r 由源點指向感測點，再對像素內 NV 的深度與位置平均。旋轉通道會改變投影符號和抵銷量。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11790880/>) [3](<https://github.com/KarDB/Micro_NV_NMR>) [4](<https://doi.org/10.1016/j.jmro.2021.100023>)

成立條件：此式適用於感測點在樣本外。實際模擬須指定幾何及感測軸。

### 3. 將磁場波形編碼到感測自旋相位

```text
φNV=γₑ∫ y(t)bₙ(t)dt，Y(f)=∫ y(t) exp(−i2πft) dt
```

微波 π 脈衝翻轉 y(t) 的正負號，在特定頻帶內保留進動磁場。圖 2 的 Rabi 校準可用來辨認各像素的驅動強度差異。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11790880/>)

成立條件：理想切換函數假設脈衝很短。實際讀出需考慮脈衝寬度、控制場不均與螢光偏移。

### 4. 由同步取樣得到低頻拍訊號

```text
exp(i2π fL j/fₛ)=exp[i2π(fL−k fₛ)j/fₛ]
```

tⱼ=j/fₛ 時，相隔整數倍 fₛ 的頻率共用樣本點。圖 3c–e 的約 960 Hz 對應到約 3.56 MHz 的質子進動。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11790880/>)

成立條件：k 的選擇需用時序及已知磁場決定，同一張低頻幅值譜本身不能辨別正負邊帶。

### 5. 由衰減訊號定義線寬

```text
s(t)=A exp(−t/T₂*) exp[i(2πf₀t+φ)]，Γ=1/(2πT₂*)
```

單指數積分得到論文式 (1) 的複數洛侖茲線。吸收線的半高全寬為 2Γ；同時擬合實部及虛部才能保留相位的幾何資訊。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11790880/>)

成立條件：針對無加窗、單共振與單指數衰減。有限讀出長度、溫漂和像素內場梯度都會改變擬合。

## 證據與結果

圖 3 的水樣本在約 3.56 MHz 共振，各像素保留頻譜。在約 10 µm 厚 NV 層的實例中，由通道橫切面得到約 10 µm 空間解析度，第一組量測連同空檔約需 14–16 小時。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11790880/>)

證據閱讀範圍：full-text
限制：解析度對應該感測層與實驗條件。相機像素間距、光學解析度及磁性解析度是不同量。

圖 4b、c 在通道垂直於感測軸時量得非對稱振幅及近似對稱相位；改看斜向流道，可見相位梯度。圖 4d 的頻率梯度對應約 6 nT/µm。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11790880/>)

證據閱讀範圍：full-text
限制：作者以約五分鐘為段修正慢速磁場漂移，提醒不同次量測的振幅與線寬不宜直接比較。

## 方法

- 同步量子讀出 CASR
- 逐像素複數洛侖茲擬合
- 基於幾何網格的磁場正向模擬

## 未解問題

- 固定水量並旋轉同一通道時，聯合擬合振幅與相位，能否獨立辨識 NV 層深度分布和通道至鑽石的間距？可比較兩個參數的擬合相關係數。（編輯延伸提案）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11790880/>) [3](<https://github.com/KarDB/Micro_NV_NMR>)
- 以不同時間分段長度校正 B₀ 漂移，哪一段範圍可以保持圖 4 的空間頻率斜率，同時使線寬對分段方式不敏感？（編輯延伸提案）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11790880/>) [2](<https://zenodo.org/records/13617350>)

## 重現研究設計：由單一觀測區重建頻移及相位截面

輸入：Zenodo v1 主資料及方法、補充說明 7–8；偶極場對照可用作者 Micro_NV_NMR。

1. 核對 ZIP 的 MD5，記錄觀測區、量測時序與像素標定。
2. 先對各時間區段估計共同頻漂，再沿時間軸轉換各像素，以校準訊號建立振幅參考。
3. 依式 (1) 對複數譜擬合，每個像素保留 SNR、殘差、中心頻率、相位及 Γ。
4. 在圖 4 標定截面比較量測和模擬的相位對稱性，改變 SNR 門檻重估頻率斜率。

基線：圖 3c–g 和圖 4b–e 的觀測區、流道角度及色標。

診斷：
- 殘差的空間相關
- 改變 SNR 門檻後的斜率穩定性
- 同一量測不同區段間的頻率偏移

交付：
- 單區域頻率及相位圖
- 記錄校準、頻漂校正與門檻選擇的截面表

計算資源：以分塊處理降低記憶體需求；大型資料建議預留超出 11.1 GB 的解壓空間。
範圍：作者資料與程式已定位。實驗相機時序分析與幾何模擬分別進行。
預期用途：本版核對原文、程式用途與資料版本，示範約 0.26 Hz/µm 的單位換算。

## 本機來源材料

材料清單：sources/global-frontier/G03-005/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC11790880/>) 從圖 3c–g 的單像素頻譜及流道截面，讀至式 (1)、圖 4b–e 與補充說明 7 的分段漂移校正。
- [2](<https://zenodo.org/records/13617350>) 作者的 v1 主量測資料為 11.1 GB，附 MD5 及 CC BY 4.0。資料頁另連結控制軟體 QuPyt。
- [3](<https://github.com/KarDB/Micro_NV_NMR>) 作者公開的 Rust 模擬器以三維幾何計算微米尺度偶極場，可對照圖 4 下排的幾何效應。重跑時應記錄所用提交。
- [4](<https://doi.org/10.1016/j.jmro.2021.100023>) 追溯偶極核投影與樣本幾何如何改變感測視野。先比較柱狀及近平面樣本，再讀主研究旋轉流道的相位結果。
- [5](<https://www.tum.de/en/news-and-events/all-news/press-releases/details/a-completely-new-type-of-microscopy-based-on-quantum-sensors>) 核對 Bucher 團隊與 TUM 自然科學院的關係，再以主文作者隸屬區分美因茲的合作。

## 參考文獻

[1] Karl D. Briegel, Nick R. von Grafenstein, Julia C. Draeger, Peter Blümler, Robin D. Allert, Dominik B. Bucher. Optical widefield nuclear magnetic resonance microscopy. 2025. peer-reviewed. https://pmc.ncbi.nlm.nih.gov/articles/PMC11790880/
DOI: 10.1038/s41467-024-55003-5
查核範圍：從圖 3c–g 的單像素頻譜及流道截面，讀至式 (1)、圖 4b–e 與補充說明 7 的分段漂移校正。

[2] Karl Dustin Briegel, Dominik Benjamin Bucher. Optical widefield nuclear magnetic resonance microscopy — Main data. 2025. open-data. https://zenodo.org/records/13617350
DOI: 10.5281/zenodo.13617350
查核範圍：作者的 v1 主量測資料為 11.1 GB，附 MD5 及 CC BY 4.0。資料頁另連結控制軟體 QuPyt。

[3] KarDB. Micro_NV_NMR. 頁面未標年份. author-code. https://github.com/KarDB/Micro_NV_NMR
DOI: 未提供
查核範圍：作者公開的 Rust 模擬器以三維幾何計算微米尺度偶極場，可對照圖 4 下排的幾何效應。重跑時應記錄所用提交。

[4] Fleming Bruckmaier, Karl D. Briegel, Dominik B. Bucher. Geometry dependence of micron-scale NMR signals on NV-diamond chips. 2021. peer-reviewed. https://doi.org/10.1016/j.jmro.2021.100023
DOI: 10.1016/j.jmro.2021.100023
查核範圍：追溯偶極核投影與樣本幾何如何改變感測視野。先比較柱狀及近平面樣本，再讀主研究旋轉流道的相位結果。

[5] Technical University of Munich. A completely new type of microscopy based on quantum sensors. 2025. official. https://www.tum.de/en/news-and-events/all-news/press-releases/details/a-completely-new-type-of-microscopy-based-on-quantum-sensors
DOI: 未提供
查核範圍：核對 Bucher 團隊與 TUM 自然科學院的關係，再以主文作者隸屬區分美因茲的合作。


---

# 慕尼黑大學與馬普量子光學所｜用兩條氫光譜線求質子半徑，再用第三筆觀測檢驗理論

The 2S–6P hydrogen centroid, the proton radius and a test of bound-state QED

學門：P05, X06, P08
機構：Ludwig-Maximilians-Universität München
關係：主文作者機構列有 Ludwig-Maximilians-Universität München、馬普量子光學所及美因茲大學。實驗在 Garching 的 MPQ 進行，第一作者關於 2S–nP 系列的博士論文在 LMU 完成。
機構 ni2026-105：主文作者機構列有 Ludwig-Maximilians-Universität München、馬普量子光學所及美因茲大學。實驗在 Garching 的 MPQ 進行，第一作者關於 2S–nP 系列的博士論文在 LMU 完成。 [1](<https://doi.org/10.1038/s41586-026-10124-3>) [3](<https://www.mpq.mpg.de/7234174/sub-part-per-trillion-test-of-the-standard-model-with-atomic-hydrogen?c=2342>)
狀態：已重現延伸資料表 3 的掃描數，並核對式 (6)–(8) 的頻率組合
查核：2026-12-01

## 研究問題

兩筆普通氫頻率如何同時辨識里德堡常數與質子半徑？引入緲子氫的獨立半徑後，理論頻率與量測能比到哪一位？

光譜儀直接量得的是各速度組的螢光線形。從線心推得質子半徑，需要先扣除都卜勒位移，再區分精細結構、超精細結構以及有限核尺寸對能階的貢獻。

## 前沿意義

單一躍遷的自然線寬可遠大於欲測的頻移。此處精度的實質來源是速度分辨、系統頻移建模及不同躍遷對核尺寸敏感度的差別。

## 先備理論

- 氫原子束縛態與約化質量
- 精細及超精細結構
- 相關誤差與加權線性擬合

## 形式系統

```text
νc=(ν₁/₂+2ν₃/₂)/3+ΔνHFS，νᵢ−ΔQᵢ≈aᵢR∞+bᵢrₚ²
```

- ν 以 kHz 計，rₚ 是質子均方根電荷半徑。
- mᵣ 為電子與質子約化質量，V 為各修正傳播後的共變異數矩陣。

假設：
- 核尺寸項取首階，光譜頻率已校正實驗條件。

兩條線的權重由能階結構決定，與降低統計變異的反方差加權有不同物理目的。

## 核心理論推導

### 1. 找出能階對常數的兩種尺度

```text
Eₙₗⱼ/h≈−cR∞(mᵣ/mₑ)/n²+Qₙₗⱼ+Kδₗ₀rₚ²/n³
```

第一項來自庫侖束縛。核尺寸效應與原點機率密度成比例，S 態有首階位移。Q 收納相對論及束縛態 QED 修正；K 在此定義為頻率單位的係數。 [1](<https://doi.org/10.1038/s41586-026-10124-3>) [4](<https://arxiv.org/abs/2512.20543>)

成立條件：教學式保留核尺寸首階，用參考常數線性化；精算採主文式 (1)。

### 2. 用躍遷差把兩種依賴分開

```text
a₁₂=(3/4)c mᵣ/mₑ，a₂₆=(2/9)c mᵣ/mₑ；b₁₂=−7K/8，b₂₆=−K/8
```

把上、下能階相減，得到 ν−ΔQ≈aR∞+brₚ²。兩列的 b/a 不同，故可解兩個未知量；以這兩筆本身擬合兩參數後，需第三個獨立約束才可檢驗理論。 [1](<https://doi.org/10.1038/s41586-026-10124-3>) [4](<https://arxiv.org/abs/2512.20543>)

成立條件：在此比較 1S→2S 和 2S→6P 的精細結構重心；兩行的 Q 修正與其誤差需共用一致的理論。

### 3. 在各次掃描外推到零速度

```text
ν₀(v̄)=νₑ+κv̄，Δνₑ=−κ⟨v̄⟩
```

圖 2 把螢光按延遲分入 16 個速度組，先擬合各組的線心，再外推截距。兩個偵測器相同原子束所造成的相關須傳至後續平均。 [1](<https://doi.org/10.1038/s41586-026-10124-3>) [2](<https://zenodo.org/records/15874385>)

成立條件：一階殘餘都卜勒位移與速度線性。光力位移、量子干涉及二階都卜勒要分別建模。

### 4. 以精細結構簡併度形成重心

```text
νc=(ν₁/₂+2ν₃/₂)/3+ΔνHFS
```

2J+1 分別為 2、4，歸一化後成 1/3、2/3。用表 1 的 −132985.25 kHz 改正實驗超精細能階參照，再與式 (8) 比較。 [1](<https://doi.org/10.1038/s41586-026-10124-3>)

成立條件：νⱼ 已包含各自的實驗及反沖修正，不可重複套用表 1 的總修正。

### 5. 檢查相減與加權帶來的誤差差異

```text
Var(ν₃−ν₁)=V₃₃+V₁₁−2V₁₃；Var(wᵀν)=wᵀVw
```

共用頻率基準的誤差會在差值部分抵銷，在重心中保留。表 5 列出不同修正對兩精細結構分量的相關，須逐項處理。 [1](<https://doi.org/10.1038/s41586-026-10124-3>)

成立條件：此式處理輸入頻率的協方差，若超精細修正有不確定度，須另納入。

### 6. 用外部半徑組成理論檢驗

```text
uᵣ≈√(0.48²+0.23²) kHz / νc = 0.7284×10⁻¹²
```

作者以緲子氫半徑、1S–2S 頻率和理論預測 2S–6P。由摘要所列實驗及理論標準誤差合成，得到約 0.7 ppt；這是整個躍遷頻率尺度。 [1](<https://doi.org/10.1038/s41586-026-10124-3>)

成立條件：此為已發表比較的取整數值核對，使用實驗值與預測差的近似獨立誤差。

## 證據與結果

作者得 νc=730690248610.79(48) kHz。本站以印出的式 (4)、(5) 和表 1 得相同中心值；兩線之差為 405164.61 kHz，與式 (6) 的 405164.62 kHz 差 0.01 kHz，符合各輸入末位取整。 [1](<https://doi.org/10.1038/s41586-026-10124-3>)

證據閱讀範圍：full-text
限制：這項運算從已校正的線心出發。要重估 0.48 kHz 的不確定度，仍須擬合所有線形及相關系統位移。

將作者 17 份主分析有效性遮罩按掃描 ID 去重，本地重建延伸資料表 3 的上下偵測器欄，34 格全數相符。上方合計 3155、下方 2861；同一掃描可由兩個偵測器同時讀出。 [1](<https://doi.org/10.1038/s41586-026-10124-3>) [2](<https://zenodo.org/records/15874385>)

證據閱讀範圍：full-text
限制：可重現的是掃描選樣計數。遮罩提供作者已接受的選樣，不含獨立驗證選樣物理依據所需的全部訊號。

作者由兩筆普通氫觀測推得 rₚ=0.8406(15) fm。另以緲子氫的半徑作輸入，得到理論預測 730690248610.79(23) kHz。 [1](<https://doi.org/10.1038/s41586-026-10124-3>)

證據閱讀範圍：full-text
限制：對束縛態 QED 修正的相對檢驗尺度為 0.5 ppm，它的分母與對整個躍遷報告的 0.7 ppt 不同。

## 方法

- 速度分組光譜與零速外推
- 精細結構簡併度加權
- 聯立頻率約束及協方差傳播

## 未解問題

- 若移除線形異常最顯著的高功率組，再完整傳播共用校正的不確定度，零速截距和半徑的聯合區間如何改變？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-026-10124-3>) [2](<https://zenodo.org/records/15874385>)
- 增加第三條普通氫躍遷時，哪組主量子數與角動量能降低 R∞、rₚ² 與未知高階 QED 項的相關，使三參數可辨識？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-026-10124-3>) [4](<https://arxiv.org/abs/2512.20543>)

## 重現研究設計：重現延伸資料表 3，核對精細結構和躍遷中心

輸入：隨附作者 CC BY 4.0 的 17 份分析遮罩及 Python 腳本 check_hydrogen.py；亦接受 Zenodo 原始完整 ZIP。

1. 執行 python3 check_hydrogen.py，以標準函式庫讀取 analysis-masks.zip。
2. 在每組中按 Ch0、Ch1 分別保留 Value=True 的 ScanUID。每次掃描有多個延遲列，同一偵測器須去重。
3. 與延伸資料表 3 的 17 組上下欄逐一比較，任一格不符即由程式回報。
4. 用原文的兩筆已校正頻率做差、加權並套用超精細修正，核對論文取整精度。

基線：17 組計數、式 (6) 精細結構分裂、式 (8) 2S–6P 重心。

診斷：
- 兩個偵測器的 ScanUID 分開計數
- 對照取整造成的 0.01 kHz 差
- 校驗原始下載檔與本站檔案雜湊

交付：
- 17 組上下偵測器掃描數
- 精細結構分裂、躍遷中心與合成相對不確定度

計算資源：Python 3 標準函式庫。相同程式也可傳入原作者約 62 MB 的 ZIP。
範圍：已執行掃描數重現與已發表線心的數值核對。原始螢光線形擬合、系統頻移和半徑聯合反演不在本次實跑範圍。
預期用途：用完整作者檔與本站節錄各執行一次，均得到上方 3155、下方 2861，以及 730690248610.79 kHz。

## 已執行的數值核對

用完整作者檔與本站節錄各執行一次，均得到上方 3155、下方 2861，以及 730690248610.79 kHz。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G03-006/check_hydrogen.py)

## 本機來源材料

材料清單：sources/global-frontier/G03-006/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41586-026-10124-3>) 讀式 (1)、圖 2、表 1 與式 (4)–(9)，再對照延伸資料表 3 的上、下偵測器掃描數。作者全文另見 arXiv:2602.14980。
- [2](<https://zenodo.org/records/15874385>) v1 是速度／延遲分箱後的資料。已核對原始 ZIP 的 MD5，取出 17 份主分析遮罩，以 ScanUID 對延伸資料表 3 逐格核算。
- [3](<https://www.mpq.mpg.de/7234174/sub-part-per-trillion-test-of-the-standard-model-with-atomic-hydrogen?c=2342>) 核對量測團隊與發表日期。作者論文首頁列出 LMU，資料集說明記載實驗在 MPQ Laser Spectroscopy Division 進行。
- [4](<https://arxiv.org/abs/2512.20543>) 閱讀第一作者 LMU 博士論文修訂本，以相向傳播光束、速度分組及單光子線形連接實驗設計與常數約束。
- [5](<https://arxiv.org/html/2602.14980v1>) 在可搜尋的全文對照式 (6)–(8)、延伸資料表 3 完整分組及表 5 的修正相關。

## 跨學門比較閱讀

- NIST 如何用單顆鋁離子光鐘建立 5.5×10⁻¹⁹ 的系統不確定度預算？（G03-003）：光鐘和氫原子光譜都要從量測頻率扣除系統偏移。對照 NIST 的不確定度預算與氫光譜的掃描遮罩，辨認校準修正與資料篩選各作用在哪一層。

## 參考文獻

[1] Lothar Maisenbacher, Vitaly Wirthl, Arthur Matveev, Alexey Grinin, Randolf Pohl, Theodor W. Hänsch, Thomas Udem. Sub-part-per-trillion test of the Standard Model with atomic hydrogen. 2026. peer-reviewed. https://doi.org/10.1038/s41586-026-10124-3
DOI: 10.1038/s41586-026-10124-3
查核範圍：讀式 (1)、圖 2、表 1 與式 (4)–(9)，再對照延伸資料表 3 的上、下偵測器掃描數。作者全文另見 arXiv:2602.14980。

[2] Lothar Maisenbacher. Dataset for the hydrogen 2S-6P transition measurement at MPQ. 2026. open-data. https://zenodo.org/records/15874385
DOI: 10.5281/zenodo.15874385
查核範圍：v1 是速度／延遲分箱後的資料。已核對原始 ZIP 的 MD5，取出 17 份主分析遮罩，以 ScanUID 對延伸資料表 3 逐格核算。

[3] Max Planck Institute of Quantum Optics. Sub-part-per-trillion test of the Standard Model with atomic hydrogen — MPQ publication. 2026. official. https://www.mpq.mpg.de/7234174/sub-part-per-trillion-test-of-the-standard-model-with-atomic-hydrogen?c=2342
DOI: 未提供
查核範圍：核對量測團隊與發表日期。作者論文首頁列出 LMU，資料集說明記載實驗在 MPQ Laser Spectroscopy Division 進行。

[4] Lothar Maisenbacher. Precision spectroscopy of the 2S-nP transitions in atomic hydrogen. 2025. preprint. https://arxiv.org/abs/2512.20543
DOI: 10.48550/arXiv.2512.20543
查核範圍：閱讀第一作者 LMU 博士論文修訂本，以相向傳播光束、速度分組及單光子線形連接實驗設計與常數約束。

[5] Lothar Maisenbacher, Vitaly Wirthl, Arthur Matveev, Alexey Grinin, Randolf Pohl, Theodor W. Hänsch, Thomas Udem. Sub-part-per-trillion test of the Standard Model with atomic hydrogen — author manuscript. 2026. preprint. https://arxiv.org/html/2602.14980v1
DOI: 10.48550/arXiv.2602.14980
查核範圍：在可搜尋的全文對照式 (6)–(8)、延伸資料表 3 完整分組及表 5 的修正相關。


---

# CERN LHCb｜如何從八萬筆擬合產額辨認重子的直接 CP 破壞？

Interference, control modes and CP asymmetry in beauty-baryon decays

學門：P08, M06, M03
機構：European Organization for Nuclear Research (CERN)
關係：本研究由國際 LHCb Collaboration 署名，使用 CERN 大型強子對撞機的質子碰撞資料。CERN 的實驗與研究人員和參與國際團隊共同完成分析。
機構 ni2026-278：本研究由國際 LHCb Collaboration 署名，使用 CERN 大型強子對撞機的質子碰撞資料。CERN 的實驗與研究人員和參與國際團隊共同完成分析。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12310544/>) [3](<https://home.cern/new-piece-matter-antimatter-puzzle/>)
狀態：已核對發表產額的數值組合；事件級質量擬合尚未重作
查核：2026-12-01

## 研究問題

全相空間中的衰變率差能否由弱相位和強相位的干涉解釋？實驗如何量出約百分之一的假不對稱並追蹤其剩餘偏差？

Λᵦ⁰ 和反 Λᵦ⁰ 衰變到互為共軛的四體終態，實驗看到的產額差同時含有產生、偵測與衰變三種效應。用相同可見終態的控制通道扣除前兩者，才能估計衰變機率的真正差異。

## 前沿意義

積分後的整體不對稱可能因不同共振區互相抵銷而縮小。模型必須同時解釋全區 2.45% 以及特定三體質量區約 5.4% 的結果。

## 先備理論

- 複數振幅與對稱變換
- 多體衰變相空間
- 延伸最大概似估計

## 形式系統

```text
Acp=(Γ−Γ̄)/(Γ+Γ̄)，Acp≈Araw,s−Araw,c−ΔAnuis
```

- Γ、Γ̄ 為同一選定區域的粒子及反粒子衰變率。
- ΔAnuis 是信號減控制通道的殘餘產生及偵測不對稱。

假設：
- 控制通道 CP 效應可忽略，儀器校正對應各自的積分區域。

兩振幅干涉提供率差的條件，控制通道把它與初態產生及量測效率的差異分開。

## 核心理論推導

### 1. 寫出兩條衰變路徑

```text
𝒜=a₁ exp[i(δ₁+φ₁)]+a₂ exp[i(δ₂+φ₂)]
```

δ 為強相位，φ 為弱相位。對共軛過程將 φ 反號，強作用末態再散射保留 δ；a 可隨相空間點而變。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12310544/>)

成立條件：選用兩振幅模型展示必要機制。完整四體衰變含多個共振及角動量分量。

### 2. 相減平方模得到干涉條件

```text
|𝒜|²−|𝒜̄|²=−4a₁a₂ sin(δ₁−δ₂) sin(φ₁−φ₂)
```

用 cos(x+y)−cos(x−y)=−2 sin x sin y。若任一相位差為零，兩條路徑在此相空間點不產生直接 CP 不對稱。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12310544/>)

成立條件：振幅相位的符號約定須與粒子減反粒子的順序一致。

### 3. 把物理率差與產額差分開

```text
N±∝(1±A產)(1±A偵)(1±Acp)，Araw=(N₊−N₋)/(N₊+N₋)
```

在窄運動學區，每一因子乘在產額上；取一階得到 Araw≈A產+A偵+Acp。寬區域要以實際樣本的運動量分布平均。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12310544/>)

成立條件：小不對稱的一階展開。積分時信號與控制通道的效率分布可能有差異。

### 4. 用控制通道扣除儀器與產生偏差

```text
Acp≈Araw,s−Araw,c−ΔAnuis
```

Λᵦ⁰→Λc⁺π⁻ 接續 Λc⁺→pK⁻π⁺，與信號共享末態粒子。公開信號產額 41840、38850 導出 3.70554%；控制通道 1.25%、殘差 0.01 個百分點，得 2.44554%。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12310544/>) [2](<https://arxiv.org/html/2503.16954v1>)

成立條件：控制通道本徵 CP 差忽略。四捨五入後的產額是擬合輸出，不能當成沒有背景的 Poisson 計數器。

### 5. 比較整體及局部顯著度

```text
Z近似=|Acp|/√(σ統²+σ系²)，AΩ=∫Ω(Γ′−Γ̄′)dΦ / ∫Ω(Γ′+Γ̄′)dΦ
```

用報告的誤差作常態核對，整體得 5.20，三體共振區得 5.96。區域不對稱為區內率差和總率的比值；表 1 的切選用不同不變質量定義，可有事件重疊。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12310544/>)

成立條件：顯著度式只使用已發表的誤差分量，不含逐事件概似。重疊區域須有協方差方可聯合擬合。

## 證據與結果

作者以約 9 fb⁻¹ 的資料，對 Λᵦ⁰→pK⁻π⁺π⁻ 與共軛通道量得全相空間 Acp=(2.45±0.46±0.10)%，與零差 5.2 個標準差。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12310544/>)

證據閱讀範圍：full-text
限制：兩個誤差依序是統計及系統。不對稱特指這一終態的衰變率，不能直接換成其他重子的 CP 差。

表 1 的 m(pπ⁺π⁻)<2.7 GeV/c² 區域量得 (5.4±0.9±0.1)%，作者報告 6.0σ。圖 3 顯示該區質量分布及擬合。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12310544/>)

證據閱讀範圍：full-text
限制：這個切選含一組激發核子共振，無法單從表 1 唯一反演每一共振的強相位。

## 方法

- 共軛衰變質量譜聯合比較
- 同終態控制通道校正
- 共振區域切分與統計誤差傳播

## 未解問題

- 能否在兩個共振重疊的區域以角分布矩一併約束強相位，區分干涉抵銷及小弱振幅造成的全區稀釋？（編輯延伸提案）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12310544/>) [2](<https://arxiv.org/html/2503.16954v1>)
- 控制通道在高動量、低統計區若有未建模的電荷依賴效率，可否利用磁極反轉與獨立採集年度作交叉驗證，量出剩餘偏差的上限？（編輯延伸提案）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12310544/>) [4](<https://doi.org/10.1103/PhysRevD.111.092004>)

## 重現研究設計：由發表產額及誤差核對全區與局部結果

輸入：附帶的 check_baryon.py，內含主文信號擬合產額、控制通道校正和表 1 指定區域的數值。

1. 執行 python3 check_baryon.py，逐項核對其輸入值與論文圖 2 後方的產額段落。
2. 從 N 和 N̄ 求正負號固定的原始率差，計算時保留完整精度。
3. 扣除控制通道與剩餘偏差，與已刊中心值比較。
4. 分開對整體與三體區做高斯近似，並檢查取整後與報告之顯著度一致。

基線：全區 2.45% 和 5.2σ；三體共振區 5.4% 和 6.0σ。

診斷：
- 校正量以百分點相減
- 兩區結果分列以避免重複計數
- 檢查取整誤差

交付：
- 原始及校正後的百分比
- 兩區誤差合成和近似顯著度

計算資源：Python 3 標準函式庫，無外部依賴。
範圍：這是作者公開擬合產額的數值核對。完整事件級重擬合另需合作組分析資料、效率校正與內部軟體。
預期用途：本版實跑得到全區 2.44554%、Z≈5.2045 和局部 Z≈5.9633。

## 已執行的數值核對

本版實跑得到全區 2.44554%、Z≈5.2045 和局部 Z≈5.9633。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G03-007/check_baryon.py)

## 本機來源材料

材料清單：sources/global-frontier/G03-007/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC12310544/>) 核對圖 2 的粒子與反粒子擬合產額、控制通道校正，及表 1、圖 3 的三體共振區。資料與程式聲明列出請求條件。
- [2](<https://arxiv.org/html/2503.16954v1>) 固定在首版作者稿，逐項查信號產額、1.25% 控制通道及 0.01% 殘餘偏差的相減順序。
- [3](<https://home.cern/new-piece-matter-antimatter-puzzle/>) 原公告與 7 月 16 日更新列明 LHCb、CERN 的實驗場址，以及論文由預印本轉為期刊出版的時間。
- [4](<https://doi.org/10.1103/PhysRevD.111.092004>) 比較同組在雙體末態的 invariant-mass fit 及 instrumental asymmetries 章節。雙體研究的率差不能直接用作本四體信號的校正。

## 參考文獻

[1] LHCb Collaboration. Observation of charge–parity symmetry breaking in baryon decays. 2025. peer-reviewed. https://pmc.ncbi.nlm.nih.gov/articles/PMC12310544/
DOI: 10.1038/s41586-025-09119-3
查核範圍：核對圖 2 的粒子與反粒子擬合產額、控制通道校正，及表 1、圖 3 的三體共振區。資料與程式聲明列出請求條件。

[2] LHCb Collaboration. Observation of charge-parity symmetry breaking in baryon decays (author preprint v1). 2025. preprint. https://arxiv.org/html/2503.16954v1
DOI: 10.48550/arXiv.2503.16954
查核範圍：固定在首版作者稿，逐項查信號產額、1.25% 控制通道及 0.01% 殘餘偏差的相減順序。

[3] CERN. A new piece in the matter–antimatter puzzle. 2025. official. https://home.cern/new-piece-matter-antimatter-puzzle/
DOI: 未提供
查核範圍：原公告與 7 月 16 日更新列明 LHCb、CERN 的實驗場址，以及論文由預印本轉為期刊出版的時間。

[4] LHCb Collaboration. Measurement of CP asymmetries in Λᵦ⁰ → p h⁻ decays. 2025. peer-reviewed. https://doi.org/10.1103/PhysRevD.111.092004
DOI: 10.1103/PhysRevD.111.092004
查核範圍：比較同組在雙體末態的 invariant-mass fit 及 instrumental asymmetries 章節。雙體研究的率差不能直接用作本四體信號的校正。


---

# 能登半島抬升之後，三座重力站還剩下多少地下質量訊號？

Separating uplift and mass redistribution in Noto earthquake gravimetry

學門：E02, X06, M06
機構：The University of Tokyo (UTokyo)
關係：第一作者 Yoshiyuki Tanaka 署名東京大學地球行星科學專攻，合作者亦來自該校地震研究所。東京大學的研究計畫目錄另列此文與 DOI。
機構 ni2026-016：第一作者 Yoshiyuki Tanaka 署名東京大學地球行星科學專攻，合作者亦來自該校地震研究所。東京大學的研究計畫目錄另列此文與 DOI。 [1](<https://link.springer.com/article/10.1186/s40623-025-02153-5>) [2](<https://www.katori-project.t.u-tokyo.ac.jp/achievement.html>)
狀態：研究導讀，已執行局部數值核對
查核：2026-12-01

## 研究問題

在同一套斷層參數下，地表形變與重力殘差能否區分剪切錯動、裂縫張開與地下水儲量變化？

2023 年 5 月能登地震前後，靠近震央的 SZHK 站上升 18 公分，重力下降 47 微伽。將地面抬升造成的幾何效應扣掉後，大部分訊號消失，留下約 −10 微伽。這個差值讓研究者能用不同於 GNSS 位移的資料檢驗地下源模型。

## 前沿意義

重力同時響應觀測高度及質量重新分布。可用的精密站很少，聯合估計對各類觀測給予的權重，會實際改變模型較偏好的深度與體積。

## 先備理論

- 自由空間重力梯度與無限平板引力
- GNSS 三分量位移與彈性半空間
- 含異質誤差的反演與模型辨識

## 形式系統

```text
rᵢ = Δgᵢ − (ΓFA + 2πGρ) Δhᵢ
```

- 上升為正，Δg＝震後減震前，1 μGal＝10⁻⁸ m s⁻²。
- ΓFA 是自由空間梯度，ρ 是布格平板的假設密度。

假設：
- 站點鄰近地表近似平板，採定密度；短距離高程改變可線性化。

r 同時包含地下質量變化、未建模的水文及觀測誤差，需交叉參照 GNSS 和站點水文。

## 核心理論推導

### 1. 先估上升造成的變化

```text
ΔgFA ≈ (−3.086 μGal/cm) Δh
```

SZHK 的 +18 cm 對應約 −55.55 μGal。觀測儀遠離地心會降低讀數。 [1](<https://link.springer.com/article/10.1186/s40623-025-02153-5>)

成立條件：以局部自由空間梯度近似小幅高程改變。

### 2. 計入抬升岩層的自引力

```text
ΓB = 2πGρ ≈ +1.006 μGal/cm
```

對垂直方向積分平板引力，代入 ρ＝2400 kg/m³，單位換算後與自由空間項相加。 [1](<https://link.springer.com/article/10.1186/s40623-025-02153-5>)

成立條件：平板沿水平延展，常密度近似忽略站旁地形與側向變化。

### 3. 逐站抵消高程項

```text
rSZHK = −47 − (−2.080)×18 ≈ −9.57 μGal
```

同一係數乘以其餘兩站 2 與 3 cm 的抬升，三站都能用表列精度核對。 [1](<https://link.springer.com/article/10.1186/s40623-025-02153-5>)

成立條件：重力以微伽、高度以公分輸入，未先將梯度捨入。

### 4. 分組比較兩種觀測

```text
Qgroup² = χ²GNSS/(3N) + χ²g，Qobs² = (χ²GNSS+χ²g)/(3N+1)
```

每個標準化殘差平方構成 χ²；對 N＝9 站的三分量先取平均，再與單一精密重力觀測相加，會提高該重力站相對權重。 [1](<https://link.springer.com/article/10.1186/s40623-025-02153-5>)

成立條件：沿用作者的 GNSS 誤差模型與 SZHK 重力精度，另兩站不代入此主要反演。

### 5. 將不可辨識量寫成線性組合

```text
δd ≈ Jslip δs + Jopen δv + Jwater δw
```

若兩列源靈敏度方向接近，有限觀測下的體積與水儲量可互相補償。可用跨時段 GNSS 與震源沿深度遷移檢驗源位置。 [1](<https://link.springer.com/article/10.1186/s40623-025-02153-5>) [3](<https://doi.org/10.1038/s41598-023-35459-z>) [4](<https://doi.org/10.1029/2023GL106023>)

成立條件：此式為導讀的局部線性化；各源項必須先計算獨立的前向響應。

## 證據與結果

表 2 三站以公開高度及定密度梯度重算後分別為 −9.568、−11.841、−0.761 μGal，取整後重現 SZHK、SZMS 與 SZOT 三個表列值。 [1](<https://link.springer.com/article/10.1186/s40623-025-02153-5>)

證據閱讀範圍：full-text
限制：三個值是表格層級核算。作者指出 SZMS 與 SZOT 的相對重力誤差約 10–20 μGal，限制單站判讀。

表 4 考察水文效應。作者以降水驅動的一維未飽和地下水模型估計，震前 3 月至震後 5 月的重力改變約為 −2.5 至 −0.5 μGal，並討論額外裂縫張開的可能。 [1](<https://link.springer.com/article/10.1186/s40623-025-02153-5>)

證據閱讀範圍：full-text
限制：另有未直接量測的地下水位變化。作者估計孔隙率 0.38 時，水位若下降 40 公分亦可解釋約 −6 μGal；這項替代解釋尚缺現地水位證據。

## 方法

- 將震前、震後的絕對與相對重力量測對齊 GNSS 高程。
- 用自由空間梯度與布格平板分解高度項，另查地下水與降水模型。
- 以相同資料比較純剪切與加入張開源的 GNSS／重力聯合目標函數。

## 未解問題

- SZHK 站在 3 月到 5 月期間的地下水位是否實際下降逾 40 公分，足以解釋約 −6 μGal 的殘差？（來源提出）[1](<https://link.springer.com/article/10.1186/s40623-025-02153-5>)
- 若依 GNSS 站方向保留共變異數，並輪流拿掉最近站，同一張開源仍能改善重力與留出站的預測嗎？（編輯延伸提案）[1](<https://link.springer.com/article/10.1186/s40623-025-02153-5>) [3](<https://doi.org/10.1038/s41598-023-35459-z>)

## 重現研究設計：以三站抬升量重算布格修正後的重力變化

輸入：論文表 2 的三組 Δg、Δh、r，及本頁封存的 check_gravity.py。

1. 記錄表 2 的單位、測站名與差分方向。
2. 以 2πGρ 換算每公分的平板貢獻，再加自由空間梯度。
3. 執行 python3 check_gravity.py，對未捨入結果逐站比對。
4. 只在最後取整，另外比較誤差約 2 μGal 的 SZHK 與其餘站可解析的訊號。

基線：論文表 2 三站分別為 −10、−12、−1 μGal。

診斷：
- 交換高度正負號會讓首站殘差大幅偏離。
- 檢查 cm 與 m 的換算，以及 μGal 與 m s⁻² 的 10⁸ 倍。

交付：
- 逐站殘差與論文表列值。
- 可重跑的 Python 標準函式庫腳本。

計算資源：一般電腦數秒內可完成。
範圍：已執行並核對表 2；斷層聯合反演和地面量測尚未重做。
預期用途：以同一套梯度和密度使三站各自回到表列精度。

## 已執行的數值核對

以三座測站的實測高程、重力變化核算論文表 2，三個整數殘差均吻合。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G03-008/check_gravity.py)

## 本機來源材料

材料清單：sources/global-frontier/G03-008/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [3](<https://doi.org/10.1038/s41598-023-35459-z>) 先建立震群之前的形變時間序列與可能源深度。
- [1](<https://link.springer.com/article/10.1186/s40623-025-02153-5>) 從表 2 獨立重算變化，再看表 4 和作者選擇的聯合權重。
- [4](<https://doi.org/10.1029/2023GL106023>) 用震源遷移方向檢視重力模型容許的地下源位置。

## 跨學門比較閱讀

- 史丹佛的冰層雷達模型如何區分晶體織構與定向融水？（G03-001）：冰層雷達以介電性質推估液態水，震後重力則用重力變化約束地下質量重新分布。各寫出一對能產生近似訊號的不同模型，再列出能區分它們的額外觀測。

## 參考文獻

[1] Yoshiyuki Tanaka 等. A possibility of fluid migration due to the 2023 M6.5 Noto Peninsula earthquake suggested from precise gravity measurements. 2025. peer-reviewed. https://link.springer.com/article/10.1186/s40623-025-02153-5
DOI: 10.1186/s40623-025-02153-5
查核範圍：表 2、表 4、模型權重與作者署名。

[2] 東京大学 KATORI 計畫. Optical Lattice Clocks Project – Achievements. 頁面未標年份. official. https://www.katori-project.t.u-tokyo.ac.jp/achievement.html
DOI: 未提供
查核範圍：2025.3 的研究成果欄列全體作者、篇名與 DOI。

[3] Takuya Nishimura 等. Episodic transient deformation revealed by the analysis of multiple GNSS networks in the Noto Peninsula, central Japan. 2023. peer-reviewed. https://doi.org/10.1038/s41598-023-35459-z
DOI: 10.1038/s41598-023-35459-z
查核範圍：多套 GNSS 網的非定常位移與震群期間源模型。

[4] Keisuke Yoshida 等. Updip Fluid Flow in the Crust of the Northeastern Noto Peninsula, Japan, Triggered the 2023 Mw 6.2 Suzu Earthquake During Swarm Activity. 2023. peer-reviewed. https://doi.org/10.1029/2023GL106023
DOI: 10.1029/2023GL106023
查核範圍：同一事件採矩震級 Mw 6.2；原文依震源重定位與遷移估計流體作用。


---

# 絕緣鈦尖晶石的線性比熱與動態自旋，能否來自同一個隨機單態？

Testing a frustrated random-singlet interpretation in insulating spinel titanates

學門：P07, P04, C03
機構：The University of Osaka (UOsaka)
關係：第一作者 Noriaki Hanasaki 任職大阪大學物理系。大阪大學理學研究科與共同作者公開說明比熱、核磁共振、中子及緲子實驗的分工。
機構 ni2026-094：第一作者 Noriaki Hanasaki 任職大阪大學物理系。大阪大學理學研究科與共同作者公開說明比熱、核磁共振、中子及緲子實驗的分工。 [1](<https://doi.org/10.1073/pnas.2517926123>) [2](<https://www.sci.osaka-u.ac.jp/ja/wp-content/uploads/2020/08/pr_hanasaki-2.pdf>)
狀態：研究導讀，尚未重現
查核：2026-12-01

## 研究問題

交換作用強度的局部分散，能否同時解釋低溫比熱中的線性項與存在到 0.3 K 的自旋漲落？

Mg 取代部分 Ti 後，鈦尖晶石的平均晶格保持立方形，局部的 Ti–Ti 距離卻分化。研究者以熱容追查低能激發，再用兩種時間尺度不同的磁性探針，判斷未能配對的自旋在亞開爾文溫度是否仍在變動。

## 前沿意義

少數雜質、許多微弱束縛的自旋對，或相互作用的集體激發，都可能留下低溫熱容。結構、熱與動力學三種觀測給這些解釋施加不同限制。

## 先備理論

- 四面體幾何受挫與交換作用
- 自旋二聚體配分函數及低溫熱容
- NMR 與 μSR 的不同頻率視窗

## 形式系統

```text
H = Σ⟨ij⟩ Jᵢⱼ Sᵢ·Sⱼ；Cmag(T,H)/T ≈ γ(H)+a(H)T
```

- Sᵢ 為 Ti³⁺ 局域自旋，Jᵢⱼ 隨鍵長與局部環境改變。
- γ 是磁性比熱除以溫度後的低溫截距。

假設：
- 第一式為解釋模型。低溫展開限於論文高場擬合的溫區與已估計的晶格背景。

弱交換鍵提供低能尺度。測得截距本身並不能惟一決定有效自旋網路。

## 核心理論推導

### 1. 清點磁性離子

```text
n₃+n₄=2−x，3n₃+4n₄=8−2(1+x) ⇒ n₃=2−3x，n₄=2x
```

x＝0.25 對應每化學式名義上 1.25 個 Ti³⁺、0.50 個 Ti⁴⁺。這給出自旋數目的化學上限。 [1](<https://doi.org/10.1073/pnas.2517926123>) [3](<https://link.aps.org/accepted/10.1103/PhysRevB.98.134443>)

成立條件：假設 Mg²⁺、O²⁻、化學計量氧與 Ti³⁺／Ti⁴⁺ 兩種價態。

### 2. 強交換鍵形成單態

```text
S₁·S₂=[S(S+1)−3/2]/2 ⇒ E₀=−3J/4，E₁=J/4
```

一對自旋二分之一的反鐵磁鍵有能隙 J。兩種局域鍵距可造成不同交換尺度。 [1](<https://doi.org/10.1073/pnas.2517926123>) [3](<https://link.aps.org/accepted/10.1103/PhysRevB.98.134443>)

成立條件：單一二聚體、J>0、零磁場；未含鄰近鍵與自旋軌道耦合。

### 3. 從局域能隙推導低溫權重

```text
ZJ = 1+3e⁻ˣ，CJ/kB = 3x²e⁻ˣ/(1+3e⁻ˣ)²，x=J/(kBT)
```

把單態設為零能，再對 ln Z 微分。若 P(J) 在零附近有有限權重，代換 J＝xkBT 使 ∫P(J)CJ dJ 得到線性 T 尺度。 [1](<https://doi.org/10.1073/pnas.2517926123>)

成立條件：為導讀的獨立二聚體極限。強場會分裂三重態，本文高場截距的絕對值需要更完整模型。

### 4. 界定聲子背景

```text
Cphonon ≈ βT³，β ≤ Cp(9.9 K)/(9.9 K)³ ≈ 0.153 mJ mol⁻¹ K⁻⁴
```

代入論文約 148 mJ mol⁻¹ K⁻¹ 的熱容，以磁熱容非負給 β 上限，避免直接把整段熱容視作可扣掉的晶格基線。 [1](<https://doi.org/10.1073/pnas.2517926123>)

成立條件：9.9 K 附近採 Debye 低溫近似，其他成分為非負。

### 5. 用頻率窗檢驗自旋是否運動

```text
λ(B) ∝ ∫₀∞ ⟨S⊥(t)S⊥(0)⟩ cos(γμBt) dt
```

縱向磁場改變緲子取樣頻率。比較飽和溫區的場依賴與靜態隨機場解耦預期，再和 NMR 結果對讀。 [1](<https://doi.org/10.1073/pnas.2517926123>) [2](<https://www.sci.osaka-u.ac.jp/ja/wp-content/uploads/2020/08/pr_hanasaki-2.pdf>)

成立條件：弱耦合、平穩近似。多個緲子停駐位置與分布寬的時間尺度可改變線形。

## 證據與結果

圖 2B 在 x＝0.25、12.5 T 的樣品，報告 Cmag/T 截距約 4.0 ± 0.1 mJ mol⁻¹ K⁻²。 [1](<https://doi.org/10.1073/pnas.2517926123>)

證據閱讀範圍：full-text
限制：數值依賴因磁場、聲子與擬合窗所作的分解；絕緣樣品的線性比熱項可由磁激發產生。

局部結構可用四面體 Ti 位移的「二進二出」圖像描述。低溫緲子量測至 0.3 K 仍支持自旋有動態成分，作者用受挫的隨機單態及未成對自旋解釋多探針結果。 [1](<https://doi.org/10.1073/pnas.2517926123>) [3](<https://link.aps.org/accepted/10.1103/PhysRevB.98.134443>)

證據閱讀範圍：full-text
限制：結構位移遵守局域規則；其空間相關長度、自旋對的分布與完整基態波函數仍需不同量測限制。

## 方法

- 用中子對分布函數與晶格平均對稱性區分短程、長程結構。
- 對不同外場的熱容估計晶格背景，在強磁場檢查低溫截距。
- 對照核磁共振與縱場緲子緩和，檢驗靜止矩與緩慢漲落。

## 未解問題

- 若在不同 Mg 濃度固定相同的聲子背景推估策略，γ 的變化會更接近未配對自旋數量，還是極弱交換鍵的譜重？（編輯延伸提案）[1](<https://doi.org/10.1073/pnas.2517926123>) [3](<https://link.aps.org/accepted/10.1103/PhysRevB.98.134443>)
- 能否用單一組局域相關時間分布同時預測 NMR 與 μSR 的場依賴，並在保留溫區外檢驗其適用性？（編輯延伸提案）[1](<https://doi.org/10.1073/pnas.2517926123>)

## 重現研究設計：從圖 2 限制低溫熱容截距

輸入：作者圖 2 的場別與溫度、晶格熱容估計說明、μSR 場與溫度曲線。

1. 擷取各場的點位並保存圖像座標校正及擷取誤差。
2. 以 9.9 K 的總熱容限制 β 範圍，建立 Cmag/T 對 T 的曲線。
3. 固定外場依序改變最低與最高擬合溫度，估計截距與區間。
4. 將可接受的截距範圍對照不同場與 μSR 低溫弛豫，記錄無法分辨的基態解釋。

基線：在作者 12.5 T 的條件比較圖 2B 的截距。

診斷：
- 驗證每莫耳化學式與每莫耳自旋的正規化。
- 逐一報告背景 β 的系統誤差與圖像取值的差異。

交付：
- 擬合窗、β 與截距的敏感度表。
- 附場標記的 Cmag/T 重畫圖及殘差。

計算資源：筆電即可分析圖像讀值；回到儀器時序需原始量熱與緲子計數。
範圍：已核對作者發表的結果與方法；此篇未執行圖像取點及聯合擬合。
預期用途：量化聲子上限和擬合窗對線性項的影響，定位不同探針可共同檢驗的溫區。

## 本機來源材料

材料清單：sources/global-frontier/G03-009/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [3](<https://link.aps.org/accepted/10.1103/PhysRevB.98.134443>) 先從局域鍵長圖辨識結構冰規則。
- [1](<https://doi.org/10.1073/pnas.2517926123>) 重算聲子上限，再對照高場熱容和低溫緲子結果。
- [4](<https://doi.org/10.1073/pnas.2601573123>) 使用更正後的作者表追查資料及合作者。

## 參考文獻

[1] Noriaki Hanasaki 等. Frustrated random-singlet state with ice-type structural fluctuation in spinel titanates. 2025. peer-reviewed. https://doi.org/10.1073/pnas.2517926123
DOI: 10.1073/pnas.2517926123
查核範圍：2025 年 12 月 30 日先行刊出，編入 2026 年第 123 卷。核對圖 2 低溫比熱及文中 μSR 結果。

[2] 大阪大学理学研究科 等. 大阪大学理学研究科・スピネルチタン酸化物のフラストレートしたランダムシングレット状態. 2026. official. https://www.sci.osaka-u.ac.jp/ja/wp-content/uploads/2020/08/pr_hanasaki-2.pdf
DOI: 未提供
查核範圍：2026 年 1 月 19 日校方發布的實驗說明、作者與期刊資訊。

[3] S. Torigoe 等. Nanoscale ice-type structural fluctuation in spinel titanates. 2018. peer-reviewed. https://link.aps.org/accepted/10.1103/PhysRevB.98.134443
DOI: 10.1103/PhysRevB.98.134443
查核範圍：作者接收稿 Fig. 1 及 PDF、EXAFS 對局域 Ti 位移的限制。

[4] PNAS 與原作者. Correction for Hanasaki et al., Frustrated random-singlet state with ice-type structural fluctuation in spinel titanates. 2026. publisher-correction. https://doi.org/10.1073/pnas.2601573123
DOI: 10.1073/pnas.2601573123
查核範圍：校勘 Takehito Nakano 的署名，以更正後的拼寫索引。


---

# 七層 MnBi₂Te₄ 的霍爾平台，如何分辨表層與內層的自旋重排？

Surface and bulk spin reorientation in antiferromagnetic quantum Hall transport

學門：P07, P05, X06
機構：Tsinghua University
關係：共同第一作者 Zichen Lian、Yongchao Wang 與通訊作者 Jinsong Zhang、Yayu Wang 署名北京清華大學物理系。本文由清華與中國人民大學等單位合作。
機構 ni2026-008：共同第一作者 Zichen Lian、Yongchao Wang 與通訊作者 Jinsong Zhang、Yayu Wang 署名北京清華大學物理系。本文由清華與中國人民大學等單位合作。 [1](<https://www.nature.com/articles/s41586-025-08860-z>) [2](<https://www.tsinghua.edu.cn/en/info/1418/14802.htm>)
狀態：研究導讀，尚未重現
查核：2026-12-01

## 研究問題

什麼樣的端點交換與各向異性能在七層元件產生兩階段自旋傾轉？導電資料究竟對層別磁矩給了多少限制？

把七個磁性七原子層疊成元件後，MnBi₂Te₄ 的上下表面可以處在不同環境。研究藉雙方向磁場與閘極電壓追蹤霍爾量子化的變化，再問一端受到氧化鋁覆層影響的反鐵磁鏈，能否解釋七層樣品出現的兩個分離轉折。

## 前沿意義

均勻、奇數層反鐵磁鏈原本預測一次主要傾轉。實驗中額外轉折與面內場增強量子化，都能拿來排除一部分端點參數與磁序圖像。

## 先備理論

- 二維導電張量、量子異常霍爾效應
- 反鐵磁交換、易軸各向異性與 Zeeman 能
- 熱活化輸運與亞穩態能量極小化

## 形式系統

```text
U/(μ₀Ms) = (HJ/2)Σjᵢcos(θᵢ−θᵢ₊₁) − (HK/2)Σkᵢcos²θᵢ − Σ(Hz cosθᵢ + Hx sinθᵢ)
```

- θᵢ 相對層法線 z；相鄰層的 j₁、j₆ 分別為 Jb、Jt，第七層的 k₇＝Kt，其他係數為 1。
- 層間求和有六項，層內與磁場求和各有七項。

假設：
- 每一層以固定長度的共面宏觀磁矩近似；忽略層內磁疇與空間不均勻。

端點交換決定表層磁矩是否與內部一起轉動。能量的局部極小解可與輸運轉折場對照。

## 核心理論推導

### 1. 由量測求導電張量

```text
σxx = ρxx/(ρxx²+ρyx²)，|σxy| = |ρyx|/(ρxx²+ρyx²)
```

反演反對稱的二維霍爾電阻率張量。在 ρxx 很小且 |ρyx|→h/e² 時，|σxy| 接近 e²/h。 [1](<https://www.nature.com/articles/s41586-025-08860-z>) [4](<https://doi.org/10.1126/science.aax8156>)

成立條件：假設面內縱向近似各向同性，幾何校正已將電阻換為方塊電阻率。

### 2. 計算奇數層低場磁矩

```text
Mz/Ms = Σᵢcosθᵢ = 4−3 = 1
```

沿 z 軸交替排列的七層鏈兩端同向。低場每層獨立計數可作數值程式的起始檢查。 [3](<https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41586-025-08860-z/MediaObjects/41586_2025_8860_MOESM1_ESM.pdf>)

成立條件：各層磁化強度相同、單疇、θ 為 0 或 π。

### 3. 讓一個端點與其餘各層分開

```text
ΔUexchange/(μ₀Ms) = (HJ/2)(Jt−1)cos(θ₆−θ₇)
```

改變末端鍵會移動第七層轉動的代價。再改 Kt 可測試端層更偏好 z 軸的影響。 [3](<https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41586-025-08860-z/MediaObjects/41586_2025_8860_MOESM1_ESM.pdf>)

成立條件：僅改末端鍵的式子保持其餘角度不變；得到新平衡時需重新極小化所有角度。

### 4. 追蹤穩定分支

```text
∂U/∂θᵢ=0，λmin(∂²U/∂θᵢ∂θⱼ)>0
```

每一個場值尋找多組局部極小，再用前一場值的解繼續掃描。比較總能量、磁化與不同分支，可分辨能階交叉與局部失穩。 [3](<https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41586-025-08860-z/MediaObjects/41586_2025_8860_MOESM1_ESM.pdf>)

成立條件：假設準靜態共同面內轉動；忽略熱激發躍遷和有限掃場速率。

### 5. 由溫度掃描取活化尺度

```text
d ln σxx/d(1/T) = −Δ/(2kB)
```

在啟動行為的溫區擬合直線，再於不同面內場比較斜率。和 Mz 的轉折對讀可檢驗輸運對磁序的敏感度。 [1](<https://www.nature.com/articles/s41586-025-08860-z>) [2](<https://www.tsinghua.edu.cn/en/info/1418/14802.htm>)

成立條件：依費米能階位於能隙附近的熱活化模型；跳躍導電與並聯通道可使低溫斜率偏離。

## 證據與結果

作者觀察到適當面內場可擴大七層元件的量子異常霍爾平台，並提高特定場區的輸運活化能隙。 [1](<https://www.nature.com/articles/s41586-025-08860-z>) [2](<https://www.tsinghua.edu.cn/en/info/1418/14802.htm>)

證據閱讀範圍：full-text
限制：輸運給出宏觀導電響應。將一個轉折指派給特定表面磁矩需要額外模型。

補充資料圖 S6b 的理想七層鏈只顯示整體傾轉。圖 S7 在 μ₀HJ＝5.14 T、HK＝0.3HJ、Jb＝1、Kt＝5 時，Jt≤0.3 的掃描出現兩個分離的傾轉。 [3](<https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41586-025-08860-z/MediaObjects/41586_2025_8860_MOESM1_ESM.pdf>)

證據閱讀範圍：full-text
限制：0.3 是這組參數掃描的模型條件；圖中並未獨立量出表層交換常數。

## 方法

- 由同一閘極及溫度下的縱、橫向電阻識別低耗散量子化區域。
- 分別掃描垂直與面內磁場，保留掃場歷史，檢視轉折及活化能。
- 以補充資料 C 節的開邊界七自旋能量，比較均勻端點與不對稱端點。

## 未解問題

- 若同一總磁化曲線可由多組 Jt、Kt 產生，哪些面內場與閘極掃描能區分這些解？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-025-08860-z>) [3](<https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41586-025-08860-z/MediaObjects/41586_2025_8860_MOESM1_ESM.pdf>)
- 若對同一元件取得局域磁性成像，兩個輸運轉折是否分別伴隨表面及內部磁矩的傾轉？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-025-08860-z>) [2](<https://www.tsinghua.edu.cn/en/info/1418/14802.htm>) [3](<https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41586-025-08860-z/MediaObjects/41586_2025_8860_MOESM1_ESM.pdf>)

## 重現研究設計：重建補充圖 S6、S7 的七層能量分支

輸入：補充資料 C 節公式、圖 S6–S8 的 HJ、HK、Jb、Jt、Kt 與外場方向。

1. 先設所有端點係數為 1，從交錯磁化與多組擾動角度出發。
2. 在固定 Hz 上極小化 U，計算 Hessian 和 Mz，排除不穩定駐點。
3. 用圖 S7 的 Jt 網格與 Kt＝5 重做升降場掃描，同時保存最低能量解與延續分支。
4. 把表層角度、內層角度、dMz/dHz 的變化對到 S6、S7 的轉折，另做面內場敏感度。

基線：以圖 S6b 的均勻七層和 S7 的端點掃描做兩種基線。

診斷：
- 將角度統一為弧度，確保端點只含一個交換鄰居。
- 縮小場步並增加初態，確認第二個轉折並非求解器跳枝。

交付：
- 逐層 θᵢ 與場值的分支表。
- 端點耦合與轉折場圖、不同初態的穩定性比較。

計算資源：七變數非線性最佳化可在一般筆電執行。
範圍：已核對模型、參數與作者輸運解釋；本篇未重跑自旋鏈或元件電性量測。
預期用途：可重建均勻七層與不對稱端點的磁響應差異，並標示與實驗資料仍有歧義的區域。

## 本機來源材料

材料清單：sources/global-frontier/G03-010/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [4](<https://doi.org/10.1126/science.aax8156>) 比較早期薄片的量子化量測與新元件的參數範圍。
- [3](<https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41586-025-08860-z/MediaObjects/41586_2025_8860_MOESM1_ESM.pdf>) 先獨立推得理想鏈 Mz，再逐項檢查 S6、S7 的模型假設。
- [1](<https://www.nature.com/articles/s41586-025-08860-z>) 將模型得到的自旋重排與輸運平台對照。

## 參考文獻

[1] Zichen Lian、Yongchao Wang 等. Antiferromagnetic quantum anomalous Hall effect under spin flips and flops. 2025. peer-reviewed. https://www.nature.com/articles/s41586-025-08860-z
DOI: 10.1038/s41586-025-08860-z
查核範圍：研究七個七原子層的器件。核對輸運量、磁場控制與活化能討論。

[2] Tsinghua University. Quantum Anomalous Hall effect in an Antiferromagnetic Topological Insulator. 2025. official. https://www.tsinghua.edu.cn/en/info/1418/14802.htm
DOI: 未提供
查核範圍：校方原始圖解與論文出處，包含面內場、元件結構與磁序控制。

[3] Zichen Lian 等. Supplementary Information for Antiferromagnetic quantum anomalous Hall effect under spin flips and flops. 2025. publisher-supplement. https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41586-025-08860-z/MediaObjects/41586_2025_8860_MOESM1_ESM.pdf
DOI: 未提供
查核範圍：核對作者署名、C 節七層能量式、S6 的對稱端點、S7–S9 的參數與面內場掃描。

[4] Yujun Deng 等. Quantum anomalous Hall effect in intrinsic magnetic topological insulator MnBi₂Te₄. 2020. peer-reviewed. https://doi.org/10.1126/science.aax8156
DOI: 10.1126/science.aax8156
查核範圍：原始輸運實驗的材料、奇數層薄片及量子化電阻基準。


---

# 二十九座城市的綠地覆蓋差異，為何小於估計的降溫服務差異？

Reconstructing urban greenspace cooling disparities from spatial coefficients and city means

學門：X04, E03, M06
機構：Peking University (PKU)
關係：共同第一作者 Shuliang Ren、Zhou Huang 署名北京大學遙感與地理信息系統研究所等單位，Huang 為通訊作者。北京大學時空感知實驗室公開研究說明。
機構 ni2026-006：共同第一作者 Shuliang Ren、Zhou Huang 署名北京大學遙感與地理信息系統研究所等單位，Huang 為通訊作者。北京大學時空感知實驗室公開研究說明。 [1](<https://doi.org/10.1038/s42949-026-00438-6>) [2](<https://3slab.pku.edu.cn/info/1028/3265.htm>)
狀態：研究導讀，已執行局部數值核對
查核：2026-12-01

## 研究問題

在城市邊界及統計單位固定時，綠覆率與局部效率的共變異，會放大還是縮小降溫服務的離散程度？已公開的圖 1 彙整表能重算幾個跨城統計量？

相同面積的綠地在不同街區未必對應相同的極端高溫變化。研究者將 29 個中國城市劃成 1 公里格網，分別估計綠覆率、局部降溫效率與兩者乘積，再查各城之間、同一城內各地以及居民之間的差距。

## 前沿意義

由相同的衛星觀測推出規劃意義，需跨越三層尺度，分別是地表溫度的事件頻率、格網尺度的回歸關聯，以及以居住人口估計的受益分布。每次加總都可能改變排名。

## 先備理論

- 核加權最小平方法與局部共線性
- 遙測地表溫度及熱事件門檻
- 加權變異數與空間單元尺度問題

## 形式系統

```text
CCᵢ = GACᵢ |β̂green(uᵢ,vᵢ)|，CVw(x) = √[Σwᵢ(xᵢ−μw)²/Σwᵢ] / μw
```

- GAC 是綠覆率（0 到 1），CE＝|β̂green| 為每單位覆蓋率對應的熱事件數變化尺度。
- w 可取等權格網或居住人口，μw＝Σwᵢxᵢ/Σwᵢ。跨城市核算另列樣本及母體標準差。

假設：
- 空間迴歸採高斯權重核與選定頻寬，城市格網與人口須對齊。

綠覆率及效率的空間共變異可改變其乘積的分布；估計反映空間關聯，個人暴露仍需移動軌跡資訊。

## 核心理論推導

### 1. 先定義觀測量

```text
EHIᵢ = Σt 1[Lday,ᵢt > Qday,0.9] + Σt 1[Lnight,ᵢt > Qnight,0.9]
```

以同城歷史日、夜地表溫度分布各定第 90 百分位，累計 2020 年超標次數。 [1](<https://doi.org/10.1038/s42949-026-00438-6>)

成立條件：依論文採 2002–2022 參考期；日夜可在同一日各貢獻一次。

### 2. 在每個格網估局部斜率

```text
∂β (y−Xβ)ᵀWᵢ(y−Xβ)=0 ⇒ β̂ᵢ=(XᵀWᵢX)⁻¹XᵀWᵢy
```

由式 1、2 的加權常態方程得到局部係數。近鄰對該格網的熱環境估計權重較高。 [1](<https://doi.org/10.1038/s42949-026-00438-6>)

成立條件：設計矩陣需在當地有足夠秩；頻寬與都市邊界均會影響近鄰。

### 3. 把覆蓋關聯轉成服務量

```text
CEᵢ=|β̂green,ᵢ|，CCᵢ=CEᵢGACᵢ
```

式 3、4 先取局部負斜率的大小，再乘上該格實際綠覆率。相同 GAC 仍可有不同 CC。 [1](<https://doi.org/10.1038/s42949-026-00438-6>) [3](<https://github.com/renshuliang-hh/Green-Cooling-Inequity-in-China-s-Major-Cities/tree/875c4e782610ac51f55b8d2f14d4c7395212b573>)

成立條件：衛星熱事件及模型共變數固定。轉用其他地點前應檢查綠地係數符號。

### 4. 先乘後平均留下共變異

```text
mean(CC) = mean(CE)mean(GAC)+cov₀(CE,GAC)
```

把兩個變數分解成平均加偏差後展開，可得均勻覆蓋與局部高效率是否重疊。 [1](<https://doi.org/10.1038/s42949-026-00438-6>) [4](<https://raw.githubusercontent.com/renshuliang-hh/Green-Cooling-Inequity-in-China-s-Major-Cities/875c4e782610ac51f55b8d2f14d4c7395212b573/data/01_fig1_city_summary/city_means.csv>)

成立條件：同一城市、同一格網集合與等權母體共變異。換權重須同步改平均與共變異。

### 5. 明確列出標準差分母

```text
CV₁ = √[Σ(xc−x̄)²/(n−1)]/x̄；CV₀ = CV₁√[(n−1)/n]
```

由作者城市平均表逐欄計算 n＝29 的跨城變異。覆蓋率單位採比例或百分比會抵消，樣本分母則會影響最後一位。 [1](<https://doi.org/10.1038/s42949-026-00438-6>) [4](<https://raw.githubusercontent.com/renshuliang-hh/Green-Cooling-Inequity-in-China-s-Major-Cities/875c4e782610ac51f55b8d2f14d4c7395212b573/data/01_fig1_city_summary/city_means.csv>) [3](<https://github.com/renshuliang-hh/Green-Cooling-Inequity-in-China-s-Major-Cities/tree/875c4e782610ac51f55b8d2f14d4c7395212b573>)

成立條件：各城等權且平均非零；這一步無法還原人口加權或各城內部 CV。

## 證據與結果

論文圖 1b 正文列出跨城 CV 為 0.24、0.56、0.72。從作者公開的 29 城平均表採樣本標準差重算，依序得到 0.242155、0.555967、0.726174。末項取兩位小數為 0.73，與正文相差 0.01。 [1](<https://doi.org/10.1038/s42949-026-00438-6>) [4](<https://raw.githubusercontent.com/renshuliang-hh/Green-Cooling-Inequity-in-China-s-Major-Cities/875c4e782610ac51f55b8d2f14d4c7395212b573/data/01_fig1_city_summary/city_means.csv>) [3](<https://github.com/renshuliang-hh/Green-Cooling-Inequity-in-China-s-Major-Cities/tree/875c4e782610ac51f55b8d2f14d4c7395212b573>)

證據閱讀範圍：full-text
限制：改採母體標準差得到 0.237944、0.546297、0.713544，亦未同時吻合三項。城市等權平均綠覆率 29.897%，正文為 30.08%；現有檔案不足以確定差異原因。

圖 2a 對各城內部分別計算後再跨城平均。綠覆率與降溫容量的空間 CV 分別約 0.53、0.60，以居住人口加權後約 0.59、0.66。 從作者 WorldPop 彙整表實算分別為 0.531820、0.595647、0.588161、0.658729，四項均吻合正文精度。 [1](<https://doi.org/10.1038/s42949-026-00438-6>) [5](<https://raw.githubusercontent.com/renshuliang-hh/Green-Cooling-Inequity-in-China-s-Major-Cities/875c4e782610ac51f55b8d2f14d4c7395212b573/data/02_fig2_cv/city_cv_results_worldpop.csv>)

證據閱讀範圍：full-text
限制：這組數字描述城市內部格網。單一城市平均值抹去了城內異質性，圖 1 資料表無法獨立推出圖 2。

## 方法

- 對每個城市分別建立日／夜高溫門檻，計算 2020 年每格超標次數。
- 用高斯核的地理加權回歸，以局部綠覆率斜率及其乘積估算效率、容量。
- 在不同空間層級及人口權重下比較 CV，並用作者固定版本城市表測試可重算性。

## 未解問題

- 若將居住人口換成通勤及季節遷徙的逐時位置，哪些人口群的降溫受益差距會改變？（來源提出）[1](<https://doi.org/10.1038/s42949-026-00438-6>)
- 若以同一批格網、同一城市遮罩重建城市表，再檢查綠地代理變數、缺值與分母，能否定位容量 CV 的 0.01 差異？（編輯延伸提案）[1](<https://doi.org/10.1038/s42949-026-00438-6>) [4](<https://raw.githubusercontent.com/renshuliang-hh/Green-Cooling-Inequity-in-China-s-Major-Cities/875c4e782610ac51f55b8d2f14d4c7395212b573/data/01_fig1_city_summary/city_means.csv>) [3](<https://github.com/renshuliang-hh/Green-Cooling-Inequity-in-China-s-Major-Cities/tree/875c4e782610ac51f55b8d2f14d4c7395212b573>)

## 重現研究設計：分別核算圖 1b 的跨城 CV 與圖 2a 的城內 CV 平均

輸入：作者的 city_means.csv 與 city_cv_results_worldpop.csv（各 29 城）、Apache 2.0 授權和 check_city_cv.py。

1. 下載資料表和腳本到同一資料夾，執行 python3 check_city_cv.py。
2. 由腳本核對 SHA-256、記錄數與城市名稱唯一性，再讀取 Coverage、Coefficient、Capacity。
3. 分別用樣本與母體標準差計算跨城 CV，除以相同的城市等權平均。
4. 只在最後取小數兩位，比對圖 1b 正文；保留容量差異並列出平均覆蓋率。
5. 用第二個表中已計算的格網等權與人口加權 CV，各自對 29 城取平均，核對圖 2a 正文的四個值。

基線：正文列 0.24、0.56、0.72 與平均覆蓋率 30.08%。 圖 2a 則列空間 0.53、0.60 與人口加權 0.59、0.66。

診斷：
- 確認沒有乘以人口或城市面積。
- 將樣本改為母體分母，驗證結果之比為 √(28/29)。

交付：
- 兩份作者城市表、校驗碼與圖 2a 四個均值。
- 三欄均值、兩種 CV、逐項判讀的可重跑腳本。

計算資源：Python 3 標準函式庫即可離線執行。
範圍：已重算圖 1b 兩個吻合的樣本 CV 及一個末位差異，並由已彙整的圖 2 數據重現四個發表均值。公開庫未含 GWR 擬合程式及原始處理資料，本次未重做遙測前處理與局部迴歸。
預期用途：讀者可驗證跨城離散程度由覆蓋率至容量逐步升高，並定位不能照正文精度重算之處。

## 已執行的數值核對

重算 29 城市的跨城變異係數與綠覆率均值。樣本 CV 的前兩項吻合，容量 0.726174 與正文 0.72 有末位差異。 另外重現圖 2a 四項跨城平均的城內 CV。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G03-011/check_city_cv.py)

## 本機來源材料

材料清單：sources/global-frontier/G03-011/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s42949-026-00438-6>) 先讀圖 1b、2a 圖說，界定每個統計量針對哪一層樣本。
- [3](<https://github.com/renshuliang-hh/Green-Cooling-Inequity-in-China-s-Major-Cities/tree/875c4e782610ac51f55b8d2f14d4c7395212b573>) 從作者 README 確認公開資料起點，再檢查圖表程式與欄名。
- [4](<https://raw.githubusercontent.com/renshuliang-hh/Green-Cooling-Inequity-in-China-s-Major-Cities/875c4e782610ac51f55b8d2f14d4c7395212b573/data/01_fig1_city_summary/city_means.csv>) 親自計算城市間的均值與 CV，同時保留不一致的末位。
- [5](<https://raw.githubusercontent.com/renshuliang-hh/Green-Cooling-Inequity-in-China-s-Major-Cities/875c4e782610ac51f55b8d2f14d4c7395212b573/data/02_fig2_cv/city_cv_results_worldpop.csv>) 對同城格網 CV 的 29 個值取平均，驗證圖 2a 並比較兩張圖使用的統計單位。

## 參考文獻

[1] Shuliang Ren、Zhou Huang 等. Beyond inequality to inequity: rethinking spatial and population disparities in green cooling effects across China’s major cities. 2026. peer-reviewed. https://doi.org/10.1038/s42949-026-00438-6
DOI: 10.1038/s42949-026-00438-6
查核範圍：方法式 1–4、圖 1b、圖 2a 及個人移動／尺度限制。

[2] 北京大學時空感知實驗室. 学术成果丨绿地一样多，降温服务就一样公平吗？. 2026. official. https://3slab.pku.edu.cn/info/1028/3265.htm
DOI: 未提供
查核範圍：研究團隊的校方成果說明及論文出版資訊。

[3] Shuliang Ren 等. Data and Code for Green Cooling Inequity in China’s Major Cities. 2026. author-repository. https://github.com/renshuliang-hh/Green-Cooling-Inequity-in-China-s-Major-Cities/tree/875c4e782610ac51f55b8d2f14d4c7395212b573
DOI: 未提供
查核範圍：固定 Git 提交的圖表程式與資料字典。README 說明公開內容由格網層級估計值開始。

[4] Shuliang Ren 等. Figure 1 city-level means: Coverage, Coefficient, Capacity. 2026. author-data. https://raw.githubusercontent.com/renshuliang-hh/Green-Cooling-Inequity-in-China-s-Major-Cities/875c4e782610ac51f55b8d2f14d4c7395212b573/data/01_fig1_city_summary/city_means.csv
DOI: 未提供
查核範圍：已讀取全部 29 列，核對三項跨城 CV 與摘要表精度，並保存 SHA-256。

[5] Shuliang Ren 等. Figure 2 WorldPop within-city spatial and population-weighted coefficients of variation. 2026. author-data. https://raw.githubusercontent.com/renshuliang-hh/Green-Cooling-Inequity-in-China-s-Major-Cities/875c4e782610ac51f55b8d2f14d4c7395212b573/data/02_fig2_cv/city_cv_results_worldpop.csv
DOI: 未提供
查核範圍：作者固定版本的 29 城內部格網等權與人口加權 CV。已自此表重算圖 2a 四項正文均值。


---

# 三維掛谷集合為何一定有三維？從細管聯集推到豪斯多夫維度

From a shaded-tube volume bound to the three-dimensional Kakeya theorem

學門：M01, M04, M08
機構：紐約大學 Courant 研究所／英屬哥倫比亞大學
關係：依紐約大學對 2025 年原稿的公告，王虹當時任教於 NYU Courant，Joshua Zahl 任教於英屬哥倫比亞大學。兩人合著原證明。2026 年簡化證明另有合著者 Larry Guth。
機構 ni2026-097：依紐約大學對 2025 年原稿的公告，王虹當時任教於 NYU Courant，Joshua Zahl 任教於英屬哥倫比亞大學。兩人合著原證明。2026 年簡化證明另有合著者 Larry Guth。 [4](<https://math.nyu.edu/dynamic/news/84/>) [1](<https://arxiv.org/html/2502.17655v1>)
機構 ni2026-144：依紐約大學對 2025 年原稿的公告，王虹當時任教於 NYU Courant，Joshua Zahl 任教於英屬哥倫比亞大學。兩人合著原證明。2026 年簡化證明另有合著者 Larry Guth。 [4](<https://math.nyu.edu/dynamic/news/84/>) [1](<https://arxiv.org/html/2502.17655v1>)
狀態：已核對原稿定理 1.1、1.2 與 2026 年簡化證明版本
查核：2026-12-01

## 研究問題

若每個方向都有一條線段，不同方向的線段能共用多少空間？固定尺度與允許混合尺度覆蓋時，需要哪些不同的論證？

將每個方向的一條單位線段加粗後，所有細管的體積和是常數量級，聯集卻可能因重疊而極小。王虹與 Joshua Zahl 證明，只要控制細管在長方體內的聚集，聯集體積的損失就能壓到任意小的尺度指數。這個估計讓人從有限尺度讀出三維掛谷集合的維度。

## 前沿意義

困難在中間尺度。不同的粗管可以高度重疊，每根粗管內被細管實際佔據的部分又十分稀疏。原稿發展凸集的不聚集估計與跨尺度歸納，將先前要求黏著結構的三維結果推廣至一般掛谷集合。

## 先備理論

- 球面上的分離網與覆蓋數
- 勒貝格測度、豪斯多夫內容與盒維度
- 調和分析中的尺度歸納與重疊計數

## 形式系統

```text
|⋃ Y(T)| ≥ δ^ε λ^K Σ |T|
```

- δ 是單位長細管的半徑尺度。λ 是每根管內保留的最小體積比例。
- ε 可任取正數，K=K(ε)>1 隨之選定。| · | 在此表示三維體積。

假設：
- 在單位球內，任一 a×b×2 長方體最多容納 100abδ⁻² 根細管。取 δ 足夠小，Y(T) 是 T 中可測的子集。

即使各根細管只保留一定密度，聯集仍有體積下界。δ 與 λ 的損失分別控制觀察尺度與保留比例。

## 核心理論推導

### 1. 先計算總體積，再問哪些部分重疊

```text
Nδ ≍ δ⁻²，|T| ≍ δ²，因此 Σ|T| ≍ 1
```

在方向球面取最大分離網，每個半徑 δ 的球冠佔面積約 δ²。在空間中每個方向取一條單位線段，其 δ 鄰域的體積也約為 δ²。兩者相乘消去尺度。 [1](<https://arxiv.org/html/2502.17655v1>)

成立條件：方向可視為無向。局部化與固定比例縮放只改變常數。

### 2. 把聯集大小寫成重數的問題

```text
m(x)=Σ 1_T(x)，|⋃T| ≥ (∫m)² / ∫m²
```

在聯集上對 m 與常數 1 用柯西–施瓦茨不等式。分子是總管體積的平方，分母是兩兩交集體積的總和，集中重疊使此初步下界變弱。 [1](<https://arxiv.org/html/2502.17655v1>)

成立條件：這一步提供診斷，尚未得到原稿定理的尺度指數。

### 3. 由方向分離轉成可檢查的幾何條件

```text
# {T ⊂ R} ≤ 100abδ⁻²，R 的邊長為 a、b、2
```

一條單位線段要留在細長方體內，兩個短軸限制其方向的投影。將允許方向分片並以 δ 球冠計數，即得管數隨 ab 降低。定理 1.2 讓滿足這一條件的更一般管族也可使用下界。 [1](<https://arxiv.org/html/2502.17655v1>)

成立條件：管長、管徑與單位球採原稿慣例。長方體容納的是整根管。

### 4. 標出證明中真正需要的分析輸入

```text
|Y(T)| ≥ λ|T| ⇒ |⋃Y(T)| ≥ δ^ε λ^K Σ|T|
```

引用原稿定理 1.2。作者將粗尺度的重疊與每根粗管內的細尺度填充一併控制。第 1.3 節由命題 1.8 出發，藉命題 1.6、1.7 的迭代得到定理 1.9。這是體積估計所倚賴的長篇論證。 [1](<https://arxiv.org/html/2502.17655v1>) [2](<https://arxiv.org/abs/2210.09581>)

成立條件：先選 ε，再選 K 與 δ 的上限。一般排列無法假定每個中間尺度都黏著。

### 5. 用同一尺度的覆蓋讀出盒維度

```text
λ=1 ⇒ |Kδ| ≳ δ^ε；Nδ(K) ≳ δ^(−3+ε)
```

全部細管都位於集合的 δ 鄰域 Kδ。若 N 個半徑 δ 球覆蓋 K，將它們擴大常數倍後就覆蓋 Kδ，故 Nδ³ 必須至少達到體積下界。對任意 ε 取下極限，得到盒維度 3。 [1](<https://arxiv.org/html/2502.17655v1>)

成立條件：K 為緊集合。這一步只處理等半徑的球。

### 6. 允許球半徑不同，取得豪斯多夫維度

```text
δⱼ=2⁻ʲ，λⱼ ≳ (1+j)⁻²；nⱼ δⱼˢ ≳ δⱼ^(s−3+ε)/(1+j)^C
```

把任意細球覆蓋按半徑分箱。每條線段至少在一個箱中有反比於 (1+j)² 的長度被覆蓋；加總方向測度後，亦有一箱擁有至少該量級的方向。抽取分離方向，將該箱球擴大常數倍，便在每根管中得到相應密度的著色。定理 1.2 給出這箱球的總體積下界，除以單球體積再乘 δⱼˢ 即得式子。 [1](<https://arxiv.org/html/2502.17655v1>)

成立條件：nⱼ 是該箱球數，C 依 ε 決定。取 s<3、0<ε<3−s，令最大允許半徑趨零。多項式損失被尺度冪次吸收。

## 證據與結果

原稿定理 1.1 給出每一個三維掛谷集合的豪斯多夫維度與閔可夫斯基維度皆為 3。 [1](<https://arxiv.org/html/2502.17655v1>)

證據閱讀範圍：full-text
限制：滿維集合仍可能具有零勒貝格測度。體積估計中的 δ^ε 允許鄰域體積慢慢趨零。

原稿式 (1.1) 的密度指數為某個有限的 K(ε)。作者在定理後另外說明，極大函數猜想提出的指數是 3。 [1](<https://arxiv.org/html/2502.17655v1>)

證據閱讀範圍：full-text
限制：本篇僅使用式 (1.1) 的已證形式；λ=1 時看不出不同 K 的差異。

## 方法

- 球冠堆積與管體積估計
- 凸集不聚集條件與跨尺度歸納
- 按覆蓋半徑分組與方向測度抽取

## 未解問題

- 以 2026 年 9 月預印本聲稱的 L³ 極大算子估計為起點，對方向分離的管族，能否藉超水平集測度的界重建帶有 λ³ 的著色估計？推導中哪一步需要方向分離，若只給原稿的長方體條件還需什麼證據？（編輯延伸提案）[1](<https://arxiv.org/html/2502.17655v1>) [5](<https://github.com/openai/math/tree/main/preprints/The-Kakeya-maximal-conjecture-in-three-dimensions-September-23-2026>)
- 固定一個中間尺度 ρ，能否構造兩組粗管交疊數相近、細管佔據率卻不同的有限排列？兩者對單靠粗尺度交疊預測聯集體積有何影響？（編輯延伸提案）[1](<https://arxiv.org/html/2502.17655v1>) [2](<https://arxiv.org/abs/2210.09581>)

## 重現研究設計：核讀定理依賴與維度推論

輸入：原稿第 1 節、黏著情形的前作、2026 年簡化證明。

1. 固定 δ 與 ε 的量詞次序，抄錄定理 1.2 的幾何假設。
2. 自行推導球冠數量、管體積與等尺度覆蓋數。
3. 對混合半徑覆蓋寫出兩次可加權重的抽屜原理，追蹤依賴 K 的多項式次方。
4. 對照簡化證明，標出兩文在哪個位置真正使用跨尺度資訊。

基線：僅用管體積和與兩兩交疊作為比較。

診斷：
- 確認 δ^ε 的不等式方向。
- 將 s=3 代入最後一步，觀察冪次優勢消失。

交付：
- 定理依賴圖與假設表
- 從著色體積估計到兩種維度的推論筆記

計算資源：紙筆推導即可。
範圍：證明閱讀與推論核對。引用的體積定理留作完整原文閱讀。
預期用途：能指出何處排除多尺度集中，以及為何證明豪斯多夫結論需要額外的分箱步驟。

## 本機來源材料

材料清單：sources/global-frontier/G03-012/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [4](<https://math.nyu.edu/dynamic/news/84/>) 先確認研究者與問題的歷史背景。
- [2](<https://arxiv.org/abs/2210.09581>) 辨認先前需要的黏著假設。
- [1](<https://arxiv.org/html/2502.17655v1>) 由定理 1.2 回推定理 1.1，再讀第 2 節的證明綱要。
- [3](<https://arxiv.org/abs/2601.14411v2>) 對照較短的證明版本，追蹤假設如何被使用。
- [5](<https://github.com/openai/math/tree/main/preprints/The-Kakeya-maximal-conjecture-in-three-dimensions-September-23-2026>) 對讀較強的極大算子估計，辨別 L³ 範數、方向分離與一般管族的不同假設。

## 跨學門比較閱讀

- 高維接吻數如何提高下界？從球冠面積到硬球冠模型（G04-012）：兩篇都從球面方向集出發。高維接吻數要排除夾角太小的點對，三維掛谷問題要控制各方向細管在空間中的重疊。對照兩篇，找出球冠面積估計足以處理哪一步，以及哪一步還需要高階交集資訊。

## 參考文獻

[1] Hong Wang, Joshua Zahl. Volume estimates for unions of convex sets, and the Kakeya set conjecture in three dimensions. 2025. 原始研究預印本 v1. https://arxiv.org/html/2502.17655v1
DOI: 10.48550/arXiv.2502.17655
查核範圍：全文第 1 節，定理 1.1、1.2、1.9 以及式 (1.1)。

[2] Hong Wang, Joshua Zahl. Sticky Kakeya sets and the sticky Kakeya conjecture. 2022. 前作，初版 2022，修訂版 2025. https://arxiv.org/abs/2210.09581
DOI: 10.48550/arXiv.2210.09581
查核範圍：摘要及版本史，核對黏著假設與三維特例。

[3] Larry Guth, Hong Wang, Joshua Zahl. A streamlined proof of the Kakeya set conjecture in ℝ³. 2026. v2，作者註明 Mathematika 已接受. https://arxiv.org/abs/2601.14411v2
DOI: 10.48550/arXiv.2601.14411
查核範圍：摘要、三位作者與版本說明。

[4] NYU Courant Institute. Hong Wang Solves Kakeya Set Conjecture. 2025. 機構公告. https://math.nyu.edu/dynamic/news/84/
DOI: 未提供
查核範圍：核對王虹、Joshua Zahl 與原稿發表當時的任教機構。

[5] OpenAI. The Kakeya maximal conjecture in three dimensions. 2026. 作者公布的後續預印本. https://github.com/openai/math/tree/main/preprints/The-Kakeya-maximal-conjecture-in-three-dimensions-September-23-2026
DOI: 未提供
查核範圍：查閱摘要所聲稱的三維極大算子 L³ 估計與作者研究索引。此處未逐行驗證證明。


---

# 一年的碳去了哪裡？用 67 年全球資料重算碳預算差額

Closing the annual global carbon budget, 1959–2025

學門：E03, E04, X04, M06
機構：全球碳計畫／美國國家海洋暨大氣總署（NOAA）
關係：Global Carbon Project 彙整全球團隊的成果。Andrew R. Jacobson、Xin Lan 等作者列有 NOAA 隸屬，Global Monitoring Laboratory 的大氣 CO₂ 網路支援大氣增量估計。化石排放、海洋與陸地碳匯由多個獨立團隊提供。
機構 ni2026-226：Global Carbon Project 彙整全球團隊的成果。Andrew R. Jacobson、Xin Lan 等作者列有 NOAA 隸屬，Global Monitoring Laboratory 的大氣 CO₂ 網路支援大氣增量估計。化石排放、海洋與陸地碳匯由多個獨立團隊提供。 [1](<https://essd.copernicus.org/preprints/essd-2026-895/>) [3](<https://gml.noaa.gov/ccgg/trends/gl_gr.html>) [2](<https://meta.icos-cp.eu/objects/tGBR0_JV6zn3TGDzwaIEUNNn>)
狀態：2026 年版為公開審查預印本，已重算資料 v0.1 的 67 筆歷史年度差額
查核：2026-12-01

## 研究問題

全球人為碳排放、大氣增量與碳匯能否閉合？分項估計有共同誤差時，收支差可以約束哪些未知量？

同樣是「化石排放」，公開工作表列出水泥碳化前的排放量，摘要卻使用扣除這項碳匯後的數值。若直接混用，將平白多出一筆碳。這篇導讀沿著每個欄位追蹤符號與單位，從 1959 年一路算到 2025 年，再問總帳中的差額究竟能支持哪些歸因。

## 前沿意義

每一版預算結合量測、活動統計、海洋觀測產品與陸面模型。熱帶陸地碳匯和年際大氣增量可強烈變動。要辨認真實變化，必須處理資料修訂、年度邊界與方法間的共變異數。

## 先備理論

- 全球碳循環的儲庫與通量
- 乾空氣 CO₂ 混合比、ppm 與碳質量
- 線性誤差傳播與統計可識別性

## 形式系統

```text
B = F + L − A − O − S − C
```

- F 是未扣碳化的化石與工業排放，L 是土地利用變遷的淨排放。A 是大氣碳增加量，O、S、C 是海洋、陸地與水泥碳化吸收量。
- B 是收支差。所有項都轉成 GtC/年，吸收按正量表示。

假設：
- 系統邊界為全球，採同一版本、同一年度。若 F 已扣除水泥碳化，就只在公式中計入該扣除一次。

B>0 表示估計排放量超過已解釋的大氣增加與吸收量。它是所有分項誤差的線性組合。

## 核心理論推導

### 1. 從大氣混合比換成碳質量

```text
A ≈ 2.124 Δc；2025 年 2.06 × 2.124 = 4.37544 GtC/年
```

由乾空氣的莫耳總數，把百萬分之一 CO₂ 換算成全球碳質量。大氣成長率由跨站紀錄處理後取得；單站兩個月均值之差容易混入季節訊號。 [1](<https://essd.copernicus.org/preprints/essd-2026-895/>) [3](<https://gml.noaa.gov/ccgg/trends/gl_gr.html>) [2](<https://meta.icos-cp.eu/objects/tGBR0_JV6zn3TGDzwaIEUNNn>)

成立條件：Δc 是全球年成長率，單位 ppm/年。工作表與論文的顯示位數不同。

### 2. 統一排放欄與水泥吸收的邊界

```text
E淨 = F − C = 10.642769073 − 0.163004835 ≈ 10.479764238
```

水泥生產排放與材料後續碳化吸收方向相反。先將兩者合成，便可直接對照預印本摘要報告的 2025 化石來源淨值 10.5 GtC/年。 [2](<https://meta.icos-cp.eu/objects/tGBR0_JV6zn3TGDzwaIEUNNn>) [1](<https://essd.copernicus.org/preprints/essd-2026-895/>)

成立條件：未扣碳化的 F 及 C 取自同年原表 B、G 欄。

### 3. 以獨立欄位計算收支差

```text
B₂₀₂₅ = 10.479764238 + 1.187876667 − 4.37544 − 3.190859624 − 3.635782940 ≈ 0.465558341
```

人為來源逐一加總，再扣除大氣增加、海洋及陸地吸收。使用高精度欄位計算，在末步取一位小數得到 0.5 GtC/年。 [2](<https://meta.icos-cp.eu/objects/tGBR0_JV6zn3TGDzwaIEUNNn>) [1](<https://essd.copernicus.org/preprints/essd-2026-895/>)

成立條件：L 是土地利用造成的淨排放，S 是陸地匯，沿用作者項目邊界。

### 4. 把年度差額與長期平均分開

```text
B̄ = (Σ Bₜ)/67 = 0.571650095 GtC/年
```

逐年重建後才平均。相鄰年份可以異號，符號翻轉不能單獨歸因於某一個庫。工作表另列 2026 預測，這筆未進入歷史平均。 [2](<https://meta.icos-cp.eu/objects/tGBR0_JV6zn3TGDzwaIEUNNn>) [1](<https://essd.copernicus.org/preprints/essd-2026-895/>)

成立條件：1959–2025 連續 67 年，每個年份權重相同。

### 5. 用共變異數描述差額有多不確定

```text
a=(1,1,−1,−1,−1,−1)ᵀ；Var(B)=aᵀΣa
```

把 F、L、A、O、S、C 排成一個向量，對線性組合直接展開方差；若共用海溫場、氣候驅動或校準，非對角項也會影響答案。年平均的不確定度還須計入不同年份的共變異。 [1](<https://essd.copernicus.org/preprints/essd-2026-895/>) [2](<https://meta.icos-cp.eu/objects/tGBR0_JV6zn3TGDzwaIEUNNn>) [4](<https://doi.org/10.5194/essd-18-3211-2026>)

成立條件：這是誤差傳播恆等式。公開全球總表沒有提供六項完整年度聯合共變矩陣，無法僅靠該表給出唯一數值。

### 6. 檢查歸因的可識別性

```text
aᵀΔx = B；aᵀ(Δx+h)=B 對任意 aᵀh=0 成立
```

即使精確知道總差額，一條線性約束仍允許多組分項修正。要論證陸地或海洋低估哪一項，需要獨立的觀測或額外限制。 [1](<https://essd.copernicus.org/preprints/essd-2026-895/>) [4](<https://doi.org/10.5194/essd-18-3211-2026>)

成立條件：此處以 Δx 表示要解釋殘差的分項誤差，符號隨各分項記帳慣例決定。

## 證據與結果

資料 v0.1 逐欄重算得到 2025 年 B=0.465558341。1959–2025 平均為 0.571650095 GtC/年。67 個年度與原表 H 欄的最大絕對差小於 6×10⁻¹⁴ GtC/年。 [2](<https://meta.icos-cp.eu/objects/tGBR0_JV6zn3TGDzwaIEUNNn>) [1](<https://essd.copernicus.org/preprints/essd-2026-895/>)

證據閱讀範圍：full-text
限制：此為已發表彙總資料的數值一致性檢查；排放清冊、海洋模型及大氣站網資料處理各有獨立的誤差。

2026 年版摘要列 2025 年大氣碳增加約 4.4 GtC/年，海洋、陸地吸收分別約 3.2 與 3.6 GtC/年。 [1](<https://essd.copernicus.org/preprints/essd-2026-895/>) [2](<https://meta.icos-cp.eu/objects/tGBR0_JV6zn3TGDzwaIEUNNn>)

證據閱讀範圍：full-text
限制：三項為不同估計途徑的全球年度總量。論文標題的 2026 是版本年，當年另有預測。2026 年版在查核日尚為討論稿。

## 方法

- 多來源通量的質量守恆記帳
- 站網 CO₂ 量測的全球年增量估計
- 版本固定、逐年交叉加總與浮點容差檢查
- 共變異數與線性約束的零空間

## 未解問題

- 在共同涵蓋的年份，比較 2025 與 2026 兩版，同一年收支差的修訂可由哪些分項解釋？方法版本與新觀測各扮演什麼角色？（編輯延伸提案）[1](<https://essd.copernicus.org/preprints/essd-2026-895/>) [4](<https://doi.org/10.5194/essd-18-3211-2026>) [2](<https://meta.icos-cp.eu/objects/tGBR0_JV6zn3TGDzwaIEUNNn>)
- 若海洋產品與陸面模型共享氣候驅動，合理的誤差相關範圍會使長期平均差額的不確定度如何改變？哪些獨立觀測能縮小該範圍？（編輯延伸提案）[1](<https://essd.copernicus.org/preprints/essd-2026-895/>) [4](<https://doi.org/10.5194/essd-18-3211-2026>)

## 重現研究設計：從固定版本的原始工作表核對 67 個年度

輸入：Global_Carbon_Budget_2026_v0.1.xlsx 與 check_budget.py 置於同一目錄。安裝 openpyxl。

1. 在公開材料區下載資料與程式，執行 python3 check_budget.py。
2. 核對檔案 SHA-256、工作表 Global Carbon Budget 與第 22 列 A:H 欄名。
3. 逐年以 B+C−D−E−F−G 計算，僅納入 1959–2025，與 H 欄逐項比對。
4. 重算 2025 年淨化石排放及全年收支差，再計算 67 年算術平均。

基線：v0.1 原表 H23:H89 與預印本公布精度。

診斷：
- 年份須唯一、連續且共 67 筆。
- 每筆計算與工作表之差須小於 10⁻¹⁰ GtC/年，先提高數值精度再作顯示位數比較。

交付：
- 未修改的作者資料檔與官方資料識別碼
- 已執行的 Python 核對程式與逐年最大差異

計算資源：已使用 Python 3 與 openpyxl 在本機離線執行。
範圍：重現年度碳收支的彙總結果。原始站網處理與各碳匯模型屬上游輸入。
預期用途：2025 差額 0.465558341，67 年平均 0.571650095 GtC/年。

## 已執行的數值核對

本機重算 1959–2025 共 67 年收支差，與公布欄最大差 5.71×10⁻¹⁴ GtC/年。將資料與程式置於同一目錄，安裝 openpyxl 後執行 python3 check_budget.py。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G03-013/check_budget.py)

## 本機來源材料

材料清單：sources/global-frontier/G03-013/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [3](<https://gml.noaa.gov/ccgg/trends/gl_gr.html>) 先理解大氣成長率如何從全球觀測得到。
- [1](<https://essd.copernicus.org/preprints/essd-2026-895/>) 區分觀測年份、預測年份與出版狀態。
- [2](<https://meta.icos-cp.eu/objects/tGBR0_JV6zn3TGDzwaIEUNNn>) 打開 Global Carbon Budget 表逐年核對欄位。
- [4](<https://doi.org/10.5194/essd-18-3211-2026>) 檢查另一版是否修訂相同歷史年度。

## 參考文獻

[1] Pierre Friedlingstein 等. Global Carbon Budget 2026. 2026. ESSD 公開討論預印本. https://essd.copernicus.org/preprints/essd-2026-895/
DOI: 10.5194/essd-2026-895
查核範圍：查核摘要的歷史結果、2026 年預測、作者及隸屬。

[2] Global Carbon Project. Global Carbon Budget 2026, v0.1. 2026. 官方資料集，CC BY 4.0. https://meta.icos-cp.eu/objects/tGBR0_JV6zn3TGDzwaIEUNNn
DOI: 10.18160/GCP-2026
查核範圍：核對 ICOS 中繼資料、下載檔雜湊、年度總表欄名與 67 筆歷史資料。

[3] NOAA Global Monitoring Laboratory. Trends in Atmospheric Carbon Dioxide — Global Annual Mean Growth Rate. 頁面未標年份. NOAA 觀測產品與方法頁. https://gml.noaa.gov/ccgg/trends/gl_gr.html
DOI: 未提供
查核範圍：核讀全球年成長率定義與估計說明。此頁可能更新，數值核算固定採 GCP 工作表。

[4] Pierre Friedlingstein 等. Global Carbon Budget 2025. 2026. 前一年度預算，已同儕審查，2026 年刊行. https://doi.org/10.5194/essd-18-3211-2026
DOI: 10.5194/essd-18-3211-2026
查核範圍：對照前一版各項的系統邊界、方法與不確定度。


---

# 史丹佛的鍶原子光鐘躍遷如何由兩條相消路徑重新出現？

Interference of virtual paths on the bosonic strontium three-photon clock transition

學門：P05, P03, X06
機構：Stanford University
關係：Samuel P. Carman、Benjamin E. Garber 與 Jason M. Hogan 在期刊署名史丹佛物理系，Jan Rudolph 同列史丹佛與 Fermilab。Yijun Jiang、Megan Nantel 屬應用物理系，Rachel L. Barcklay 屬電機工程系。
機構 ni2026-021：PRX 首頁隸屬 1、3、4 均屬史丹佛，Hogan Lab 的 2025 論文目錄另可核對。 [1](<https://journals.aps.org/prx/abstract/10.1103/qk3v-46y8>) [3](<https://hoganlab.stanford.edu/publications>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-30

## 研究問題

如何從磁場打破相消的路徑振幅，預測鐘態的振盪頻率，並分辨振幅變小究竟來自失共振、散射，還是集合內各原子不一致？

在玻色同位素 ⁸⁸Sr，基態與鐘態的總角動量皆為零。把三束光排成共線時，兩條經不同磁量子數的虛躍遷振幅原本相消。Carman 等人用磁場改變中間態的能量分母，在保留共線幾何的條件下觀察到相干振盪。導讀從振幅的符號出發，最後檢查理想兩能階公式在哪些失諧範圍仍有預測力。

## 前沿意義

鐘態壽命長有利精密量測，快速操控卻要求足夠大的相干耦合。直接逼近中間能階共振雖會提高微擾公式的係數，也增加實際佔據與自發散射。這個例子讓讀者用同一張量測圖檢查有效理論的成立區域。

## 先備理論

- 角動量選擇定則和 Zeeman 分裂
- 含時微擾論、旋轉波近似及絕熱消去
- Rabi 振盪、密度矩陣和非均勻展寬

## 形式系統

```text
Ωeff = Ω₀ β/(1−β²)，Ω₀ = Ω₁Ω₂Ω₃/(2Δ₁Δ₂)，β = δωB/Δ₁
```

- Δ₁、Δ₂、Δ₃ 是相對相應能階的累積失諧，δωB 是 m=±1 能階相對 m=0 的 Zeeman 位移量。
- Ω 和 Δ 採角頻率。實驗圖以 Ω/(2π) 給出 kHz。

假設：
- 光場共線，偏振採論文圖 1(b) 的組合。
- 中間態失諧遠大於相應耦合與線寬，激發初態為 ¹S₀。

弱磁場使兩條虛路徑的能量分母不同，合振幅對磁場呈奇函數；量測到的族群振盪頻率對應其絕對值。

## 核心理論推導

### 1. 先檢查零場的幾何對稱

```text
A₀ ∝ e₃·(e₂×e₁) = 0
```

三個橫向線偏振向量同在垂直傳播軸的平面內，純量三重積消失。按作者的角動量分解，這個幾何零點對應到虛路徑的相消。 [2](<https://arxiv.org/html/2406.07902v3>) [1](<https://journals.aps.org/prx/abstract/10.1103/qk3v-46y8>)

成立條件：圖 2、作者稿式 (2) 的零場極限，忽略其他混合機制。

### 2. 讓中間態的能量分母分裂

```text
1/(Δ₁−δωB) − 1/(Δ₁+δωB) = 2δωB/(Δ₁²−δωB²)
```

m=+1 與 −1 的路徑振幅帶相反相位。給予兩者不同失諧以後，在加振幅時會留下正比於磁場的一階項。 [2](<https://arxiv.org/html/2406.07902v3>)

成立條件：採固定相位慣例，反轉路徑命名會改變振幅整體符號。

### 3. 把三次躍遷縮成有效耦合

```text
Ωeff = Ω₀ β/(1−β²) ≈ Ω₀β，|β|≪1
```

第二個中間態同樣貢獻失諧分母。將三個單光子矩陣元和兩個虛能量分母整理後，圖 4 可用無因次 β 比較不同磁場。 [2](<https://arxiv.org/html/2406.07902v3>)

成立條件：當 |β| 接近 1，最小的單光子失諧必須另與拉比頻率及線寬比較。公式在極點失效。

### 4. 將光位移納入共振條件

```text
Δeff = Δ₃ + Ωac，Ωac ≃ −Ω₁²Δ₁/[2(Δ₁²−δωB²)] + Ω₃²/(4Δ₂)
```

基態與鐘態受到不同的二階能量修正。因此實際共振掃描峰的位置與三光子裸失諧的零點可以分開移動。 [2](<https://arxiv.org/html/2406.07902v3>)

成立條件：沿用作者稿式 (5) 的失諧符號，保留最低階光位移。

### 5. 從理想族群轉移到時間序列

```text
ΩR² = |Ωeff|² + Δeff²，Pe(t) = |Ωeff/ΩR|² sin²(ΩR t/2)
```

共振時振盪週期直接給 Ωeff。若 Δeff 在雲內服從分布，每個原子的相位和振幅不同，平均後即能產生包絡衰減。 [2](<https://arxiv.org/html/2406.07902v3>) [1](<https://journals.aps.org/prx/abstract/10.1103/qk3v-46y8>)

成立條件：這一步是單原子的有效兩能階式。作者另用 13 態 Lindblad 模擬處理散射、速度分布與光強變化。

### 6. 用無因次極限檢查讀圖

```text
f(β)=β/(1−β²)，f(−β)=−f(β)，|f(0.5)|=2/3
```

反轉磁場可翻轉相干振幅的符號，但單次族群振盪只給絕對值。要測符號還需要相位參考。 [2](<https://arxiv.org/html/2406.07902v3>)

成立條件：數值 2/3 是依式 (6) 算出的模型練習點，未當成實驗資料。

## 證據與結果

圖 3(b) 所示條件下，擬合頻率為 30.2(2) kHz，作者用校準的單光子耦合推得 28(1) kHz。 [2](<https://arxiv.org/html/2406.07902v3>) [1](<https://journals.aps.org/prx/abstract/10.1103/qk3v-46y8>)

證據閱讀範圍：full-text
限制：作者在其他設定報告最高 50 kHz。三個數字分別是同一圖的測值、計算值及整體探測範圍的上端。

圖 5 使用脈衝間隔 T=200 μs，擬合條紋的峰到峰可見度為 20.5(3)%。 [2](<https://arxiv.org/html/2406.07902v3>)

證據閱讀範圍：full-text
限制：這裡的可見度是歸一化激發態人口的峰到峰振幅。以可見度推算絕對鐘頻準確度還需要獨立的系統頻移預算。

## 方法

- 先畫兩條 m=±1 的能階路徑，給各光場與失諧固定符號。
- 將式 (6) 的縮放曲線與 Fig. 4 核對，註記進入單光子共振區的資料點。
- 比較單原子解與集合平均，將能量漂移、散射及頻率噪聲分項。

## 未解問題

- 如果固定 β 卻改變絕對失諧，圖 4 的歸一化殘差是否與最近單光子失諧的倒數一起增加？（編輯延伸提案）[2](<https://arxiv.org/html/2406.07902v3>) [1](<https://journals.aps.org/prx/abstract/10.1103/qk3v-46y8>)
- 在磁場反轉的兩組掃描中，若精確匹配光位移與光強，相位敏感的干涉讀出能否區分耦合的整體符號與背景相位漂移？（編輯延伸提案）[2](<https://arxiv.org/html/2406.07902v3>) [4](<https://meetings-archive.aps.org/damop/2024/r10/7>)

## 重現研究設計：重建式 (6) 的低場斜率與模型失效區

輸入：作者稿式 (3)、(5)、(6) 和 Fig. 3、4 的坐標定義。只使用公式時不需取得實驗儀器資料。

1. 建立 β=−0.80 至 +0.80、間隔 0.01 的格點，逐點計算 f(β)=β/(1−β²)。
2. 用 |β|≤0.05 的無截距最小平方法求斜率，將格點間隔與擬合窗各減半，檢查是否趨近 1。
3. 以 Ω/(2π)=30.2 kHz 計算理想共振 π 脈衝時間 1/(2×30,200 Hz)≈16.56 μs，再與 Fig. 3(b) 的第一個峰位比較。
4. 保留 f 的符號畫理論圖，另畫 |f| 與作者 Fig. 4 的振盪頻率比較。若從圖數化，記錄像素轉換和讀圖誤差。

基線：小 β 極限為線性，β=0 時相干振幅消失。

診斷：
- 弧度頻率與赫茲的 2π 轉換。
- 在極點附近標記消去近似失效，檢查族群對振幅符號不敏感。

交付：
- 含符號與絕對值的模型曲線、低場斜率表。
- 對 Fig. 3 和 Fig. 4 分別列出可直接比較的測量量與局限。

計算資源：一般電腦或試算表可執行解析式。
範圍：推導與公式練習。尚未重新擬合實驗時間序列或求解完整 13 態模型。
預期用途：重得零場抵消、弱場線性與 16.56 μs 理想時間尺度，並能指出接近單光子共振時公式失效的原因。

## 本機來源材料

材料清單：sources/global-frontier/G02-001/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://journals.aps.org/prx/abstract/10.1103/qk3v-46y8>) 先核對原文隸屬和研究宣稱。
- [2](<https://arxiv.org/html/2406.07902v3>) 依圖 2、式 (3) 到 (6)、圖 3–5 閱讀。
- [5](<https://hoganlab.stanford.edu/publications/theses>) 沿第一作者博士論文追蹤多光子操控的背景。

## 參考文獻

[1] Samuel P. Carman, Jan Rudolph, Benjamin E. Garber, Jason M. Hogan 等. Collinear Three-Photon Excitation of a Strongly Forbidden Optical Clock Transition. 2025. peer-reviewed. https://journals.aps.org/prx/abstract/10.1103/qk3v-46y8
DOI: 10.1103/qk3v-46y8
查核範圍：核對期刊卷頁、作者隸屬 1–4 和實驗頻率上限。

[2] Samuel P. Carman, Jan Rudolph, Benjamin E. Garber, Jason M. Hogan 等. Collinear Three-Photon Excitation of a Strongly Forbidden Optical Clock Transition（作者稿 v3）. 2025. author-manuscript. https://arxiv.org/html/2406.07902v3
DOI: 10.48550/arXiv.2406.07902
查核範圍：與期刊同一研究。核對式 (2) 至 (6)、圖 3–5、附錄的能階消去與集合平均。

[3] Stanford University Hogan Lab. Hogan Lab publications, 2025. 頁面未標年份. official. https://hoganlab.stanford.edu/publications
DOI: 未提供
查核範圍：核對史丹佛團隊的同名研究、作者與 PRX 編目。

[4] Samuel P. Carman, Jason M. Hogan 等. Collinear Three-Photon Excitation of a Strongly Forbidden Optical Clock Transition（DAMOP 2024 報告）. 2024. author-conference-abstract. https://meetings-archive.aps.org/damop/2024/r10/7
DOI: 未提供
查核範圍：作者較早的實驗報告，記載磁場、相干操控與干涉儀的研究問題；數值比較採正式論文。

[5] Samuel P. Carman. Multi-photon clock atom interferometry for long-baseline atomic sensors. 2025. doctoral-thesis-index. https://hoganlab.stanford.edu/publications/theses
DOI: 未提供
查核範圍：由實驗室博士論文目錄核對作者、年份與論文永久入口；僅作延伸閱讀。


---

# 柏克萊在雙層 MoSe₂ 看見的局部熔化，如何從穿隧電流辨認？

Quantum densification and disorder-pinned melting in a bilayer MoSe₂ Wigner solid

學門：P07, P04, X06
機構：University of California, Berkeley
關係：三位共同第一作者 Ziyu Xiang、Hongyuan Li、Jianghan Xiao 同列柏克萊物理系、應用科學與科技研究群和 Lawrence Berkeley National Laboratory 的材料科學部。其他作者來自亞利桑那州立大學及日本物質・材料研究機構等單位。
機構 ni2026-025：期刊作者稿首頁的隸屬 1、2 明列 UC Berkeley，共同通訊作者 Michael F. Crommie 與 Feng Wang 亦列柏克萊物理系。 [1](<https://escholarship.org/content/qt1zk6j57x/qt1zk6j57x.pdf>) [3](<https://kavli.berkeley.edu/publications/imaging-quantum-melting-disordered-2d-wigner-solid>)
機構 ni2026-093：作者稿首頁隸屬 3 為 Lawrence Berkeley National Laboratory Materials Sciences Division，該部亦發表團隊研究紀要。 [1](<https://escholarship.org/content/qt1zk6j57x/qt1zk6j57x.pdf>) [4](<https://materialssciences.lbl.gov/2025/06/09/imaging-quantum-melting-in-a-disordered-2d-wigner-solid/>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-30

## 研究問題

如何把閘壓序列的空間電流圖轉為可檢驗的固液邊界，並判斷這條邊界對缺陷、像素窗大小與對比門檻的依賴？

Wigner 晶體的庫侖能與動能會隨面密度以不同冪次變化，密度上升因此可能使晶格熔化。Xiang 等人用價帶邊緣的掃描穿隧電流，追蹤雙層二硒化鉬內的電洞。影像中的變化帶有空間順序，從原有晶域裡逐顆增加，到低對比區塊連成跨越視野的通道。這使得均勻電子氣的單一臨界密度不足以概括整個觀察。

## 前沿意義

理論常用平移對稱的二維電子氣預測熔化點，實驗卻有固定缺陷、樣品屏蔽以及探針測量的空間平均。這裡可以逐區比較模型所預期的均勻壓縮與個別新電洞出現的位置。

## 先備理論

- 二維費米氣、有效質量與屏蔽庫侖能
- STM 能帶邊緣讀出和局部電場效應
- Voronoi 分割、連通分量與有限尺寸效應

## 形式系統

```text
rₛ = 1/[aB*√(πn)]，aB* = 4πε₀εrℏ²/(m*e²)，C(r) = [Lmax(r)−Lmin(r)]/Cnom
```

- n 為二維電洞面密度，aB* 是有效玻爾半徑，m* 是能帶有效質量。
- Lmax、Lmin 是局部視窗最高及最低十分位電流的平均。Cnom 為作者使用的電流正規化尺度。

假設：
- rₛ 的尺度分析採有效質量描述和有效介電常數。
- 從低電流對比辨識液相區，依賴作者對探針偏壓、背景及視野的校準。

rₛ 描述排斥與動能的相對尺度。C(r) 把實驗讀出的強弱定義成空間分類，兩者經由密度與材料模型才有對應。

## 核心理論推導

### 1. 從電洞面密度定義兩種長度

```text
πr₀² n=1，(√3/2)a² n=1
```

r₀ 是每顆電洞所占等面積圓的半徑，a 是理想三角晶格最近鄰距離。兩種長度都隨 n⁻¹ᐟ² 變化，常數不同。 [1](<https://escholarship.org/content/qt1zk6j57x/qt1zk6j57x.pdf>)

成立條件：第二式只用作局部有序晶域的幾何基準；缺陷處無單一晶格常數。

### 2. 比對庫侖能與侷限動能

```text
EC ∼ e²/(4πε₀εr r₀)，EK ∼ ℏ²/(m*r₀²)，EC/EK ∼ rₛ
```

增加密度使 r₀ 變小，動能增長比靜電能快。在低密度強交互作用區，空間有序相可降低排斥能。 [1](<https://escholarship.org/content/qt1zk6j57x/qt1zk6j57x.pdf>) [4](<https://materialssciences.lbl.gov/2025/06/09/imaging-quantum-melting-in-a-disordered-2d-wigner-solid/>)

成立條件：這是標度推導，無法單獨給出數值臨界 rₛ。閘極屏蔽、無序及有限厚度均影響相界。

### 3. 以局部計數檢驗均勻壓縮模型

```text
n局部 = N/A，若 N 固定且均勻壓縮則 a₂/a₁ = √(n₁/n₂)
```

理想晶體均勻提高密度會連續縮短所有鄰距。作者在 Fig. 3 指定的圈內觀察到 4 顆變 5 顆，並追蹤到部分電荷先延展再局域化。固定缺陷位置可當同一視野的參照。 [1](<https://escholarship.org/content/qt1zk6j57x/qt1zk6j57x.pdf>)

成立條件：增加穿隧偏壓也可影響局部密度。跨面板須同時核對閘壓與探針偏壓。

### 4. 由像素窗產生空間分類量

```text
C(r) = (Lmax−Lmin)/Cnom，M液(r) = 1[C(r)<0.28]
```

在一個平均 Voronoi 胞尺度的視窗，將電流排序，分別平均最低及最高 10% 再取差。如此比取單個極值更不受異常像素影響。 [1](<https://escholarship.org/content/qt1zk6j57x/qt1zk6j57x.pdf>) [2](<https://doi.org/10.7910/DVN/CDWJEH>)

成立條件：附錄第 8 節界定視窗與尺度，0.28 是針對這些資料的經驗門檻。其他掃描條件須重校。

### 5. 把面積分率與連通性分開

```text
f液 = ΣᵢMᵢ/Npx，K水平 = 1[存在連接視野左右邊界的液相路徑]
```

同一面積分率可以形成多個孤立液滴或一條連通帶。依閘壓畫出 f液 和 K，可以直接檢查 Fig. 4 的『液區連通』是否穩定。 [1](<https://escholarship.org/content/qt1zk6j57x/qt1zk6j57x.pdf>) [2](<https://doi.org/10.7910/DVN/CDWJEH>)

成立條件：K 是本導讀的有限視野診斷。像素鄰接規則、樣品邊界與視野尺寸須另報。

### 6. 把密度區間傳播到 rₛ

```text
rₛ(n₂)/rₛ(n₁)=√(n₁/n₂)，√(5.7/7.0)≈0.902
```

使用同一 m* 與介電常數，比值中的材料尺度消去。從 21.8 起作比例換算約得 19.7，可核對作者報告區間的方向和量級。 [1](<https://escholarship.org/content/qt1zk6j57x/qt1zk6j57x.pdf>)

成立條件：此為端點的一致性檢查。絕對 rₛ 還依賴作者計算的 m*=1.26 mₑ。

## 證據與結果

Fig. 3 的相同局部區域隨調控依序出現額外電洞，作者以「量子緻密化」描述從一個整數佔據構形轉到下一個構形時的局部部分去局域化。 [1](<https://escholarship.org/content/qt1zk6j57x/qt1zk6j57x.pdf>) [4](<https://materialssciences.lbl.gov/2025/06/09/imaging-quantum-melting-in-a-disordered-2d-wigner-solid/>)

證據閱讀範圍：full-text
限制：亮度來自能帶邊緣穿隧電流。若改變探針條件，須先排除電子結構被局部擾動。

Fig. 4 的混合相約落在面密度 5.7–7.0 × 10¹² cm⁻²，較高密度時液區可連通。以作者的質量與介電模型換算，介於 rₛ≈19.7 與 21.8。 [1](<https://escholarship.org/content/qt1zk6j57x/qt1zk6j57x.pdf>) [2](<https://doi.org/10.7910/DVN/CDWJEH>)

證據閱讀範圍：full-text
限制：此區間受無序及相分類規則影響；導電性的宏觀臨界指數仍需要獨立輸運資料。

## 方法

- 依 Fig. 1 將直接量到的價帶邊緣電流與推估的載子位置分開。
- 依 Fig. 3 與缺陷位置做同視野配準，核查區內電洞的個數與鄰距。
- 用存檔的 Fig. 4 電流矩陣重算局部對比，測試門檻及像素連通規則。

## 未解問題

- 若預先固定樣品區域及 25%、28%、30% 三個門檻，高密度圖像出現跨域液相路徑的判斷對各區仍一致嗎？（編輯延伸提案）[1](<https://escholarship.org/content/qt1zk6j57x/qt1zk6j57x.pdf>) [2](<https://doi.org/10.7910/DVN/CDWJEH>)
- 先遮掉最接近帶電缺陷的一圈像素，再與相同面積的隨機遮罩比較，熔化起始位置與缺陷的空間關聯是否仍顯著？（編輯延伸提案）[1](<https://escholarship.org/content/qt1zk6j57x/qt1zk6j57x.pdf>) [4](<https://materialssciences.lbl.gov/2025/06/09/imaging-quantum-melting-in-a-disordered-2d-wigner-solid/>)

## 重現研究設計：從 Harvard Dataverse 的四張矩陣重畫圖 4 固液分類

輸入：Ziyu Xiang 存放的 Dataverse v2.0，目錄 Main_data/fig4 含 fig4A.txt 至 fig4D.txt 及 fig4E.m。用作者稿附錄第 8、9 節核對尺度與經驗門檻。

1. 下載 v2.0 上述四張 .txt 矩陣，保留檔名、校驗碼、掃描方向與圖例的密度和偏壓。
2. 依附錄確定平均 Voronoi 面積與對應視窗，採相同的電流正規化 Cnom。先對照 4A 的高對比晶域和固定缺陷。
3. 逐窗平均最低和最高十分位，產生 C 圖。用 0.28 門檻排出 4A–4D 的二值圖，再以 0.25 和 0.30 重算。
4. 記錄各圖低對比面積分率與 4/8 鄰接的左右、上下跨域連通。對照原圖紅白邊界，分開列出邊緣截斷和門檻變動的影響。

基線：作者 Fig. 4 的紅白相界及補充的 25%–30% 門檻敏感度。

診斷：
- 檢查圖像是否轉置、負電流符號、局部窗單位與電流正規化。
- 比較區域數、連通性及面積分率，分別回報小晶域和場邊界。

交付：
- 四張對比與邊界覆疊圖。
- 各門檻、連通規則下的面積與跨域結果表。

計算資源：CPU 即可處理文字矩陣。
範圍：已核對 Dataverse 公開清單與 .m 檔所在位置，尚未執行原始圖像分析。
預期用途：以明確的分類規則重建作者所稱的液區成長，並量化哪些連通判斷會隨門檻改變。

## 本機來源材料

材料清單：sources/global-frontier/G02-002/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [3](<https://kavli.berkeley.edu/publications/imaging-quantum-melting-disordered-2d-wigner-solid>) 找到柏克萊參與本題的具體作者與論文。
- [1](<https://escholarship.org/content/qt1zk6j57x/qt1zk6j57x.pdf>) 依 Fig. 1、3、4 及附錄第 8–9 節梳理量測到分類的轉換。
- [2](<https://doi.org/10.7910/DVN/CDWJEH>) 逐一把公開矩陣與 4A–4D 對上。

## 參考文獻

[1] Ziyu Xiang, Hongyuan Li, Jianghan Xiao, Michael F. Crommie, Feng Wang 等. Imaging quantum melting in a disordered 2D Wigner solid. 2025. peer-reviewed. https://escholarship.org/content/qt1zk6j57x/qt1zk6j57x.pdf
DOI: 10.1126/science.ado7136
查核範圍：柏克萊典藏全文含補充材料。核對首頁隸屬、Fig. 1、3、4、Supplement 第 8–9 節及資料聲明。

[2] Ziyu Xiang. Replication Data for: Imaging Quantum Melting in a Disordered 2D Wigner Solid. 2025. author-dataset. https://doi.org/10.7910/DVN/CDWJEH
DOI: 10.7910/DVN/CDWJEH
查核範圍：直接以 Harvard Dataverse API 核對 v2.0 的發布日與 Main_data/fig4 清單。作者稿參考文獻引用 v1，此處明列查閱版本。

[3] Kavli Energy NanoScience Institute. Imaging quantum melting in a disordered 2D Wigner solid（Kavli ENSI 論文目錄）. 2025. official. https://kavli.berkeley.edu/publications/imaging-quantum-melting-disordered-2d-wigner-solid
DOI: 未提供
查核範圍：核對 UC Berkeley 研究單位的文章編目和期刊入口。

[4] Lawrence Berkeley National Laboratory Materials Sciences Division. Imaging quantum melting in a disordered 2D Wigner solid（Materials Sciences Division 研究紀要）. 2025. official. https://materialssciences.lbl.gov/2025/06/09/imaging-quantum-melting-in-a-disordered-2d-wigner-solid/
DOI: 未提供
查核範圍：核對合作研究機構所述的帶邊電流、無序釘扎、液區連通與團隊署名。

[5] Ziyu Xiang, Hongyuan Li, Jianghan Xiao, Michael Crommie, Feng Wang. Visualizing 2d Wigner solid and it quantum melting. 2026. author-conference-abstract. https://meetings-archive.aps.org/smt/2026/mar-p26/2/
DOI: 未提供
查核範圍：核對第一作者於 2026 APS 報告的研究範圍、簡報者及出席團隊；隸屬以發表當時論文為準。


---

# 勞倫斯柏克萊國家實驗室與 DESI 如何用聲學標尺檢驗暗能量演化？

What DESI DR2 baryon acoustic oscillations constrain about matter and evolving dark energy

學門：E05, P06, M06
機構：Lawrence Berkeley National Laboratory (LBNL)
關係：DESI 為跨國合作觀測。J. Aguilar、A. Anand 等在期刊論文的隸屬 2 為 Lawrence Berkeley National Laboratory；合作團隊在該實驗室網域提供結果索引、後驗鏈與極值分析。本題以 LBNL 為研究入口。
機構 ni2026-093：確認 DESI 主要論文作者 J. Aguilar、A. Anand 的隸屬編號 2，對照出版稿的 LBNL 地址及 DESI 官方技術說明。 [1](<https://journals.aps.org/prd/abstract/10.1103/tr6y-kpc6>) [3](<https://www.desi.lbl.gov/2025/03/19/desi-dr2-results-march-19-guide/>) [2](<https://pure.port.ac.uk/ws/portalfiles/portal/112032813/DESI_DR2_Results_II.pdf>)
狀態：研究導讀，已獨立核算壓縮 BAO 約束
查核：2026-11-30

## 研究問題

不借助外部聲視界校準時，BAO 如何同時約束膨脹史形狀及距離尺度的乘積？為何替換超新星樣本會改變演化暗能量模型的偏好強度？

早期宇宙的聲波在星系聚集模式中留下一個可辨認的尺度。DESI 第三觀測年累積的 BAO 結果以不同紅移下的橫向與徑向距離比檢驗膨脹史。這篇導讀先問哪些參數能單靠 BAO 識別，再問加入超新星與宇宙微波背景後，演化暗能量模型多出的兩個自由度如何影響比較。讀者可用附帶程式從 13 個已發表的距離量重算平坦 ΛCDM 約束。

## 前沿意義

BAO 特徵提供高精度相對距離，但 H₀ 與聲視界 r_d 之間仍有退化。DESI 論文報告的暗能量偏好明顯依賴資料組合，需要把直接觀測的距離比、外部校準及模型相對適配度逐層區分。

## 先備理論

- FLRW 背景度規、共動距離與膨脹率
- 聲視界、紅移空間聚類與 BAO 距離壓縮
- 高斯似然、剖面概似與邊際後驗

## 形式系統

```text
D_H/r_d = c/(Hr_d)，D_M/r_d = [c/(H₀r_d)]∫₀ᶻdz′/E(z′)，χ² = (y−m)ᵀ C⁻¹ (y−m)
```

- E(z)=H(z)/H₀。r_d 是重子拖曳時期的共動聲視界，D_M 是橫向共動距離。
- y、C 是依作者固定列序的 13 個距離比和協方差；D_V=[z D_M² D_H]¹ᐟ³。

假設：
- 導讀的獨立核算在低紅移採平坦、只含物質與宇宙常數的背景，忽略輻射。
- 使用團隊壓縮後的高斯 BAO 似然，保留同一紅移兩個距離量的協方差。

同一紅移的 D_M/D_H 約束膨脹曲線形狀；整體絕對尺度 A=c/(H₀r_d) 乘在全部距離比上。

## 核心理論推導

### 1. 由橫向角度和徑向紅移差得到距離比

```text
ΔθBAO ≃ r_d/D_M(z)，ΔzBAO ≃ r_d/D_H(z)
```

沿視線的小共動長度約為 cΔz/H(z)，橫向共動長度約為 D_MΔθ。以同一聲視界消去尺度可得 Alcock–Paczyński 組合 D_M/D_H。 [1](<https://journals.aps.org/prd/abstract/10.1103/tr6y-kpc6>)

成立條件：寫成單一紅移的幾何關係。實際距離來自有選擇函數、重建及模板擬合的聚類分析。

### 2. 把幾何量寫成背景參數

```text
E²(z)=Ωm(1+z)³ + 1−Ωm，uM=∫₀ᶻ dz′/E(z′)，uH=1/E(z)
```

在平坦、忽略輻射的背景，D_M/r_d=A uM 且 D_H/r_d=A uH。BGS 樣本以各向同性 D_V/r_d 表示，對應模板 uV=(z uM²uH)¹ᐟ³。 [1](<https://journals.aps.org/prd/abstract/10.1103/tr6y-kpc6>) [4](<https://data.desi.lbl.gov/public/papers/y3/bao-cosmo-params/README.html>) [5](<https://raw.githubusercontent.com/CobayaSampler/bao_data/b7b8a36e9bccb063081f811f323cada21ab5fbdd/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt>)

成立條件：這裡只對 BAO 低紅移區積分；早期宇宙對 r_d 的依賴併入自由尺度 A。

### 3. 從殘差向量保留觀測相關性

```text
χ²(A,Ωm)=(y−Au)ᵀC⁻¹(y−Au)，C=LLᵀ
```

以 Cholesky 白化 t=L⁻¹y、v=L⁻¹u 後，χ²=‖t−Av‖²。對每一列先讀 observable 名稱，可避免在 z=2.33 把 D_H 與 D_M 的順序對調。 [5](<https://raw.githubusercontent.com/CobayaSampler/bao_data/b7b8a36e9bccb063081f811f323cada21ab5fbdd/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt>) [6](<https://raw.githubusercontent.com/CobayaSampler/bao_data/b7b8a36e9bccb063081f811f323cada21ab5fbdd/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt>) [4](<https://data.desi.lbl.gov/public/papers/y3/bao-cosmo-params/README.html>)

成立條件：C 須正定，資料向量與協方差必須取自同版本；省略非對角元會改變權重。

### 4. 解析消去總尺度再求物質密度

```text
∂χ²/∂A=−2vᵀ(t−Av)=0，因此 Â=(vᵀt)/(vᵀv)
```

把 Â 代回可對 Ωm 做一維剖面搜索。由於 H₀ 與 r_d 只經 A 出現，這個擬合無法分別測出兩者。 [1](<https://journals.aps.org/prd/abstract/10.1103/tr6y-kpc6>) [5](<https://raw.githubusercontent.com/CobayaSampler/bao_data/b7b8a36e9bccb063081f811f323cada21ab5fbdd/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt>) [6](<https://raw.githubusercontent.com/CobayaSampler/bao_data/b7b8a36e9bccb063081f811f323cada21ab5fbdd/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt>)

成立條件：使用固定的高斯協方差及正的自由尺度。取最小值是剖面估計，與積分掉參數時用到的先驗測度有別。

### 5. 導出演化暗能量的紅移因子

```text
w(a)=w₀+wₐ(1−a)，ρDE(a)/ρDE(1)=a^[−3(1+w₀+wₐ)] exp[3wₐ(a−1)]
```

由 d lnρ/d lna=−3(1+w) 積分可得此因子。令 (w₀,wₐ)=(−1,0) 回到常數密度，再計算兩個巢狀背景模型對同一資料的適配。 [1](<https://journals.aps.org/prd/abstract/10.1103/tr6y-kpc6>) [2](<https://pure.port.ac.uk/ws/portalfiles/portal/112032813/DESI_DR2_Results_II.pdf>)

成立條件：假設暗能量獨立守恆且採此二參數形式。其有效描述未指定暗能量的微觀作用。

### 6. 比較資料組合的推論

```text
Δχ²MAP = χ²MAP(ΛCDM)−χ²MAP(w₀wₐCDM)
```

先在相同資料組、干擾參數與先驗下找兩模型的後驗極值。再分別換超新星樣本，才能指出模型偏好對外部資料的敏感度。 [1](<https://journals.aps.org/prd/abstract/10.1103/tr6y-kpc6>) [2](<https://pure.port.ac.uk/ws/portalfiles/portal/112032813/DESI_DR2_Results_II.pdf>) [4](<https://data.desi.lbl.gov/public/papers/y3/bao-cosmo-params/README.html>)

成立條件：論文按兩個額外自由度換算高斯等效顯著性。此整理沒有把後驗均值偏離量或 Δχ² 的平方根當作同一量。

## 證據與結果

原文以 DESI DR2 BAO 單獨分析平坦 ΛCDM，得到 Ωm=0.2975±0.0086。2026-11-30 本站以公開壓縮數據獨立剖面擬合得到 0.297462，Δχ²=1 的區間為 [0.288985, 0.306220]，最小 χ²=10.2710。 [1](<https://journals.aps.org/prd/abstract/10.1103/tr6y-kpc6>) [2](<https://pure.port.ac.uk/ws/portalfiles/portal/112032813/DESI_DR2_Results_II.pdf>) [5](<https://raw.githubusercontent.com/CobayaSampler/bao_data/b7b8a36e9bccb063081f811f323cada21ab5fbdd/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt>) [6](<https://raw.githubusercontent.com/CobayaSampler/bao_data/b7b8a36e9bccb063081f811f323cada21ab5fbdd/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt>)

證據閱讀範圍：full-text
限制：作者報告邊際後驗，本站以低紅移近似與自由尺度求剖面最小值。這是兩種估計量的數值交叉檢查，未重跑作者的完整取樣鏈。

論文 Fig. 11 中，DESI+CMB 對 w₀wₐCDM 的相對偏好為 3.1σ。分別加入 Pantheon+、Union3、DESY5 得 2.8σ、3.8σ、4.2σ。 [1](<https://journals.aps.org/prd/abstract/10.1103/tr6y-kpc6>) [2](<https://pure.port.ac.uk/ws/portalfiles/portal/112032813/DESI_DR2_Results_II.pdf>) [4](<https://data.desi.lbl.gov/public/papers/y3/bao-cosmo-params/README.html>)

證據閱讀範圍：full-text
限制：這些是各自使用同一 DESI 和 CMB 資料的替代組合，不能相加；不同觀測的系統誤差和模型參數化直接影響解讀。

## 方法

- 先讀 Table IV 的資料排列和誤差，再解平坦背景的距離積分。
- 把自由標尺解析剖面化，核對獨立程式與論文單一物質密度的約束。
- 按官方模型和資料組的目錄名稱比對後驗或 MAP 結果，勿混用不同超新星選樣。

## 未解問題

- 移除單一紅移箱、同時取出相應協方差子矩陣後，哪一箱對 Ωm 的形狀約束影響最大？其影響主要來自 D_M/D_H 還是單一距離？（編輯延伸提案）[4](<https://data.desi.lbl.gov/public/papers/y3/bao-cosmo-params/README.html>) [5](<https://raw.githubusercontent.com/CobayaSampler/bao_data/b7b8a36e9bccb063081f811f323cada21ab5fbdd/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt>) [6](<https://raw.githubusercontent.com/CobayaSampler/bao_data/b7b8a36e9bccb063081f811f323cada21ab5fbdd/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt>)
- 在相同超新星樣本內按紅移切開、保留共用校準的不確定性後，哪部分造成不同樣本在 Fig. 11 對 wₐ 的位移？（編輯延伸提案）[1](<https://journals.aps.org/prd/abstract/10.1103/tr6y-kpc6>) [2](<https://pure.port.ac.uk/ws/portalfiles/portal/112032813/DESI_DR2_Results_II.pdf>) [4](<https://data.desi.lbl.gov/public/papers/y3/bao-cosmo-params/README.html>)

## 重現研究設計：用固定版 DESI 公開高斯資料重算平坦 ΛCDM 的 Ωm

輸入：下載本題來源 Y、C 的兩個純文字檔，保持原檔名。程式 profile_bao.py 放在本題材料中，內建查核兩個輸入的 SHA-256。

1. 將 desi_gaussian_bao_ALL_GCcomb_mean.txt、desi_gaussian_bao_ALL_GCcomb_cov.txt 與 profile_bao.py 存在同一資料夾。
2. 在該資料夾執行 python3 profile_bao.py desi_gaussian_bao_ALL_GCcomb_mean.txt desi_gaussian_bao_ALL_GCcomb_cov.txt，程式只讀本機輸入。
3. 檢查程式以 13 個量測、完整協方差和複合 Simpson 積分計算 u，再逐一剖面求 A。
4. 將輸出的 Ωm、χ²min 與兩個 Δχ²=1 端點對照本頁。若要核驗原論文的後驗平均，另從 DESI 官方存檔讀取 base/desi-bao-all 的取樣權重與參數定義。

基線：原文平坦 ΛCDM、BAO-only 的 Ωm 為 0.2975±0.0086。

診斷：
- 以 SHA-256 防止混用 DR1 的測量或錯配協方差。
- 同時核對尺度 Â=29.52463、χ²min 及區間兩端，並檢查 z=2.33 處的欄位次序。

交付：
- 可離線重跑的標準 Python 程式與固定資料版本連結。
- 本頁所列剖面估計及原文後驗結果，連同各自假設與差異。

計算資源：只需 Python 3 標準函式庫，一般筆電可完成，不需取樣套件。
範圍：已用作者採用的 13 維壓縮資料完成獨立核算。未從光譜重建 BAO 特徵，也未重跑原文 CMB、超新星與暗能量模型的聯合後驗。
預期用途：在給定兩個檔案下，Ωm 四捨五入至六位小數為 0.297462。

## 已執行的數值核對

獨立低紅移平坦 ΛCDM 計算得到 Ωm=0.297462，Δχ²=1 的剖面區間為 [0.288985, 0.306220]。作者報告的 0.2975±0.0086 使用邊際後驗。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G02-003/profile_bao.py)

## 本機來源材料

材料清單：sources/global-frontier/G02-003/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [3](<https://www.desi.lbl.gov/2025/03/19/desi-dr2-results-march-19-guide/>) 先辨認 DR2 結果 I 與 II 各自提供的量測。
- [2](<https://pure.port.ac.uk/ws/portalfiles/portal/112032813/DESI_DR2_Results_II.pdf>) 先看 Table IV，再讀平坦模型及 Fig. 11 的模型比較。
- [5](<https://raw.githubusercontent.com/CobayaSampler/bao_data/b7b8a36e9bccb063081f811f323cada21ab5fbdd/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt>) 核對三類距離量及七個有效紅移。
- [6](<https://raw.githubusercontent.com/CobayaSampler/bao_data/b7b8a36e9bccb063081f811f323cada21ab5fbdd/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt>) 與 Y 依序配對，執行本頁的剖面檢驗。
- [4](<https://data.desi.lbl.gov/public/papers/y3/bao-cosmo-params/README.html>) 若需驗證邊際後驗，改用官方取樣鏈及原始權重。

## 跨學門比較閱讀

- LMU／eROSITA｜從五千個星系團的選樣，讀出結構成長與早期暗能量（G02-006）：DESI 以聲學標尺測量距離，eROSITA 以星系團數量限制結構成長。比較兩篇的似然函數，逐項指出哪一項含選樣函數、哪一項含聲學尺度，以及哪些外部資料在兩份聯合分析中重疊。

## 參考文獻

[1] M. Abdul Karim, J. Aguilar, S. Ahlen, DESI Collaboration. DESI DR2 results. II. Measurements of baryon acoustic oscillations and cosmological constraints. 2025. peer-reviewed. https://journals.aps.org/prd/abstract/10.1103/tr6y-kpc6
DOI: 10.1103/tr6y-kpc6
查核範圍：核對出版資訊及隸屬編號、BAO 定義、宇宙學推論、Fig. 11 和資料可得性。

[2] DESI Collaboration. DESI DR2 results. II. Measurements of baryon acoustic oscillations and cosmological constraints（作者機構典藏期刊全文）. 2025. institutional-copy. https://pure.port.ac.uk/ws/portalfiles/portal/112032813/DESI_DR2_Results_II.pdf
DOI: 10.1103/tr6y-kpc6
查核範圍：和 P 同一論文。核讀原稿隸屬 2、Table IV 距離、平坦 ΛCDM 的 Ωm 以及 Fig. 11 隨超新星樣本改變的顯著性。

[3] DESI Collaboration. DESI DR2 Results: March 19 Guide. 2025. official. https://www.desi.lbl.gov/2025/03/19/desi-dr2-results-march-19-guide/
DOI: 未提供
查核範圍：合作團隊提供 DR2 BAO 的一手研究指南，分列低紅移、萊曼 α 與宇宙學綜合分析。

[4] DESI Collaboration. DESI DR2 BAO cosmology results（後驗鏈與極值說明）. 2025. official-data-documentation. https://data.desi.lbl.gov/public/papers/y3/bao-cosmo-params/README.html
DOI: 未提供
查核範圍：核對模型標記 base、base_w_wa、後驗鏈與極值檔的用途，以及底層壓縮似然的連結。

[5] DESI Collaboration, CobayaSampler. DESI DR2 BAO all-tracer Gaussian mean vector. 2025. pinned-author-input. https://raw.githubusercontent.com/CobayaSampler/bao_data/b7b8a36e9bccb063081f811f323cada21ab5fbdd/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt
DOI: 未提供
查核範圍：固定 b7b8a36e 的 13 列距離向量，已下載、讀欄位並投入獨立核算。

[6] DESI Collaboration, CobayaSampler. DESI DR2 BAO all-tracer Gaussian covariance matrix. 2025. pinned-author-input. https://raw.githubusercontent.com/CobayaSampler/bao_data/b7b8a36e9bccb063081f811f323cada21ab5fbdd/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt
DOI: 未提供
查核範圍：與 Y 同版的 13×13 協方差。已下載並用 Cholesky 分解保留觀測間相關。


---

# 巴黎理工 LadHyX｜為何凝聚液滴游向最容易溶解的一側？

Interfacial stress and directed motion in phase-separated droplets

學門：X03, P01, C03
機構：Institut Polytechnique de Paris
關係：第一作者 Etienne Jambon-Puillet 同列 ETH Zürich 與 LadHyX。École polytechnique 說明 LadHyX 隸屬 CNRS、該校及 Institut Polytechnique de Paris，並列 ETH 與 Cornell 合作。此條目沿用本站巴黎理工補充機構紀錄。

狀態：研究導讀，原始結果尚未重現
查核：2026-11-30

## 研究問題

能否用獨立量得的張力斜率及黏度預測液滴速度的符號，並解釋不同溶質梯度引起的反向運動？

同一顆蛋白質凝聚液滴遇到不同溶質，運動方向可以相反。讀圖 2 時先問溶液怎樣改變界面張力，再比較液滴中心的位移與界面流動方向。兩者方向相反正是判斷牽引機制的線索。

## 前沿意義

界面運動、質量交換與背景漂流都能改變影像上的位置。把張力量測、內部示蹤流和滴心位移對齊，才能區分這些機制。

## 先備理論

- 低雷諾數 Stokes 方程
- 相共存與界面張力
- 顯微粒子追蹤與布朗擴散

## 形式系統

```text
∇ₛγ=(∂γ/∂c)∇ₛc；|U| ∝ |Δγ|/η；Pe=|U|R/D滴
```

- R 為液滴半徑，γ 為界面張力，η 為主導黏滯阻力的黏度。
- D滴是整滴的平移擴散係數。

假設：
- 緩變溶質場、黏滯主導，忽略強烈形變；精確比例係數取決於幾何與兩相黏度。

速度與張力差之比有可檢查的單位；運動方向需同時指定溶質梯度與張力斜率。

## 核心理論推導

### 1. 先將溶質梯度投影到滴面

```text
∇ₛc=(I−nnᵀ)∇c
```

法向分量可改變物質交換；沿面的分量才生成切向牽引。由圖 2 的空間方向固定速度正號。 [1](<https://doi.org/10.1038/s41467-024-47889-y>)

成立條件：表面平滑，n 為單位法向量。

### 2. 從共存性質得到張力斜率

```text
∇ₛγ=(∂γ/∂c)∇ₛc
```

用靜置滴的輪廓擬合得到 γ(c)，對每種溶質分別估斜率。同樣的濃度梯度可能給出相反張力梯度。 [1](<https://doi.org/10.1038/s41467-024-47889-y>)

成立條件：局部界面近似平衡；若 pH 與濃度一起變動，此導數沿實驗組成路徑取值。

### 3. 用黏滯阻力平衡界面力

```text
ηU/R ∼ Δγ/R ⇒ |U| ∼ |Δγ|/η
```

界面流向較高張力端；自由滴的平移趨向較低張力區。估算預測符號和量級，比例係數需用完整流場決定。 [1](<https://doi.org/10.1038/s41467-024-47889-y>) [4](<https://doi.org/10.1017/S0022112059000684>)

成立條件：低雷諾數與近球形自由液滴。貼壁或釘扎的滴仍可有內流而無平移。

### 4. 將半徑與溶質條件分開

```text
Δγ ≈ 2R (dγ/dc)(∂c/∂x)
```

同一外加梯度下可用 U/R 對張力斜率分組比較；橫跨液滴的張力差會隨滴徑改變。 [1](<https://doi.org/10.1038/s41467-024-47889-y>)

成立條件：這是線性梯度的編輯尺度估算。分配效應與界面傳質會修改係數。

### 5. 估計定向輸運何時勝過布朗擴散

```text
D滴≈kBT/(6πη外R)，Pe=|U|R/D滴 ∝ (η外/η)R²|Δγ|/(kBT)
```

時間 R/|U| 內，擴散的典型位移和滴徑的比值與 Pe 有關，可按滴徑辨別哪些軌跡最能測試漂移。 [1](<https://doi.org/10.1038/s41467-024-47889-y>) [2](<https://zenodo.org/records/10912624>)

成立條件：在稀相用 Stokes–Einstein 作尺度估算。內部微珠運動測得的是滴內黏度，兩種擴散係數須分開。

## 證據與結果

圖 2 外加梯度中，液滴向氨水和 NaOH 濃度升高的方向移動，遇 NaHCO₃ 則朝相反方向。作者用界面張力與相穩定性的變化統一解釋符號。 [1](<https://doi.org/10.1038/s41467-024-47889-y>)

證據閱讀範圍：full-text
限制：結論適用於該模型的溶液組成；其他界面活性物質可改寫張力斜率。

活性液滴之間觀察到相向移動，靜置液滴內部亦能量到流場。作者將此與溶質改變共存條件所驅動的 Marangoni 流連結。 [1](<https://doi.org/10.1038/s41467-024-47889-y>)

證據閱讀範圍：full-text
限制：圖 4 的追逐或排斥還包含推演。細胞內的主導輸運機制需獨立量測。

## 方法

- 切向應力平衡
- 獨立張力及黏度測量
- 液滴軌跡與內部流場的方向比較

## 未解問題

- 貼壁高度與液滴大小若同時改變，能否用相同平移阻力係數解釋各組 U/R？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-024-47889-y>) [2](<https://zenodo.org/records/10912624>)
- 加入界面吸附後，張力斜率在何種條件才會與溶解度變化脫鉤？可否用二者的獨立量測指出失效區間？（編輯延伸提案）[1](<https://doi.org/10.1038/s41467-024-47889-y>)

## 重現研究設計：由圖 2 的原始數值檢驗運動方向

輸入：期刊 Source Data 的圖 2 欄位、作者 Zenodo README 和代表性影像。

1. 依圖說標出各組濃度增高的方向，以此為 x 正向。
2. 以滴心軌跡估 Uₓ，將靜止背景的漂移扣除，並將釘扎滴單列。
3. 從圖 2e、f 的張力值對相應濃度或 pH 做局部斜率估計，以重抽液滴得到區間。
4. 列出預測 sign(Uₓ)=−sign(∂ₓγ) 與量測符號的逐組比較；個別點保留滴徑與誤差。

基線：比較圖 2 的三種有可辨位移方向的條件，以及圖 4 的方向示意。

診斷：
- 靜止背景的殘餘漂移
- 每組有效獨立滴數
- 斜率區間是否跨零

交付：
- 每種溶質的符號與不確定度表
- 速度對滴徑圖及篩選理由

計算資源：CPU 可處理表格；原作者影像流程需 MATLAB，COMSOL 用於其模擬部分。
範圍：核對方向與尺度關係；圖 2 平移、釘扎內流與在細胞中的推論分開報告。
預期用途：本版已核對圖說與來源清單；此影像和張力重分析尚待執行。

## 本機來源材料

材料清單：sources/global-frontier/G02-004/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41467-024-47889-y>) 依序查圖 2 的溶質、運動方向與張力曲線，式 (1) 的速度估計，以及圖 4 對實測行為和預測行為的區分。
- [2](<https://zenodo.org/records/10912624>) pre-publication 版本含 Codes.zip、代表性原始影像及 README。資料分析用 MATLAB，數值模擬用 COMSOL。
- [3](<https://www.polytechnique.edu/actualites/observation-dun-nouveau-mecanisme-permettant-des-gouttes-de-proteines-de-nager>) 末段列 LadHyX 組織隸屬，導言說明 ETH Zürich 和 Cornell 的合作。
- [4](<https://doi.org/10.1017/S0022112059000684>) J. Fluid Mech. 6, 350–356 的原始熱毛細實驗與推導。摘要說明以溫度梯度改變界面張力；現代實驗改由溶質梯度驅動，兩者的傳輸係數需分別決定。

## 參考文獻

[1] Etienne Jambon-Puillet, Andrea Testa, Charlotta Lorenz, Robert W. Style, Aleksander A. Rebane, Eric R. Dufresne. Phase-separated droplets swim to their dissolution. 2024. peer-reviewed. https://doi.org/10.1038/s41467-024-47889-y
DOI: 10.1038/s41467-024-47889-y
查核範圍：依序查圖 2 的溶質、運動方向與張力曲線，式 (1) 的速度估計，以及圖 4 對實測行為和預測行為的區分。

[2] Etienne Jambon-Puillet. Dialytaxis_Codes&Data. 2024. open-data. https://zenodo.org/records/10912624
DOI: 10.5281/zenodo.10912624
查核範圍：pre-publication 版本含 Codes.zip、代表性原始影像及 README。資料分析用 MATLAB，數值模擬用 COMSOL。

[3] École polytechnique. Observation d’un nouveau mécanisme permettant à des gouttes de protéines de nager. 2024. official. https://www.polytechnique.edu/actualites/observation-dun-nouveau-mecanisme-permettant-des-gouttes-de-proteines-de-nager
DOI: 未提供
查核範圍：末段列 LadHyX 組織隸屬，導言說明 ETH Zürich 和 Cornell 的合作。

[4] N. O. Young, J. S. Goldstein, M. J. Block. The motion of bubbles in a vertical temperature gradient. 1959. peer-reviewed. https://doi.org/10.1017/S0022112059000684
DOI: 10.1017/S0022112059000684
查核範圍：J. Fluid Mech. 6, 350–356 的原始熱毛細實驗與推導。摘要說明以溫度梯度改變界面張力；現代實驗改由溶質梯度驅動，兩者的傳輸係數需分別決定。


---

# TUM／KATRIN｜如何從 β 衰變端點的曲率，為微中子質量定上限？

Endpoint curvature and bounded inference in the KATRIN five-campaign analysis

學門：P08, X06, M06
機構：Technical University of Munich (TUM)
關係：KATRIN 的實驗設在 KIT。TUM 自然科學院記載其 KATRIN 小組與 ORIGINS Data Science Lab 共同處理分析計算，公開資料登錄聯絡人 Christoph Wiesinger 隸屬 TUM。
機構 ni2026-083：KATRIN 的實驗設在 KIT。TUM 自然科學院記載其 KATRIN 小組與 ORIGINS Data Science Lab 共同處理分析計算，公開資料登錄聯絡人 Christoph Wiesinger 隸屬 TUM。 [1](<https://doi.org/10.1126/science.adq9592>) [4](<https://www.nat.tum.de/nat/aktuelles/physik/article/astroteilchenphysik-neutrinos-sind-leichter-als-045-elektronenvolt-c2/>)
狀態：已重算五期事件總數與表 1 七列有效時間，質量擬合尚未重現
查核：2026-11-30

## 研究問題

同一個負的質量平方最佳估計，為何能對應到兩個不同且各有統計定義的 90% 上限？

只差一點能量就到端點的電子，對微中子質量最敏感，計數卻也最稀少。由五期資料的七種運轉組態出發，跟著分析者把電子譜、穿透機率、背景與區間建構一層層接起來。

## 前沿意義

端點偏移、分子末態分布與儀器回應均能改變曲率。大量累積事件必須配合端點外的背景量測，以及不同組態的共同擬合。

## 先備理論

- β 衰變相空間與輕子混合
- 積分式能譜計及響應卷積
- 剖面概似與帶物理邊界的信賴帶

## 形式系統

```text
mβ²=Σᵢ|Uₑᵢ|²mᵢ²；μⱼ=tⱼ[Bⱼ+A∫S(E)R(E,qUⱼ)dE]
```

- μⱼ 表示一個電位點上的期望事件數，R 表示穿透及能量損失的綜合響應。
- E₀ 為端點，tⱼ 為有效時間。本段採 c=1，以 eV 和 eV² 分別表示質量與質量平方。

假設：
- 實驗無法分辨個別輕質量本徵態，採有效電子反微中子質量。
- 各組態的背景、響應及端點依分析模型設定。

測到的是電位掃描的積分計數；曲率所約束的參數是 mβ²。

## 核心理論推導

### 1. 先對末態與混合權重求和

```text
εf=E₀−E−Vf；S(E) ∝ Σf,i Pf |Uₑᵢ|² εf √(εf²−mᵢ²) Θ(εf−mᵢ)
```

分子末態激發會吃掉可用能量，計算允許的微中子相空間後，才在儀器未解析的分量間求和。 [1](<https://doi.org/10.1126/science.adq9592>) [3](<https://doi.org/10.1103/PhysRevD.104.012005>)

成立條件：短能窗內其餘電子相空間與庫侖修正因子緩變，此處略寫。

### 2. 以理想端點解釋形狀

```text
ε√(ε²−mβ²) ≈ ε²−mβ²/2；∫₀ʷS dε ∝ w³/3−mβ²w/2
```

理想階梯穿透、單一末態時，w=E₀−qU。對累積譜的改變近似為線性 w，而端點位移的一階效應約正比於 w²，可利用多電位區分。 [1](<https://doi.org/10.1126/science.adq9592>) [3](<https://doi.org/10.1103/PhysRevD.104.012005>)

成立條件：教育用漸近式。僅在 w 遠大於 mβ 且忽略能損時展開；真正端點要保留根號與閾值。

### 3. 把理想積分換成儀器響應

```text
μcj=tcj[Bcj+Ac∫S(E;mβ²,E₀c)Rc(E,qUcj)dE]
```

c 標示運轉組態。分組保留各自的曝光和背景；在端點之上的測量仍對背景有辨識力。 [5](<https://publikationen.bibliothek.kit.edu/1000177736/156351017>) [3](<https://doi.org/10.1103/PhysRevD.104.012005>) [2](<https://zenodo.org/records/13644900>)

成立條件：響應包括能損與非理想穿透。相同的總計數可能對應不同的電位分布。

### 4. 讓質量平方與干擾參數一起變動

```text
q(m²)=−2 log[L(m²,θ̂m²)/L(m̂²,θ̂)]
```

在固定 m² 的每一步重新最佳化端點、振幅與背景，加入校準約束。若先固定端點再掃質量，曲率會高估資訊量。 [1](<https://doi.org/10.1126/science.adq9592>) [5](<https://publikationen.bibliothek.kit.edu/1000177736/156351017>)

成立條件：編輯以剖面概似說明原理。實作需保留跨組態共享的系統誤差及原作對負 m² 的光譜延伸。

### 5. 反轉接受區並施加物理邊界

```text
CI(x觀)={m²≥0 : x觀∈A₉₀%(m²)}
```

每個真值先定義接受區再反轉成信賴區間。樣本若向負值波動，兩種排列規則處理物理邊界的方式不同，因而給出不同上限。 [5](<https://publikationen.bibliothek.kit.edu/1000177736/156351017>) [3](<https://doi.org/10.1103/PhysRevD.104.012005>)

成立條件：採事先指定的建構及覆蓋率定義；負最佳擬合是資料的統計估計量。

## 證據與結果

前五期、259 個測量日的聯合最佳擬合為 mβ² = −0.14 eV²，不對稱誤差為 +0.13／−0.15 eV²。主要分析用 Lokhov–Tkachov 得到 mβ<0.45 eV（90% 信賴水準）。 [1](<https://doi.org/10.1126/science.adq9592>) [5](<https://publikationen.bibliothek.kit.edu/1000177736/156351017>)

證據閱讀範圍：full-text
限制：結論針對電子味的有效質量。宇宙學常限制的質量總和需要另一種資料與模型。

作者補充材料圖 18 顯示相同資料用 Feldman–Cousins 建構得 0.31 eV 的 90% 上限。 [5](<https://publikationen.bibliothek.kit.edu/1000177736/156351017>)

證據閱讀範圍：full-text
限制：差異源自負估計下的區間建構；應連同預先選用的規則與實驗靈敏度呈現。

## 方法

- 分析七個運轉子集
- 含末態與能損的前向積分
- 帶干擾參數的頻率學區間

## 未解問題

- 若估計端點的校準誤差跨組態相關，哪些相關方向最容易模擬 mβ² 的曲率？（編輯延伸提案）[5](<https://publikationen.bibliothek.kit.edu/1000177736/156351017>) [3](<https://doi.org/10.1103/PhysRevD.104.012005>)
- 在相同的 mβ² 真值與曝光下，兩種區間建構在邊界附近的覆蓋率和平均上限如何隨背景誤差改變？（編輯延伸提案）[5](<https://publikationen.bibliothek.kit.edu/1000177736/156351017>) [3](<https://doi.org/10.1103/PhysRevD.104.012005>)

## 重現研究設計：重算 3,600 萬件的分母，核對表 1 七個有效時間

輸入：本機收錄的 CC BY 4.0 資料檔 KATRIN_data_KNM1-5.json（Zenodo 13644900 v1）與核對腳本 check_counts.py。

1. 在專案根目錄執行 python3 sources/global-frontier/G02-005/check_counts.py。
2. 依 KNM1、KNM2、KNM3-SAP、KNM3-NAP、KNM4-NOM、KNM4-OPT、KNM5 分組；每個電位將 Event_counts 的分區計數相加。
3. 各點的 Live_time 只加一次，以 3600 換算小時。逐組四捨五入到整小時，與表 1 對照。
4. 將未取整的事件數跨組相加，再以百萬為單位四捨五入，比對摘要的 36 million。

基線：原作表 1 依序列 522、694、220、224、835、432、1226 小時，摘要報告約 3,600 萬件。

診斷：
- SHA-256 與官方檔案版本
- 每組有效時間四捨五入誤差低於半小時
- 所有組態的事件數完整加總

交付：
- 逐組曝光與事件數表
- 總事件數與原文精度對照

計算資源：Python 3 標準庫與一般 CPU，可離線執行。
範圍：僅重算公開資料的事件總數與積分有效時間。重新推出質量上限尚須完整響應函數、末態與系統參數、信賴帶。
預期用途：已實際執行，得到 35,712,845 件。七組時間分別是 521.66、694.26、220.16、224.12、834.79、431.75、1225.62 小時，各自取整皆符合表 1。

## 已執行的數值核對

以 Python 3 重算 35,712,845 件事件與表 1 七組有效時間；質量上限須另作聯合擬合。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G02-005/check_counts.py)

## 本機來源材料

材料清單：sources/global-frontier/G02-005/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1126/science.adq9592>) 查 Science 388, 180–185 的五期聯合結果，並用作者完整稿表 1 的 Live time (hrs) 核對分組總數。
- [2](<https://zenodo.org/records/13644900>) 在 v1 的 KATRIN_data_KNM1-5.json 查 Campaigns、Event_counts 與以秒為單位的 Live_time；另一檔是模型輸入。
- [3](<https://doi.org/10.1103/PhysRevD.104.012005>) 讀第 V 節響應函數、第 IX 節聯合擬合及第 X 節區間建構；這篇給第一期的方法來源。
- [4](<https://www.nat.tum.de/nat/aktuelles/physik/article/astroteilchenphysik-neutrinos-sind-leichter-als-045-elektronenvolt-c2/>) 查 TUM、ORIGINS Data Science Lab 的分析協作，以及實驗位於 KIT 的說明。
- [5](<https://publikationen.bibliothek.kit.edu/1000177736/156351017>) 表 1 給七組曝光與有效時間，補充材料圖 18 在同一最佳擬合上比較 Lokhov–Tkachov 與 Feldman–Cousins 信賴帶。

## 跨學門比較閱讀

- 正緲子的磁矩異常如何量到 127 ppb？從進動頻率推到含相關誤差的估計（G02-012）：KATRIN 從端點譜的形狀限制具有物理邊界的質量平方，緲子合作組則從頻率比估計磁矩。對讀兩份公開資料，檢查何時可以用共變異數傳播誤差，何時需要另外建構信賴區間。
- 三種離子電荷如何量出同一個電子捕獲能量？（G04-013）：KATRIN 用氚 β 衰變的電子端點限制微中子質量，PENTATRAP 則給出鈥電子捕獲的中性原子質量差。對照兩個端點的能量預算，區分直接量得的物理量和必須從譜形推斷的參數。

## 參考文獻

[1] KATRIN Collaboration. Direct neutrino-mass measurement based on 259 days of KATRIN data. 2025. peer-reviewed. https://doi.org/10.1126/science.adq9592
DOI: 10.1126/science.adq9592
查核範圍：查 Science 388, 180–185 的五期聯合結果，並用作者完整稿表 1 的 Live time (hrs) 核對分組總數。

[2] Alexey Lokhov, Christoph Wiesinger. Direct neutrino-mass measurement based on 259 days of KATRIN data — KNM1–5 data and inputs. 2024. open-data. https://zenodo.org/records/13644900
DOI: 10.5281/zenodo.13644900
查核範圍：在 v1 的 KATRIN_data_KNM1-5.json 查 Campaigns、Event_counts 與以秒為單位的 Live_time；另一檔是模型輸入。

[3] KATRIN Collaboration. Analysis methods for the first KATRIN neutrino-mass measurement. 2021. peer-reviewed. https://doi.org/10.1103/PhysRevD.104.012005
DOI: 10.1103/PhysRevD.104.012005
查核範圍：讀第 V 節響應函數、第 IX 節聯合擬合及第 X 節區間建構；這篇給第一期的方法來源。

[4] TUM School of Natural Sciences. Astroteilchenphysik: Neutrinos sind leichter als 0,45 Elektronenvolt/c2. 2025. official. https://www.nat.tum.de/nat/aktuelles/physik/article/astroteilchenphysik-neutrinos-sind-leichter-als-045-elektronenvolt-c2/
DOI: 未提供
查核範圍：查 TUM、ORIGINS Data Science Lab 的分析協作，以及實驗位於 KIT 的說明。

[5] KATRIN Collaboration. Direct neutrino-mass measurement based on 259 days of KATRIN data — author manuscript and supplementary material. 2025. author-manuscript. https://publikationen.bibliothek.kit.edu/1000177736/156351017
DOI: 未提供
查核範圍：表 1 給七組曝光與有效時間，補充材料圖 18 在同一最佳擬合上比較 Lokhov–Tkachov 與 Feldman–Cousins 信賴帶。


---

# LMU／eROSITA｜從五千個星系團的選樣，讀出結構成長與早期暗能量

Selection, mass calibration and cosmology in the first eROSITA all-sky survey

學門：E05, M06
機構：Ludwig Maximilians University of Munich (LMU)
關係：2024 年主文將 S. Grandis、D. Gruen、S. Krippendorf 等列在 LMU 物理學院。德國 eROSITA 聯盟由馬普外星物理研究所領導，LMU 參與弱透鏡質量校準。本案以 2024 年主文核對 LMU 關係，另讀 2026 年後續分析。
機構 ni2026-105：2024 年主文將 S. Grandis、D. Gruen、S. Krippendorf 等列在 LMU 物理學院。德國 eROSITA 聯盟由馬普外星物理研究所領導，LMU 參與弱透鏡質量校準。本案以 2024 年主文核對 LMU 關係，另讀 2026 年後續分析。 [1](<https://doi.org/10.1051/0004-6361/202348852>) [3](<https://www.lmu.de/en/about-lmu/structure/central-university-administration/media-relations-and-communications/press-room/press-release/cosmology-on-the-trail-of-great-mysteries-849274fe.html>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-30

## 研究問題

哪些關於結構成長的限制來自星系團豐度本身，哪些取決於質量校準、選擇函數及外加宇宙學資料？

星系團的數量依賴物質聚集程度，也依賴能否在 X 射線背景中被選到。將 2024 年標準宇宙學與 2026 年早期暗能量延伸放在一起讀，可以看見同一星表改變紅移範圍及加入其他探針後，參數的可辨識性如何變動。

## 前沿意義

高質量尾端的陡峭分布放大了質量刻度或偵測純度的偏差。後驗變窄前，必須先說明變窄的方向來自哪一項觀測。

## 先備理論

- 宇宙學體積元素與暗暈質量函數
- 弱重力透鏡的切向剪切
- 具選樣與污染的 Poisson 點過程

## 形式系統

```text
λcl(o)=∫dM dz (dV/dz)(dn/dM)∫dC p(C|M,z) p(o|C,z) P選(C,z,位置)；S₈=σ₈√(Ωm/0.3)
```

- o 表示量測值，C 表示真實計數率，M 表示暗暈質量。
- σ₈ 為半徑 8 h⁻¹ Mpc 的今日線性密度擾動均方根。

假設：
- 以位置代表不同曝光等觀測條件；公式壓縮了天空積分與實際分析的其他觀測量。

數目與質量校準共用同一潛在族群，選樣須傳到預期事件總數。

## 核心理論推導

### 1. 把線性尺度的功率轉為暗暈數量

```text
σ²(R,z)=∫k²P(k,z)|W(kR)|²dk/(2π²)；dN=(dn/dM)dM dV
```

給定宇宙學即可由線性功率和窗函數建立波動幅度，再以模擬校準的質量函數預測各紅移的稀有暗暈。 [1](<https://doi.org/10.1051/0004-6361/202348852>)

成立條件：質量定義須與校準一致，濾波半徑對應質量。

### 2. 把質量散布推進計數率空間

```text
ln C | M,z ∼ Normal(μC(M,z),σX²)
```

高質量端的低質量物件較多，向上散入高計數區的物件會多於逆向散出者。直接反轉一條平均亮度關係會偏移質量。 [1](<https://doi.org/10.1051/0004-6361/202348852>)

成立條件：把內禀散布與量測雜訊分層，兩者均會造成散入。

### 3. 用可偵測機率削減潛在族群

```text
λdet(o)=∫ λtrue(M,z,Ω) p(C|M,z) P選(C,z,Ω) p(o|C,z,Ω) dM dz dΩ dC
```

同一計數率在兩處天空未必同樣顯眼；偵測效率需依調查曝光和擴展源判別建模。 [2](<https://doi.org/10.1051/0004-6361/202449447>) [1](<https://doi.org/10.1051/0004-6361/202348852>)

成立條件：此式用潛變量空間寫選樣；如選擇函數定義在量測空間，需依條件機率次序改寫。

### 4. 從弱透鏡釘住質量刻度

```text
γt(R)=ΔΣ(R)/Σcrit；gₜ=γt/(1−κ)
```

由背景星系形狀估約化剪切，與暗暈剖面共同校準 C–M 關係，可削弱質量偏移與豐度正常化的退化。 [1](<https://doi.org/10.1051/0004-6361/202348852>) [3](<https://www.lmu.de/en/about-lmu/structure/central-university-administration/media-relations-and-communications/press-room/press-release/cosmology-on-the-trail-of-great-mysteries-849274fe.html>)

成立條件：需納入源紅移、剪切校準及質心誤差；不同透鏡調查各有系統誤差。

### 5. 用點過程處理候選者及污染

```text
λtot=λcl+λAGN+λ背景；log L=Σᵢ log λtot(oᵢ)−∫λtot(o)do
```

最後一項使預期天體總數成為實際約束。若只對每個天體的性質做條件擬合，會丟掉豐度的宇宙學資訊。 [1](<https://doi.org/10.1051/0004-6361/202348852>) [2](<https://doi.org/10.1051/0004-6361/202449447>)

成立條件：上式為教學用的強度寫法；原文附錄 A 在多觀測量的混合模型中處理污染。

### 6. 分離單一探針與聯合資料的資訊

```text
p(θ|資料) ∝ π(θ)Lcl(θ)L外部(θ)
```

早期暗能量分率與 H₀ 的退化方向在 CMB、BAO 與低紅移豐度間不同，聯合結果須連同各外部資料的名稱呈列。 [5](<https://doi.org/10.1051/0004-6361/202659894>) [1](<https://doi.org/10.1051/0004-6361/202348852>)

成立條件：只在條件獨立或已建模共變異時能因子化。2026 年的星系團樣本還改用較窄紅移區間。

## 證據與結果

2024 年基準分析取 12,791 平方度內 5,259 個候選星系團，以 DES、KiDS 與 HSC 重疊區域作弱透鏡質量校準，得到 S₈=0.86±0.01、σ₈=0.88±0.02。 [1](<https://doi.org/10.1051/0004-6361/202348852>) [4](<https://erosita.mpe.mpg.de/dr1/AllSkySurveyData_dr1/Catalogues_dr1/BulbulE_DR1/erass1cl_cosmology_v1.1.html>)

證據閱讀範圍：full-text
限制：以上數字適用該 ΛCDM 模型與校準。光子來源、候選星系團與純淨物理族群分屬不同層級。

2026 年 0.1<z<0.45 子樣本單獨限制峰值早期暗能量分率 fEDE<0.3。加入完整外部資料後，作者報告 fEDE = 0.10（+0.04／−0.03），約 3.2σ，H₀=71.4±1.4 km s⁻¹ Mpc⁻¹。 [5](<https://doi.org/10.1051/0004-6361/202659894>)

證據閱讀範圍：abstract
限制：這是特定類軸子模型與聯合資料的結果；該組合排除了距離梯標定資料。由星表的行數不能單獨推出此訊號。

## 方法

- 注入模擬估計選擇函數
- 弱透鏡聯合校準質量
- 以階層模型推斷宇宙學與散布

## 未解問題

- 將星表分成曝光深淺兩組後，在相同紅移和透鏡質量區間，其計數率殘差是否仍隨位置改變？（編輯延伸提案）[1](<https://doi.org/10.1051/0004-6361/202348852>) [2](<https://doi.org/10.1051/0004-6361/202449447>)
- 在共同的低紅移子樣本上改變質量校準先驗，fEDE 與 H₀ 的退化方向是否仍由同一個外部探針打破？（編輯延伸提案）[5](<https://doi.org/10.1051/0004-6361/202659894>) [1](<https://doi.org/10.1051/0004-6361/202348852>)

## 重現研究設計：核對宇宙學子表，量出紅移切樣改變多少資訊

輸入：使用官方 FITS erass1cl_cosmology_v1.1.fits，對照連結資料字典的 HDU1。

1. 以 astropy.io.fits 讀 HDU1，檢查 DETUID 是否唯一，再清點 Z_LAMBDA 與 CR500 的缺值。
2. 保留全部資料的表長，以 [0.1,0.2,…,0.8] 分箱畫紅移分布，邊界值另計。
3. 對同表套 0.1<Z_LAMBDA<0.45，記錄兩次樣本數、CR500 中位數與各箱計數率分位數。
4. 以 Z_LAMBDA_E 做紅移擾動的敏感度檢查，追蹤接近 0.45 邊界的樣本進出，並將其與真正選擇函數的效應分列。

基線：官方 v1.1 資料字典的 5,259 筆與 2024 年主文圖 2 的紅移分布。

診斷：
- DETUID 重複數
- 紅移邊界處理
- 各箱候選數及計數率分布

交付：
- 可重跑的選樣條件與筆數表
- 完整與低紅移樣本的比較圖

計算資源：CPU，Python、Astropy 和 NumPy；資料表約 1 MB。
範圍：能檢查樣本定義，完整後驗仍需弱透鏡資料、響應與聯合概似。
預期用途：本版已核對官方資料欄位、選樣條件及文獻結果；FITS 實作與宇宙學後驗仍待重跑。

## 本機來源材料

材料清單：sources/global-frontier/G02-006/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1051/0004-6361/202348852>) 第 3、4 節及附錄 A 給選樣與污染概似，第 7 節給不同模型限制。作者欄節錄，機構對照編號 5、6。
- [2](<https://doi.org/10.1051/0004-6361/202449447>) 查選擇函數如何依賴曝光、紅移和 X 射線性質，並區分 eRASS1 與 eFEDS 的調查條件。
- [3](<https://www.lmu.de/en/about-lmu/structure/central-university-administration/media-relations-and-communications/press-room/press-release/cosmology-on-the-trail-of-great-mysteries-849274fe.html>) 核對聯盟分工、LMU 與 DES–eROSITA 質量校準合作。
- [4](<https://erosita.mpe.mpg.de/dr1/AllSkySurveyData_dr1/Catalogues_dr1/BulbulE_DR1/erass1cl_cosmology_v1.1.html>) HDU1 列 DETUID、Z_LAMBDA、Z_LAMBDA_E、CR500 及上下界；這是 5,259 筆宇宙學子表。
- [5](<https://doi.org/10.1051/0004-6361/202659894>) 對照星系團單獨與外部資料聯合的結果。作者稿 arXiv:2609.07834 摘要列 0.1<z<0.45 的切樣及最強聯合訊號。

## 跨學門比較閱讀

- 勞倫斯柏克萊國家實驗室與 DESI 如何用聲學標尺檢驗暗能量演化？（G02-003）：DESI 以聲學標尺測量距離，eROSITA 以星系團數量限制結構成長。比較兩篇的似然函數，逐項指出哪一項含選樣函數、哪一項含聲學尺度，以及哪些外部資料在兩份聯合分析中重疊。

## 參考文獻

[1] V. Ghirardini, E. Bulbul, E. Artis, S. Grandis, D. Gruen, S. Krippendorf. The SRG/eROSITA all-sky survey: Cosmology constraints from cluster abundances in the western Galactic hemisphere. 2024. peer-reviewed. https://doi.org/10.1051/0004-6361/202348852
DOI: 10.1051/0004-6361/202348852
查核範圍：第 3、4 節及附錄 A 給選樣與污染概似，第 7 節給不同模型限制。作者欄節錄，機構對照編號 5、6。

[2] N. Clerc, J. Comparat, R. Seppi. The SRG/eROSITA All-Sky Survey: X-ray selection function models for the eRASS1 galaxy cluster cosmology. 2024. peer-reviewed. https://doi.org/10.1051/0004-6361/202449447
DOI: 10.1051/0004-6361/202449447
查核範圍：查選擇函數如何依賴曝光、紅移和 X 射線性質，並區分 eRASS1 與 eFEDS 的調查條件。

[3] LMU Munich. Cosmology: On the trail of great mysteries. 2024. official. https://www.lmu.de/en/about-lmu/structure/central-university-administration/media-relations-and-communications/press-room/press-release/cosmology-on-the-trail-of-great-mysteries-849274fe.html
DOI: 未提供
查核範圍：核對聯盟分工、LMU 與 DES–eROSITA 質量校準合作。

[4] eROSITA-DE Consortium. Data Model: erass1cl_cosmology_v1.1. 2024. open-data. https://erosita.mpe.mpg.de/dr1/AllSkySurveyData_dr1/Catalogues_dr1/BulbulE_DR1/erass1cl_cosmology_v1.1.html
DOI: 未提供
查核範圍：HDU1 列 DETUID、Z_LAMBDA、Z_LAMBDA_E、CR500 及上下界；這是 5,259 筆宇宙學子表。

[5] J. Strunk, E. Artis, E. Bulbul, S. Grandis. The SRG/eROSITA All-Sky Survey: Early dark energy and Hubble constant from the cluster mass function. 2026. peer-reviewed. https://doi.org/10.1051/0004-6361/202659894
DOI: 10.1051/0004-6361/202659894
查核範圍：對照星系團單獨與外部資料聯合的結果。作者稿 arXiv:2609.07834 摘要列 0.1<z<0.45 的切樣及最強聯合訊號。


---

# CERN／ATLAS｜從兩個輕子方向，如何見證頂夸克自旋糾纏？

From lepton opening angles to a fiducial top-quark entanglement witness

學門：P08, X05
機構：European Organization for Nuclear Research (CERN)
關係：作者是 ATLAS Collaboration。實驗以 CERN 的 LHC 碰撞資料進行，合作包含 CERN 與全球多所大學及實驗室。CMS 的獨立量測另列為比較文獻。
機構 ni2026-278：作者是 ATLAS Collaboration。實驗以 CERN 的 LHC 碰撞資料進行，合作包含 CERN 與全球多所大學及實驗室。CMS 的獨立量測另列為比較文獻。 [1](<https://doi.org/10.1038/s41586-024-07824-z>) [3](<https://home.cern/lhc-experiments-cern-observe-quantum-entanglement-highest-energy-yet/>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-30

## 研究問題

排除經典可分混合態需要什麼不等式，以及如何將它與接受度、重建偏差及強子化後的量測放在同一尺度？

頂夸克在自旋資訊被強子化洗去以前就衰變。分析者從兩條帶電輕子的方向取得角分布，再將理論的可分態邊界映射到真正在偵測器中可接受的相空間。

## 前沿意義

角度正相關本身不足以證明糾纏。即使已有量子態空間的判據，將資料校正與理論邊界的摺積漏掉其一，就會比較到不同物理層次。

## 先備理論

- 雙量子位密度矩陣與 Bloch 向量
- 頂夸克衰變的自旋分析力
- 碰撞資料的 fiducial 相空間與校準

## 形式系統

```text
Cᵢⱼ=Tr[ρ(σᵢ⊗σⱼ)]，D=tr(C)/3；D=−3⟨cosφ⟩
```

- σᵢ 為 Pauli 矩陣，φ 是正、負帶電輕子各在其母粒子靜止系定義的方向夾角。
- D 在理論、粒子與偵測器層級的量測值須分別標示。

假設：
- 最後一式是 ATLAS 使用的符號慣例；理想角分布的推導取帶電輕子自旋分析力為單位大小。

在共同的正交自旋基底，可分混合態的關聯跡有下界；用合適的衰變角分布即可讀出。

## 核心理論推導

### 1. 由乘積態取得可分態界

```text
Cᵢⱼ=aᵢbⱼ ⇒ tr C=a·b ≥ −|a||b| ≥ −1
```

兩個單粒子的 Bloch 向量長度各不超過一，所有乘積態皆滿足跡的下界。可分混態是乘積態的凸組合，線性期望不會超出此界。 [2](<https://doi.org/10.1140/epjp/s13360-021-01902-1>) [1](<https://doi.org/10.1038/s41586-024-07824-z>)

成立條件：兩個粒子的自旋軸要依同一慣例對應。

### 2. 檢查判據在單重態及混態的表現

```text
ρ=p|ψ⁻⟩⟨ψ⁻|+(1−p)I₄/4 ⇒ C=−pI₃ ⇒ D=−p
```

單重態的三個對角關聯都是 −1，白雜訊對此張量無貢獻。當 p>1/3 時超出可分界，可用這組人造狀態驗證程式的歸一化。 [2](<https://doi.org/10.1140/epjp/s13360-021-01902-1>)

成立條件：編輯的解析測試族；此處沒有假定實際樣本就是 Werner 態。

### 3. 從夾角分布積出關聯跡

```text
x=cosφ，p(x)=(1−Dx)/2 ⇒ ⟨x⟩=−D∫₋₁¹x²dx/2=−D/3
```

在兩個母粒子的靜止系定義方向後，積去共同轉向，角分布的一階矩只留下跡。要先處理參考系，實驗室內兩條徑跡的夾角不是此處的 x。 [2](<https://doi.org/10.1140/epjp/s13360-021-01902-1>) [1](<https://doi.org/10.1038/s41586-024-07824-z>)

成立條件：公式用於理想自旋分析及完整角接受度；資料經選擇後需校準。

### 4. 用重加權建立偵測器到粒子層級的映射

```text
Ddet=−3 Σⱼ wⱼ xⱼ/Σⱼwⱼ；Dpart=a+bDdet
```

在各不變質量窗中以模板改變 D，將偵測器平均值與 fiducial 粒子平均值配對。扣除背景後，從數據沿圖 2a 的曲線插值。 [1](<https://doi.org/10.1038/s41586-024-07824-z>)

成立條件：示意第一式的權重包括背景處理。不同質量窗與系統變化有各自的校準。

### 5. 同樣處理可分態邊界

```text
Dlim,particle=Fshower(Dlim,parton=−1/3)
```

實驗將理想可分界經強子化與選樣映入粒子層級。訊號區用 Powheg+Pythia 得 −0.322±0.009，替代的 Powheg+Herwig 約 −0.27。 [1](<https://doi.org/10.1038/s41586-024-07824-z>)

成立條件：原文比較兩個簇射模型。替代值是敏感度檢查，不能把兩者當獨立量測平均。

## 證據與結果

340<m(t t̄)<380 GeV 的訊號區得到 D=−0.537±0.002（統計）±0.019（系統），超越可分假設五個標準差。原始樣本為 13 TeV、140 fb⁻¹。 [1](<https://doi.org/10.1038/s41586-024-07824-z>)

證據閱讀範圍：full-text
限制：排除可分態的檢驗含模型及偵測器校準，不構成無漏洞 Bell 實驗。

在 380–500 GeV 及 500 GeV 以上的驗證區，D 中心值分別為 −0.265 和 −0.093。表 1 顯示訊號區的模型誤差 0.017，是主要系統項。 [1](<https://doi.org/10.1038/s41586-024-07824-z>)

證據閱讀範圍：full-text
限制：三個質量窗使用各自的樣本選擇和校準；不能以等權平均代表整個碰撞截面。

## 方法

- 自旋關聯張量的跡
- 重加權模板及分區線性校準
- 跨生成器比較強子化模型

## 未解問題

- 接近產生閾值時，非相對論 QCD 修正會如何改變模板形狀及角分布校準？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-024-07824-z>)
- 若不同簇射排序改變可分界，能否建造對兩種生成器都穩定、而仍有足夠統計力的角度組合？（編輯延伸提案）[1](<https://doi.org/10.1038/s41586-024-07824-z>) [4](<https://doi.org/10.1088/1361-6633/ad7e4d>)

## 重現研究設計：用解析角分布先校驗 D，再判讀圖 2 的三個質量區

輸入：Afik 與 de Nova 理論式，ATLAS 圖 1、2 及表 1；為理論測試自建等寬 x 分箱。

1. 選 p=0、1/3、1 三個測試點，令 D=−p。由 P[a,b]=(b−a)/2−D(b²−a²)/4 產生各箱精確機率。
2. 計算各箱一階矩積分後求 D估=−3Σ∫箱 x p(x)dx，對照輸入值。另用箱中心近似，改變箱數以量化分箱偏差。
3. 列出圖 2 每個質量窗的觀測值、預期值和對應校準方式，將 parton 與 particle 邊界放入不同欄。
4. 針對訊號窗，分別計算 Dobs−Dlim 在兩種簇射模型下的位移。以表 1 主導誤差解釋變動，不用兩個均值除以單一誤差充作發表顯著性。

基線：解析分布應給出 D估=D，訊號區的粒子層級出版值為 −0.537。

診斷：
- 總機率是否等於一
- D估 對箱數的穩定性
- 比較兩端的相空間定義是否一致

交付：
- 解析真假值對照表
- 三個質量窗與兩種邊界的對照表

計算資源：一般 CPU 的 Python 或試算表即可執行解析積分。
範圍：檢查符號、分箱與物理層級。原始事件重建、生成器模擬及實驗校準需 ATLAS 資源。
預期用途：本輪完成文獻與校準定義核對，尚未重跑 ATLAS 的事件分析。

## 本機來源材料

材料清單：sources/global-frontier/G02-007/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://doi.org/10.1038/s41586-024-07824-z>) 查圖 1 的偵測器角分布、圖 2 的粒子層級校準、表 1 的系統誤差，以及方法中的重加權與粒子簇射比較。
- [2](<https://doi.org/10.1140/epjp/s13360-021-01902-1>) 讀密度矩陣與角分布兩段，核對關聯張量的跡和 D<−1/3 的充分判據。
- [3](<https://home.cern/lhc-experiments-cern-observe-quantum-entanglement-highest-energy-yet/>) 此為 CERN 的 2024 年共同公告，分別指向 ATLAS 與 CMS 的觀測和實驗所在地。
- [4](<https://doi.org/10.1088/1361-6633/ad7e4d>) 作為獨立實驗比較，先核對各自的訊號區與模板方法，再討論兩個實驗的數值。

## 參考文獻

[1] ATLAS Collaboration. Observation of quantum entanglement with top quarks at the ATLAS detector. 2024. peer-reviewed. https://doi.org/10.1038/s41586-024-07824-z
DOI: 10.1038/s41586-024-07824-z
查核範圍：查圖 1 的偵測器角分布、圖 2 的粒子層級校準、表 1 的系統誤差，以及方法中的重加權與粒子簇射比較。

[2] Yoav Afik, Juan Ramón Muñoz de Nova. Entanglement and quantum tomography with top quarks at the LHC. 2021. peer-reviewed. https://doi.org/10.1140/epjp/s13360-021-01902-1
DOI: 10.1140/epjp/s13360-021-01902-1
查核範圍：讀密度矩陣與角分布兩段，核對關聯張量的跡和 D<−1/3 的充分判據。

[3] CERN. LHC experiments at CERN observe quantum entanglement at the highest energy yet. 2024. official. https://home.cern/lhc-experiments-cern-observe-quantum-entanglement-highest-energy-yet/
DOI: 未提供
查核範圍：此為 CERN 的 2024 年共同公告，分別指向 ATLAS 與 CMS 的觀測和實驗所在地。

[4] CMS Collaboration. Observation of quantum entanglement in top quark pair production in proton–proton collisions at √s = 13 TeV. 2024. peer-reviewed. https://doi.org/10.1088/1361-6633/ad7e4d
DOI: 10.1088/1361-6633/ad7e4d
查核範圍：作為獨立實驗比較，先核對各自的訊號區與模板方法，再討論兩個實驗的數值。


---

# 小角尺度的宇宙剪切，能把物質功率譜受星系回饋抑制的幅度限制到多少？

Reading baryonic suppression through the small-scale HSC shear kernel

學門：E05, P06, M06, X01
機構：The University of Tokyo (UTokyo)
關係：第一作者 Ryo Terasawa 於論文署名東京大學物理系及同校 Kavli IPMU。資料源自 Subaru HSC 國際巡天，形狀校正、共變異數及宇宙學分析由跨機構團隊完成。
機構 ni2026-016：第一作者 Ryo Terasawa 於論文署名東京大學物理系及同校 Kavli IPMU。資料源自 Subaru HSC 國際巡天，形狀校正、共變異數及宇宙學分析由跨機構團隊完成。 [1](<https://arxiv.org/html/2403.20323>) [2](<https://hsc-release.mtk.nao.ac.jp/doc/index.php/s19a-shape-catalog-pdr3/>)
狀態：研究導讀，尚未重現
查核：2026-11-30

## 研究問題

在同一片天空改變最小角距時，S₈ 的變化是否超過共同樣本本來就會有的波動？哪個三維波數範圍能由這個變化辨識？

星系對的角距從 7.1 角分縮到 0.28 角分，會讓不同尺度的物質分布進入剪切統計量。Terasawa 等人用四個紅移層比較尺度切割，問晚期物質結團偏低，究竟能由多少星系的重子回饋解釋。

## 前沿意義

星系噴流及氣體外移改變暈內物質輪廓；調低結構成長振幅也會減弱透鏡訊號。兩者的尺度依賴不同，但二維天空投影與有限的統計精度會抹平差異。

## 先備理論

- 自旋二場的切向／交叉剪切與貝塞爾函數
- Limber 近似與分層引力透鏡效率
- 含共變異數的似然及干擾參數邊際化

## 形式系統

```text
ξ₊,₋(θ)=∫ℓ dℓ Cᴱ(ℓ) J₀,₄(ℓθ)/(2π)
```

- θ 用弧度；ξ₊ 對應 J₀，ξ₋ 對應 J₄。Cᴱ 為由質量透鏡產生的 E 模角功率譜。
- S₈=σ₈√(Ωₘ/0.3)；B(k,z) 為含重子回饋與僅含重力模型的物質功率比。

假設：
- 平坦背景、平天近似；此式單列 E 模。實際擬合還須建模形狀校正、紅移及星系內稟排列。

縮小 θ 會改變一整段波數的權重，因此功率比須經前向投影後才能與量測比較。

## 核心理論推導

### 1. 把形狀轉到星系對的相對座標

```text
ξ±ⁱʲ(θ)=⟨γₜⁱγₜʲ ± γ×ⁱγ×ʲ⟩θ
```

連接一對星系的直線決定切向基底。將乘積依角距分組後，隨機形狀在平均時消退，兩條相近視線共享的前景密度會保留。 [1](<https://arxiv.org/html/2403.20323>) [4](<https://journals.aps.org/prd/abstract/10.1103/PhysRevD.108.123518>)

成立條件：實務上須用權重、剪切響應和加性校正；相鄰角距的星系對可以共享星系。

### 2. 把三維物質功率沿視線積分

```text
Cᴳᴳᵢⱼ(ℓ)≈∫dχ Wᵢ(χ)Wⱼ(χ)Pₘ((ℓ+½)/χ,z)/χ²
```

每一層的來源分布決定效率 Wᵢ。即使 ℓ 已知，不同前景距離 χ 仍將它映到不同三維波數。 [1](<https://arxiv.org/html/2403.20323>) [4](<https://journals.aps.org/prd/abstract/10.1103/PhysRevD.108.123518>)

成立條件：這是平坦宇宙、Born 與 Limber 近似下的透鏡項，χ 和 P 的長度單位需一致。

### 3. 從 E 模取得兩個實空間核

```text
δξ±=∫ℓ dℓ J₀,₄(ℓθ)δCᴳᴳᵢⱼ(ℓ)/(2π)
```

將 δPₘ=P重力(B−1) 代入前一步後積分。J₀ 和 J₄ 的振盪及零點解釋了同一回饋模型對 ξ₊ 和 ξ₋ 的影響何以不同。 [1](<https://arxiv.org/html/2403.20323>)

成立條件：兩個積分都需覆蓋足夠寬的 ℓ；截斷高頻時要以更細網格檢查收斂。

### 4. 同時切資料和共變異數

```text
dₛ=Mₛd，Cₛ=MₛCMₛᵀ，χ²ₛ=(dₛ−mₛ)ᵀ Cₛ⁻¹(dₛ−mₛ)
```

Mₛ 保留指定層對、分量及角距。只縮短向量、只改理論或抽錯共變異數的列序，都會得到具有錯誤尺度權重的擬合。 [1](<https://arxiv.org/html/2403.20323>) [3](<https://github.com/RyoTerasawa/HSC-Y3-cosmic-shear-small-scales>)

成立條件：mₛ 使用相同遮罩；比較後驗時沿用各切割的先驗、資料校正及共變異數處理。

### 5. 區分共同天空的位移與回饋訊號

```text
Var(ΔS₈)=Var(S小)+Var(S大)−2Cov(S小,S大)
```

把同一套模擬各做大、小尺度擬合，再量測差值。兩個擬合共享大部分資料，獨立抽兩個後驗會遺失最後的共變項。 [1](<https://arxiv.org/html/2403.20323>)

成立條件：此恆等式針對重複資料集的估計值。圖 8 的共同雜訊實驗提供判讀基準；S₈ 是一維縮約，不能取代完整殘差。

## 證據與結果

最小尺度分析中，僅含重力的模型擬合優度約 p=0.02。圖 6–8 比較四種角距切割，S₈ 的移動未達作者模擬所認定的顯著程度。 [1](<https://arxiv.org/html/2403.20323>)

證據閱讀範圍：full-text
限制：偏小的 p 值值得檢查殘差；它既不是模型為真的機率，也不提供未建模物理的唯一解。

圖 11 的六參數 HMCode20 分析容許 k≈1 h Mpc⁻¹ 的功率抑制達約 5%。論文同時指出，要用回饋將 HSC 與 Planck 推論完全拉近，示例模型要在該波數抑制約 25%。 [1](<https://arxiv.org/html/2403.20323>)

證據閱讀範圍：full-text
限制：5% 是給定回饋形狀、先驗與資料下的推論幅度；不可當成任意紅移、任意回饋模型的通用上界。

## 方法

- 對四層來源星系的形狀量測估計剪切二點函數，對 ξ₊、ξ₋ 分別施加角距遮罩。
- 對不同尺度切割使用同一組前向模型，將暗物質模擬及含重子回饋模型投影至可觀測向量。
- 以帶雜訊的共同模擬樣本估計不同切割間的 S₈ 位移分布，再比較實際觀測。

## 未解問題

- 將紅移分布的偏移與 B(k,z) 的演化同時放寬後，哪些層對仍有能力區分兩者？（編輯延伸提案）[1](<https://arxiv.org/html/2403.20323>) [4](<https://journals.aps.org/prd/abstract/10.1103/PhysRevD.108.123518>)
- 若改以星系團氣體觀測約束回饋，同一回饋模型能否同時預測 ξ₋ 的小尺度殘差與圖 11 的功率比？（編輯延伸提案）[1](<https://arxiv.org/html/2403.20323>)

## 重現研究設計：從作者資料向量核對四種尺度切割

輸入：共同巡天的 S19A 頁、Terasawa 的小尺度資料庫、該庫指定的 CosmoSIS likelihood，以及論文表 1 的尺度範圍。

1. 記錄作者資料庫版本，依 README 對應小尺度資料與 likelihood。核對層對、角距及 ξ 正負分量的排列。
2. 依表 1 分別建立四組遮罩；同一索引裁切理論、資料及共變異數，逐一核對維度和正定性。
3. 先固定宇宙學及校正參數，只改 B(k,z)，比較模型向量與白化殘差。再開放干擾參數，以相同先驗重新取樣。
4. 用同一組模擬串聯四個切割，檢查最小切割的 S₈ 位移落在配對模擬分布何處。

基線：先用 Li 等人原始尺度，再與本文圖 6–8、11 比較。

診斷：
- 確認角度由角分轉為弧度，且小尺度 ξ₋ 使用正確的 J₄。
- 將共變矩陣分解後檢查殘差；分別記錄資料長度與有效自由度。

交付：
- 四種切割的後驗與配對位移圖。
- 分層、分角距的白化殘差及回饋參數敏感度表。

計算資源：向量檢查可在筆電完成；宇宙學後驗與模擬需額外套件和計算時間。
範圍：公開來源及分析設計已核對，這次未執行宇宙學取樣。
預期用途：可分開評估尺度切割引入的變異與回饋模型的偏移，並與作者的模擬包絡逐一比較。

## 本機來源材料

材料清單：sources/global-frontier/G02-008/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [4](<https://journals.aps.org/prd/abstract/10.1103/PhysRevD.108.123518>) 先看較大角距的實空間基準及其 S₈ 參數。
- [5](<https://doi.org/10.1103/PhysRevD.108.123519>) 用同一天空的傅立葉分析辨認共同資料與不同觀測核。
- [1](<https://arxiv.org/html/2403.20323>) 讀 §III–VI 與圖 6–8、11。
- [2](<https://hsc-release.mtk.nao.ac.jp/doc/index.php/s19a-shape-catalog-pdr3/>) 找 S19A 小尺度資料發布與應搭配的管線。
- [3](<https://github.com/RyoTerasawa/HSC-Y3-cosmic-shear-small-scales>) 核對實際的資料向量與 likelihood 設定。

## 參考文獻

[1] Ryo Terasawa 等. Exploring the baryonic effect signature in the Hyper Suprime-Cam Year 3 cosmic shear two-point correlations on small scales: The S₈ tension remains present. 2025. peer-reviewed. https://arxiv.org/html/2403.20323
DOI: 10.1103/PhysRevD.111.063509
查核範圍：期刊 DOI 對應 2025 年正式版，此處連至可讀公式的作者全文。核對署名、§III–VI、圖 6–8 與 11。

[2] Hyper Suprime-Cam Subaru Strategic Program. S19A Shape Catalog (PDR3). 頁面未標年份. official. https://hsc-release.mtk.nao.ac.jp/doc/index.php/s19a-shape-catalog-pdr3/
DOI: 未提供
查核範圍：巡天資料發布頁 Baryonic feedback 段落列作者資料庫與 CosmoSIS likelihood，並區分其與早先 Y3 資料產品。

[3] Ryo Terasawa. HSC-Y3-cosmic-shear-small-scales. 頁面未標年份. official. https://github.com/RyoTerasawa/HSC-Y3-cosmic-shear-small-scales
DOI: 未提供
查核範圍：HSC 指定之作者資料庫，供小角尺度向量與 likelihood 設定使用；此頁記錄連結，未執行管線。

[4] Xiangchong Li 等. Hyper Suprime-Cam Year 3 results: Cosmology from cosmic shear two-point correlation functions. 2023. peer-reviewed. https://journals.aps.org/prd/abstract/10.1103/PhysRevD.108.123518
DOI: 10.1103/PhysRevD.108.123518
查核範圍：比較同一調查較保守的角距範圍、紅移先驗與實空間 S₈。

[5] Roohi Dalal 等. Hyper Suprime-Cam Year 3 results: Cosmology from cosmic shear power spectra. 2023. peer-reviewed. https://doi.org/10.1103/PhysRevD.108.123519
DOI: 10.1103/PhysRevD.108.123519
查核範圍：HSC 指定並讀的傅立葉空間原作，核對其功率譜設定及 S₈，比較同一樣本的不同統計量。


---

# 銀河核球前有多少質量？用 MOA-II 九年的透鏡事件區分發生率與光深

Microlensing toward the Galactic bulge: reconstructing optical depth and rate from MOA-II

學門：P06, E05, M06, X06
機構：The University of Osaka (UOsaka)
關係：論文列前三位作者 Kansuke Nunota、Takahiro Sumi、Naoki Koshimoto 均屬大阪大學理學研究科宇宙地球科學專攻。MOA-II 在紐西蘭 Mount John 天文台進行觀測，多國合作團隊共同產生測光資料。
機構 ni2026-094：論文列前三位作者 Kansuke Nunota、Takahiro Sumi、Naoki Koshimoto 均屬大阪大學理學研究科宇宙地球科學專攻。MOA-II 在紐西蘭 Mount John 天文台進行觀測，多國合作團隊共同產生測光資料。 [1](<https://doi.org/10.3847/1538-4357/ada352>) [2](<https://ir.library.osaka-u.ac.jp/repo/ouka/all/101061/?lang=1>)
狀態：來源表格數值已核對
查核：2026-11-30

## 研究問題

為何事件次數上升與光深上升對星系結構有不同意義？若銀心附近的恆星嚴重混疊，如何分辨是真有更多透鏡或只是被監測恆星數估得太少？

遠星被前景天體放大，從一段光變就能量出特徵時間，卻不能單獨定出透鏡質量。研究者統計 2006–2014 年的事件，分別量測每顆星每年的透鏡次數，以及任一時刻受透鏡放大的機率。

## 前沿意義

銀河核球的密度和相對速度都影響觀測，但在事件持續時間中具有不同權重。把光深、發生率及平均時間一起做閉合檢查，可以追查模型和星數校正的偏差。

## 先備理論

- 點質量透鏡、愛因斯坦角半徑與直線相對運動
- 逆機率加權、Poisson 點過程
- 星等限制、紅團簇巨星與擁擠場測光

## 形式系統

```text
Γ̂=Σᵢ1/εᵢ ÷ (N★T)，τ̂=(π/2)Σᵢ(tᴱ,ᵢ/εᵢ) ÷ (N★T)
```

- T 是有效調查基準長度，N★ 是所選星等範圍內的監測星數；εᵢ 是事件被選中的機率。
- tᴱ 是愛因斯坦半徑穿越時間，τ 為瞬時無量綱占比，Γ 單位為每星每年。

假設：
- 以上為 u₀<1、單透鏡事件校正前的估計。tᴱ 與 T 的時間單位須相同；正式表另含雙透鏡修正。

兩個估計共用星時曝光，τ 多一個持續時間因子，因此長事件對它的影響較大。

## 核心理論推導

### 1. 從質量與運動到觀測時間

```text
θᴱ²=(4GM/c²)Dₗₛ/(DₗDₛ)，tᴱ=θᴱ/μrel
```

前景質量決定角截面；透鏡相對源星的角速度 μrel 決定穿越它所需的時間。相同 tᴱ 可以對應不同質量、距離及速度。 [1](<https://doi.org/10.3847/1538-4357/ada352>)

成立條件：幾何光學、點質量及銀河內距離 Dₗₛ=Dₛ−Dₗ；此處先忽略視差及有限源尺度。

### 2. 由弦長導出 π/2

```text
Δt(u₀)=2tᴱ√(1−u₀²)，∫₀¹ Δt du₀=(π/2)tᴱ
```

對一批通過愛因斯坦圓的直線軌跡，撞擊參數 u₀ 對事件均勻。圓內的平均停留時間等於平均弦長除以橫向速度。 [1](<https://doi.org/10.3847/1538-4357/ada352>)

成立條件：均勻分布適用於事件軌跡，隨機時刻的面積抽樣則有不同權重；先校正儀器對 u₀ 的選擇。

### 3. 用逆效率恢復遭漏掉的事件數

```text
E[1det/εᵢ | tᴱ,ᵢ]=1，Γ̂=(N★T)⁻¹Σdet εᵢ⁻¹
```

短事件可能落在兩次曝光間，極長事件也可能跨越觀測窗。以同一選樣下的注入回收機率除回去，每筆才代表相應數量的母體事件。 [1](<https://doi.org/10.3847/1538-4357/ada352>) [3](<https://arxiv.org/abs/2303.08279>)

成立條件：各視場的效率要按其星等與觀測節奏計算。ε 接近零時不宜外推至未採樣的族群。

### 4. 追查分母造成的空間梯度

```text
若 N★,估=fN★,真，則 Γ̂估/Γ̂真=τ̂估/τ̂真=1/f
```

若擁擠視場漏算源星，兩個量會一同升高。比較紅團簇巨星的星數和光度函數可判定此誤差是否隨銀緯改變。 [1](<https://doi.org/10.3847/1538-4357/ada352>) [4](<https://arxiv.org/abs/1603.05797>)

成立條件：此比例假設事件集合與 ε 不變，實際重估星等與混光時應同時重算效率。

### 5. 把表中的光深與發生率還原為加權平均時間

```text
⟨tᴱ⟩ε=(2/π)(τ表/Γ表)(1.06/1.09)
```

作者以 1.09 補償雙透鏡對光深的影響、以 1.06 補償發生率。先消去兩種修正，兩個加權估計相除便消去 N★T。 [1](<https://doi.org/10.3847/1538-4357/ada352>)

成立條件：須使用相同視場與星等的兩欄。gb9 的 τ=2.19×10⁻⁶、Γ=21.63×10⁻⁶ yr⁻¹；以 365.25 日換算得 22.89 日，與表 1 的 22.86 日差約 0.03 日，兩欄只保留兩位小數。

## 證據與結果

選樣含 3,525 件事件，源星 Iₛ<21.4。圖 2a 以 |l|<5° 估得 |b|=3° 處 τ₀=(1.75±0.04)×10⁻⁶，銀緯指數係數 0.34±0.02 每度。 [1](<https://doi.org/10.3847/1538-4357/ada352>)

證據閱讀範圍：full-text
限制：巡天涵蓋的 22 個視場並非全部納入表 1，有兩個視場及部分子場因紅團簇無法辨識而剔除；結果受納入的源星分布影響。

在圖 2b 所採 |l|<3° 範圍，作者的參數擬合給出 Γ₀=(16.08±0.28)×10⁻⁶ 每星每年、緯度係數 0.44±0.02 每度。 [1](<https://doi.org/10.3847/1538-4357/ada352>)

證據閱讀範圍：full-text
限制：比較圖 2a 與 2b 時要保留銀經切割差別。表 2 的分箱與子場 Poisson 擬合也不是同一個估計量。

## 方法

- 從光變求 tᴱ 並採用既定 CR2 選樣，再排除 tᴱ≤1 日的候選短事件。
- 以影像注入與回收估計效率，透過紅團簇校正光度函數及源星數。
- 對光深以事件數 Poisson 重抽樣建立分箱分布，對發生率依期望事件數擬合銀緯梯度。

## 未解問題

- 若用深度更高、星數更完整的獨立影像校正各子場，緯度梯度的變化會集中在哪些擁擠視場？（編輯延伸提案）[1](<https://doi.org/10.3847/1538-4357/ada352>) [4](<https://arxiv.org/abs/1603.05797>)
- 對同一資料同時擾動短事件效率與速度分布，Γ 與 τ 的聯合後驗能否區分速度變動和質量密度變動？（編輯延伸提案）[1](<https://doi.org/10.3847/1538-4357/ada352>) [3](<https://arxiv.org/abs/2303.08279>)

## 重現研究設計：用表 1 的兩欄回推出 gb1 與 gb9 的事件時間

輸入：正式論文表 1、§3.2 雙透鏡修正、式 (8)–(9) 及源星計數的對照研究。

1. 取 gb1 的 τ、Γ 為 1.68、12.86；gb9 為 2.19、21.63。兩行的比例中，共同的 10⁻⁶ 會抵消。
2. 在試算表逐列輸入 =(2/PI())*(光深/發生率)*(1.06/1.09)*365.25，單位為日。 離線亦可在專案根目錄執行 python3 sources/global-frontier/G02-009/check_field_times.py。
3. 實際算得 gb1 約 29.54 日、gb9 約 22.89 日。與表 1 的 29.47、22.86 日比對，再依原欄位顯示精度傳播捨入範圍。
4. 若擴充到圖 2，先依各面板銀經重新切資料，逐項區分分箱光深估計與依子場事件數的似然。

基線：表 1 的 ⟨tᴱ⟩ 欄與圖 2 的銀經選擇。

診斷：
- 略去 1.06/1.09 時會出現可預期的比例偏差。
- 不要將每平方度每年的 Γdeg² 誤當作每星每年的 Γ。

交付：
- 附單位、數值差與捨入敏感度的視場對照表。
- 圖 2 兩種推論所需額外輸入清單。

計算資源：兩行代數檢核可用一般計算機完成。若重建選樣須另取得影像、注入模擬及各子場曝光。
範圍：已用出版表的四捨五入數字核算兩個視場；原始光變重建與 3,525 個事件的估計未執行。
預期用途：由表中獨立欄位重建同量綱的平均穿越時間，可抓出星時單位與雙透鏡修正的差錯。

## 已執行的數值核對

從已發表的光深及事件率核算兩個視場的加權平均時間，並檢查捨入界。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G02-009/check_field_times.py)

## 本機來源材料

材料清單：sources/global-frontier/G02-009/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://ir.library.osaka-u.ac.jp/repo/ouka/all/101061/?lang=1>) 從大阪大學典藏選出版社版本。
- [3](<https://arxiv.org/abs/2303.08279>) 了解 MOA-II 九年選樣與注入回收。
- [4](<https://arxiv.org/abs/1603.05797>) 檢查早期光深估計如何受漏算恆星影響。
- [1](<https://doi.org/10.3847/1538-4357/ada352>) 按式 (8)–(9)、表 1、圖 2 的順序讀演算。

## 參考文獻

[1] Kansuke Nunota 等. The Microlensing Event Rate and Optical Depth from MOA-II 9 Yr Survey Toward the Galactic Bulge. 2025. peer-reviewed. https://doi.org/10.3847/1538-4357/ada352
DOI: 10.3847/1538-4357/ada352
查核範圍：核對大阪大學典藏之期刊全文、式 (8)–(9)、表 1–2、圖 2 與 CR2 選樣，並以作者稿 HTML 讀取數表。

[2] The University of Osaka. The University of Osaka Institutional Knowledge Archive · Nunota et al.. 2025. official. https://ir.library.osaka-u.ac.jp/repo/ouka/all/101061/?lang=1
DOI: 未提供
查核範圍：官方典藏含 ApJ 979, 123 與期刊 PDF，首頁列作者及大阪理學研究科單位。

[3] Naoki Koshimoto 等. Terrestrial- and Neptune-mass Free-floating Planet Candidates from the MOA-II 9 yr Galactic Bulge Survey. 2023. author-manuscript. https://arxiv.org/abs/2303.08279
DOI: 未提供
查核範圍：同一調查之事件樣本、有限源特徵與偵測效率研究；短事件研究與本文的光深樣本採不同選樣。

[4] Takahiro Sumi, Matthew T. Penny. Possible Solution of the Long-standing Discrepancy in the Microlensing Optical Depth toward the Galactic Bulge by Correcting the Stellar Number Count. 2016. author-manuscript. https://arxiv.org/abs/1603.05797
DOI: 未提供
查核範圍：核對紅團簇星數隨銀緯的不完整性、N★ 分母及舊巡天光深的修正方向。

[5] Kansuke Nunota 等. The Microlensing Event Rate and Optical Depth from MOA-II 9 year Survey toward the Galactic Bulge · author tables. 2024. author-manuscript. https://arxiv.org/html/2410.23553v1
DOI: 未提供
查核範圍：作者稿的可讀表 1、式 (8)–(9) 與雙透鏡校正因子，方便逐欄重算；與出版社紀錄對應同一篇研究。


---

# 一顆無法成像的超新星，如何從偏振光譜辨認爆發主軸？

Inferring the projected shock-breakout axis of SN 2024ggi from spectropolarimetry

學門：P03, E05, M02, X06
機構：Tsinghua University
關係：第一作者楊軼與共同通訊作者王曉鋒署名北京清華大學物理系。楊軼是 ESO 計畫 113.27R1 的主持人；VLT/FORS2 觀測及後續分析有 ESO、德州農工、柏克萊等單位參與。
機構 ni2026-008：第一作者楊軼與共同通訊作者王曉鋒署名北京清華大學物理系。楊軼是 ESO 計畫 113.27R1 的主持人；VLT/FORS2 觀測及後續分析有 ESO、德州農工、柏克萊等單位參與。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13142702/>) [2](<https://www.eso.org/public/news/eso2520/>)
狀態：研究導讀，尚未重現
查核：2026-11-30

## 研究問題

在投影、星際塵埃及不同發光區混合的條件下，什麼證據能把第一天的主軸連到爆震波突破？其中哪部分只依賴量測，哪部分須依賴輻射傳輸模型？

SN 2024ggi 在望遠鏡中只是一個點，但電子散射會在不同方向產生不同的線偏振。作者將八個時段的光譜拆成不同波長，追蹤 Stokes 平面上的主軸如何從初期爆震波突破，經過星周物質的交互作用，轉到富氫包層。

## 前沿意義

第一批偏振光譜在發現後 1.1 天取得，仍能看到閃光游離的窄線。連續譜和譜線利用不同散射區域，可以檢驗相似的幾何主軸是否出現在多個物理層。

## 先備理論

- Stokes 參數與線偏振的雙角對稱
- 電子散射大氣與譜線去偏振
- 二維誤差橢圓、正交距離擬合與主成分

## 形式系統

```text
q=Q/I=p cos(2ψ)，u=U/I=p sin(2ψ)，ψ=½ atan2(u,q)
```

- p 是線偏振分率，ψ 是天空位置角，定義模 180°；原文圖軸以百分比顯示。
- 單一波段的偏振向量有方向；以多波段散點擬合的直線另有斜率方位相差 180° 的符號簡併。

假設：
- 儀器座標已校準至天空座標，並採相同位置角約定。
- 低偏振下直接取長度會有正偏；主軸擬合宜直接處理 q、u。

Stokes 平面上的轉角要除以二才是偏振位置角的變化；長短軸、傾角及物理發動機仍需其他訊息。

## 核心理論推導

### 1. 由半波片旋轉取得兩個正交分量

```text
Fα=(fₒ−fₑ)/(fₒ+fₑ)≈q cos4α+u sin4α
```

理想雙光束下，對向半波片角的正規化流量差會變號；四個角度可分離 q 及 u，並在成對作差時減弱共同增益偏差。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13142702/>) [3](<https://archive.eso.org/cms.html>)

成立條件：此式是理想化教學推導。實際分析還須校正色差、平場、甚低儀器偏振與天空位置角零點。

### 2. 先在向量空間扣除前景

```text
s內(λ)≈s觀(λ)−s星際(λ)，s=(q,u)ᵀ
```

固定前景塵埃對各時段有共同貢獻，但可隨波長變化。先處理向量才可保留後續比較所需的方向與誤差相關性。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13142702/>)

成立條件：弱偏振的一階近似；不能以兩個偏振度大小直接相減。用補充材料的替代星際偏振模型檢驗軸與截距。

### 3. 估計波段點雲的主軸及其不確定度

```text
sᵢ=a+bᵢv+ηᵢ，v=(cosφ,sinφ)，χ²=Σ min_bᵢ (sᵢ−a−bᵢv)ᵀΣᵢ⁻¹(sᵢ−a−bᵢv)
```

讓波長改變強度 bᵢ，而各點共享方向 v。垂直於 v 的剩餘散布有助診斷多個幾何成分的混合。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13142702/>)

成立條件：這是編輯設計的正交擬合；直線截距只需一個法向自由度。若 q、u 精度不同，未加權主成分不能替代誤差模型。

### 4. 解開角度的兩種週期

```text
φ=2ψ；以作者的方向約定，ψ=132.7°/2=66.35°
```

偏振角和電場方向的正負無關，因此歸一化 Stokes 表示使用雙角。雙角誤差折半得到約 +2.15°、−1.85°。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13142702/>)

成立條件：純直線的 v 和 −v 同樣描述散點，單憑斜率仍有額外 90° 的天空軸簡併；解讀需同時看偏振向量方向和物理幾何。

### 5. 用兩個散射成分說明表觀轉向

```text
s=(I₁s₁+I₂s₂)/(I₁+I₂)
```

兩個區域即使各有固定位置角，光譜或時間上 I₁/I₂ 的改變就能使合成向量轉向。對照圖 2 不同時段、圖 3 線心與連續譜，檢驗單一軸假設的適用範圍。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13142702/>) [4](<https://arxiv.org/abs/2405.18490>)

成立條件：輻射成分在觀測波段非相干相加；若發生顯著多次散射，須用輻射傳輸重新解釋組分。

## 證據與結果

圖 1 及表 1 從發現後 1.1 至 80.8 日取樣。第一批距模型推估的突破時刻約 1.22 日。主軸在 Stokes 平面的雙角為 132.7°，上下誤差為 +4.3°、−3.7°。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13142702/>)

證據閱讀範圍：full-text
限制：發現時刻是觀測記錄，突破時刻有模型誤差；132.7° 是 2PA，直接把它當天空位置角會多一倍。

圖 3 對各發射線線心取 ±10 Å，第一天較高游離態譜線與連續譜的軸大致一致，Hα 是顯著例外。作者結合後續富氫包層的偏振，推論有延續的投影對稱軸。 [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13142702/>)

證據閱讀範圍：full-text
限制：此結論依賴不同波段所探測的區域與星際偏振校正；同一投影可由多組三維結構、傾角或發光成分產生。

## 方法

- 用 FORS2 多個半波片角度的普通、非普通光束比建立波長分辨的 Stokes 參數。
- 以作者星際偏振方案及標準星校正儀器偏差，標記飽和及譜線污染波段。
- 在 q–u 平面追蹤連續譜與線心的關係，分時段與橢球散射模型比較。

## 未解問題

- 若把前景的波長依賴、儀器零點及譜線混合都納入階層模型，第一天的軸與高游離線軸之差還能限制到幾度？（編輯延伸提案）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13142702/>)
- 不同傾角的軸對稱爆發及不同強度的星周遮蔽，是否能同時符合第一天線心與後期富氫時段的偏振轉折？（編輯延伸提案）[1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13142702/>) [4](<https://arxiv.org/abs/2405.18490>)

## 重現研究設計：用 VLT/FORS2 的波長分箱重估第一天主軸

輸入：使用 ESO Science Archive 的計畫 113.27R1、表 1 的日期、目標和標準星，以及作者補充材料的星際偏振處理。

1. 在 ESO 以計畫 ID、SN 2024ggi 和 FORS2 選取第一時段的各半波片角度曝光及相應校正檔，建立檔案清單。
2. 依方法章重建共同波長格的 q、u，校正星際偏振，畫出有誤差的波長點與飽和遮罩。
3. 先按圖 1 的 3800–7800 Å 及排除條件擬合主軸，再在圖 3 的中心 ±10 Å 對高游離譜線與 Hα 分組。
4. 重抽樣整個曝光或相鄰波段區塊，改用另一前景處理，分開比較 2PA、換算後的天空角與法向殘差。

基線：圖 1 的 2PA=132.7°（+4.3°、−3.7°）與圖 3 的線心分布。

診斷：
- 檢查半波片角與天空角的零點／方向，所有圖明列 2PA 或 PA。
- 保留波段飽和旗標；確認相鄰分箱與前景扣除帶來的誤差關聯。

交付：
- 第一天光譜偏振的主軸、誤差與兩種前景模型的比較。
- 高游離線及 Hα 的法向殘差表。

計算資源：FITS 整理與直線擬合可用一般工作站；從原始曝光開始需要 FORS2 校正流程。
範圍：已核對計畫編號、圖說、時間零點與角度換算；尚未重新約化原始曝光。
預期用途：完成後可檢驗哪些結論依賴位置角約定、前景或波段選擇。

## 本機來源材料

材料清單：sources/global-frontier/G02-010/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://www.eso.org/public/news/eso2520/>) 確認北京清華與實際觀測設施。
- [4](<https://arxiv.org/abs/2405.18490>) 先讀不同團隊的早期光譜如何限制星周尺度。
- [1](<https://pmc.ncbi.nlm.nih.gov/articles/PMC13142702/>) 讀表 1、圖 1–4 與星際偏振處理。
- [3](<https://archive.eso.org/cms.html>) 依論文指定的 ESO 計畫號取得觀測。

## 參考文獻

[1] Yi Yang 等. An axisymmetric shock breakout indicated by prompt polarized emission from the type II supernova 2024ggi. 2025. peer-reviewed. https://pmc.ncbi.nlm.nih.gov/articles/PMC13142702/
DOI: 10.1126/sciadv.adx2925
查核範圍：對照正式版、ESO 公開作者稿及圖說，核對表 1、圖 1–4、星際偏振處理、計畫 113.27R1 與作者署名。

[2] European Southern Observatory. Unique shape of star’s explosion revealed just a day after detection. 2025. official. https://www.eso.org/public/news/eso2520/
DOI: 未提供
查核範圍：觀測設施的第一手說明，列第一作者的北京清華職務、FORS2 裝置與公開作者全文。

[3] European Southern Observatory. ESO Science Archive Facility · programme 113.27R1. 頁面未標年份. official. https://archive.eso.org/cms.html
DOI: 未提供
查核範圍：資料聲明指定此公開入口，使用計畫 113.27R1 與目標、日期篩選。此輪只核對資料定位，未下載曝光。

[4] Manisha Shrestha 等. Extended Shock Breakout and Early Circumstellar Interaction in SN 2024ggi. 2024. peer-reviewed. https://arxiv.org/abs/2405.18490
DOI: 10.3847/2041-8213/ad6907
查核範圍：同一超新星的另一組原始測光與光譜，窄發射線的快速演變限制星周物質的尺度，未測量本文的偏振主軸。


---

# 嫦娥五號玻璃珠如何留下月幔礦物的線索？從鈮含量到鈦鐵礦反演

From Chang’e-5 impact glass chemistry to an inverse estimate of lunar ilmenite-bearing cumulates

學門：E06, E01, C01, X01
機構：Peking University (PKU)
關係：北京大學地球與空間科學學院博士生李字青為第一作者，該院張波與香港大學錢煜奇共同通訊。布朗大學與北京離子探針中心參與；樣品來自嫦娥五號任務。
機構 ni2026-006：北京大學地球與空間科學學院博士生李字青為第一作者，該院張波與香港大學錢煜奇共同通訊。布朗大學與北京離子探針中心參與；樣品來自嫦娥五號任務。 [1](<https://www.nature.com/articles/s43247-026-03300-w>) [2](<https://sess.pku.edu.cn/info/1291/30701.htm>)
狀態：來源表格數值已核對
查核：2026-11-30

## 研究問題

一次著陸區的少量玻璃珠能限制哪些礦物比例？若改變結晶時鈣長石浮離的效率，富鈦的結論會改變多少？

在風暴洋取回的細小撞擊玻璃中，鈦與鐵含量極高。研究先辨別撞擊留下的局部結構與前驅岩的整體化學組成，再以結晶、斜長石浮離及相平衡計算，推估近側月幔曾有富鈦鐵礦的堆積體。

## 前沿意義

同一化學組成可以來自撞擊混合、淺層結晶分異或深部堆晶。這項研究利用顯微結構、多元素共變與熱力學條件縮小可能性，再將組成變化連到開始熔融的溫度。

## 先備理論

- 電子微探針主元素與雷射剝蝕 ICP-MS 微量元素
- 礦物模式含量、質量與體積分率換算
- 月球岩漿洋分異、分離結晶與 Gibbs 自由能極小化

## 形式系統

```text
bᵢ=Σⱼ wⱼaᵢⱼ，vⱼ=(wⱼ/ρⱼ)/Σₖ(wₖ/ρₖ)
```

- bᵢ 是岩石中氧化物 i 的質量分率，aᵢⱼ 是礦物 j 中該氧化物的質量分率。wⱼ、vⱼ 分別為礦物的質量與體積分率，ρⱼ 為密度。
- An 表示鈣長石，Ilm 為鈦鐵礦；觀測的 TiO₂ wt% 與反演的 Ilm vol% 是兩個量綱不同的量。

假設：
- 端元與氧化還原狀態要能代表母岩；撞擊玻璃與其源岩組成關係取決於揮發損失與混合程度。

先對化學質量守恆，再對候選礦物施加相平衡與浮離條件，可以避免把氧化物濃度直接解釋為某一礦物的模態。

## 核心理論推導

### 1. 先確定測量的獨立單位

```text
x̄g=(1/ng)Σⱼ xgⱼ，x̄珠=(1/G)Σg x̄g
```

同一顆珠的多點主元素量測可估計局部不均勻。先算珠內、再算珠間，才不會讓測點最多的珠主導樣品推論。微量元素另依實際有量測的三珠處理。 [1](<https://www.nature.com/articles/s43247-026-03300-w>) [3](<https://doi.org/10.6084/m9.figshare.31144267.v1>)

成立條件：等珠加權是編輯示範。樣品經挑選、來源僅一個著陸區，增加點位數不能解決區域代表性問題。

### 2. 以元素守恆限制候選礦物

```text
b=Aw，wⱼ≥0，Σwⱼ=1，vⱼ∝wⱼ/ρⱼ
```

每個候選礦物都同時攜帶多種元素。在相同端元上，Ti、Fe、Al 與其他成分必須一起閉合；多個解的存在正是要引入礦物組合與相平衡限制的原因。 [1](<https://www.nature.com/articles/s43247-026-03300-w>)

成立條件：這是質量守恆的反演框架。作者的相平衡程式額外包含非理想固溶體與熱力學資料；本式不能單獨重現相圖。

### 3. 將已浮離的鈣長石加回

```text
r=VAn,留/VAn,初，ΔVAn=VAn,留(1/r−1)
```

若給定的是保留於堆積體的鈣長石，恢復初始體積要除以 r。以 70–80% 浮離效率為例，r 為 0.30–0.20。 [1](<https://www.nature.com/articles/s43247-026-03300-w>) [3](<https://doi.org/10.6084/m9.figshare.31144267.v1>)

成立條件：完整反演也計入作者對石英等其他相的浮離假設。所有相必須使用一致的體積基準，不能按 wt% 直接相除。

### 4. 用作者的輸出表檢查浮離假設

```text
vIlm,初=VIlm/(V留+ΔVAn+ΔV其他)
```

在固定其餘相的示意式中，r 愈小，要補回的鈣長石愈多，鈦鐵礦占總體積的比例就愈低。逐珠檢查 S8 的七組 Ilm 欄，比僅摘圖上的整數區間更能顯出粒間差異。 [1](<https://www.nature.com/articles/s43247-026-03300-w>) [3](<https://doi.org/10.6084/m9.figshare.31144267.v1>)

成立條件：S8 是作者的模型輸出。七珠等權是本導讀的描述統計，沒有重新最佳化端元、模型或浮離效率。

### 5. 從初熔溫度到火山活動假說

```text
Gmin(P,T,b)=min Σₖ nₖμₖ；Tsol=inf{T: n液>0}
```

在固定壓力、整體成分及元素守恆下搜尋最低自由能組合。將兩種堆積體置於相同 P 的溫度路徑，先產生液相的一端在此模型中固相線較低。 [1](<https://www.nature.com/articles/s43247-026-03300-w>)

成立條件：圖 4C 比較的是 3 kbar 下的兩個端元。要估計實際熔岩總量，另需熱史、源區體積、熔體抽取與岩脈輸運。

## 證據與結果

作者從 CE5C0600 新取四顆玻璃珠，再與文獻三顆高鈦珠並讀。四珠中只有三顆可做微量元素分析；S1 的三個 Nb 數值經核算，取一位小數的範圍為 40.8–103.8 ppm，與正文一致。 [1](<https://www.nature.com/articles/s43247-026-03300-w>) [3](<https://doi.org/10.6084/m9.figshare.31144267.v1>)

證據閱讀範圍：full-text
限制：G108 太小且無微量元素數字；不能用零取代缺值。主元素測點不是獨立的月幔樣本。

在約 70–80% 的鈣長石浮離效率下，圖 4B 將原始晶體組合的鈦鐵礦概括為約 15–20 vol%。圖 4C 的 3 kbar 相平衡模型顯示，富鈦端元相較平均堆積體的固相線低約 80°C。 [1](<https://www.nature.com/articles/s43247-026-03300-w>)

證據閱讀範圍：full-text
限制：模型提供的是固定組成及壓力下的條件性結果。個別珠的模型值可跨出 15–20%；需要更多區域樣品判斷空間代表性。

## 方法

- 用電子影像與元素圖辨別氣泡、包裹體、局部異質性，再按珠彙整分析點。
- 對照成分趨勢及稀土／高場強元素，使用 PETROLOG 檢驗地表熔岩分異能否產生相同前驅岩。
- 使用 GeoPS 的相平衡計算與不同殘留鈣長石比例，回推原始礦物組合，對照模型的固相線。

## 未解問題

- 換一個撞擊挖掘深度或距離不同的採樣區，能否得到與風暴洋樣品一致的鈦鐵礦分布？（編輯延伸提案）[1](<https://www.nature.com/articles/s43247-026-03300-w>) [2](<https://sess.pku.edu.cn/info/1291/30701.htm>)
- 把浮離比例及端元組成同時當成未知量，哪些稀土或高場強元素比值最能減少模式含量的不確定性？（編輯延伸提案）[1](<https://www.nature.com/articles/s43247-026-03300-w>) [3](<https://doi.org/10.6084/m9.figshare.31144267.v1>)

## 重現研究設計：以作者的 S1、S8 離線驗算三顆珠的 Nb 範圍及七顆珠的礦物敏感度

輸入：Ziqing Li 於 Figshare v1 發布的 data S1.xlsx 與 data S8.xlsx（CC BY 4.0）。專題資料夾收錄原檔與 Python 標準庫腳本。

1. 在專案根目錄執行 python3 sources/global-frontier/G02-011/check_tables.py。腳本先檢查兩個檔案是否符合作者公布的 MD5。
2. S1 的 Trace elements 頁取 Nb 欄 L2、L4、L5，對應 G107、G114、G230。G108 未量測，勿納入。計算三值的最小與最大，再取一位小數。
3. S8 的 sheet1 取第 22、27、32 列（r=0.20、0.25、0.30），七珠的 Ilm 欄是 C、J、Q、X、AE、AL、AS。每列等權算平均並保留最小、最大值。
4. 結果與正文的 Nb 範圍、圖 4B 的富鈦條件比較。分列 S1 實測微量元素與 S8 模型敏感度，保留珠粒間的分布。

基線：正文 Results 的 Nb 40.8–103.8 ppm，以及圖 4B、Supplementary Data 8 的不同殘留鈣長石比例。

診斷：
- S1 另有 1σ 誤差列；不能把它加入樣本。
- 校對 wt%、ppm 與 vol%；七珠平均不可當成每顆珠必須滿足的範圍。

交付：
- 三顆珠逐一的 Nb ppm 及正文範圍核對。
- 三個浮離條件下的七珠平均、最小及最大 Ilm vol%。

計算資源：Python 3 標準庫即可，無須連網或安裝試算表套件。
範圍：已執行表格層級數值核對。顯微影像測量、PETROLOG／GeoPS 的原始相平衡計算尚未重做。
預期用途：Nb 為 G107 47.61945、G114 103.82436、G230 40.83474 ppm。S8 七珠平均依序為 14.51、16.24、17.66 vol%，其中 r=0.25 的粒間範圍為 11.54–22.27 vol%。

## 已執行的數值核對

以 S1 核算正文 Nb 範圍，並以 S8 檢驗七顆玻璃珠的條件性礦物比例。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G02-011/check_tables.py)

## 本機來源材料

材料清單：sources/global-frontier/G02-011/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://sess.pku.edu.cn/info/1291/30701.htm>) 確認李字青、張波與合作機構分工。
- [1](<https://www.nature.com/articles/s43247-026-03300-w>) 從圖 1 的結構、圖 2 的化學證據，讀到圖 4 的條件性模型。
- [3](<https://doi.org/10.6084/m9.figshare.31144267.v1>) 開啟 S1 與 S8，核對每列是量測、誤差或模型結果。
- [4](<https://petrologsoftware.com/>) 了解分離結晶軟體的版本與模型範圍。

## 參考文獻

[1] Ziqing Li, Bo Zhang, Yuqi Qian, James W. Head, Tao Long, Xiaochao Che. Elevated ilmenite in lunar nearside cumulates revealed by extremely high-Ti glass beads augmented large-scale volcanism. 2026. peer-reviewed. https://www.nature.com/articles/s43247-026-03300-w
DOI: 10.1038/s43247-026-03300-w
查核範圍：透過期刊及共同作者存放的同篇全文核對樣品數、結果、圖 1–4、相平衡方法及資料聲明。

[2] 北京大學地球與空間科學學院. 北大地空张波研究团队通过嫦娥五号极高钛玻璃珠揭示月球近侧含钛铁矿堆积体与大规模火山活动联系. 2026. official. https://sess.pku.edu.cn/info/1291/30701.htm
DOI: 未提供
查核範圍：院方說明列北京大學第一作者、北京大學及香港大學共同通訊身分，並解釋圖 4 礦物組合的解讀。

[3] Ziqing Li. Supporting Information · Chang’e-5 high-Ti glass bead datasets S1–S9 (v1). 2026. official. https://doi.org/10.6084/m9.figshare.31144267.v1
DOI: 10.6084/m9.figshare.31144267.v1
查核範圍：直接讀 Figshare API 核對作者、日期、授權及九檔清單。下載 S1、S8，以作者 MD5 及本機 SHA-256 固定版本並核算上述欄位。

[4] Petrolog 開發團隊. Petrolog · Software for modelling magma crystallisation. 頁面未標年份. official. https://petrologsoftware.com/
DOI: 未提供
查核範圍：開發者網站列功能與各版入口；僅用於理解論文方法，未安裝當前軟體替代作者環境。


---

# 正緲子的磁矩異常如何量到 127 ppb？從進動頻率推到含相關誤差的估計

From precession to the six-run muon magnetic anomaly

學門：X06, P08, M06
機構：阿貢國家實驗室（Argonne）／Muon g−2 合作組
關係：實驗在費米國家加速器實驗室進行。論文署名列 Peter Winter、Yongyi Wu 等人隸屬阿貢國家實驗室，該所團隊參與繪製磁場圖、儀器校準與資料分析。數值歸於整個 Muon g−2 合作組。
機構 ni2026-238：實驗在費米國家加速器實驗室進行。論文署名列 Peter Winter、Yongyi Wu 等人隸屬阿貢國家實驗室，該所團隊參與繪製磁場圖、儀器校準與資料分析。數值歸於整個 Muon g−2 合作組。 [1](<https://journals.aps.org/prl/abstract/10.1103/7clf-sm2v>) [4](<https://www.anl.gov/argonne-scientific-publications/pub/198757>) [5](<https://www.anl.gov/article/muon-g2-experiment-receives-prestigious-breakthrough-prize-in-fundamental-physics>)
狀態：已獨立核對公開表格的頻率組合與常數換算
查核：2026-11-30

## 研究問題

共用磁場校準會如何改變四個頻率比的權重？哪些公開數字足以檢查最終的 127 ppb？

同一儲存環中，自旋進動比動量方向轉得略快，差頻反映正緲子的磁矩異常。要把微小差異量準，必須知道緲子實際經過哪裡的磁場，還要知道不同觀測期共用哪些校準誤差。本篇以四組公開頻率比檢驗加權合併，再以獨立的六期表列值核對最終精度。

## 前沿意義

精密量測現在可以把資料期之間的頻率差與系統偏移分開到十億分之數十的尺度。要對標準模型作檢驗，實驗平均值及理論中強作用貢獻的估計必須各有誤差模型。

## 先備理論

- 自旋磁矩與相對論性進動
- 核磁共振頻率與磁場校準
- 具共變異數的最小平方法與一階誤差傳播

## 形式系統

```text
aμ = (gμ − 2)/2 = R′μ × (μ′p/μB) × (mμ/me)
```

- R′μ 是異常自旋進動角頻率與緲子分布加權後之屏蔽質子角頻率的比值。
- μ′p 對應 25 °C 水樣中的質子，μB 為波耳磁子。ppb 表示相對值的十億分之一。

假設：
- 量測採正緲子與頻率大小。場圖、束流與外部常數須使用一致的溫度基準。

比值消去同一磁場的絕對尺度，外部常數將比值轉換成無因次的磁矩異常。

## 核心理論推導

### 1. 以進動差隔離磁矩異常

```text
|ωs − ωc| = aμ |q|B/mμ
```

沿垂直均勻磁場取平面軌道，自旋與動量進動的狄拉克項相消，剩下與 aμ 成正比的差頻。 [2](<https://muon-g-2.fnal.gov/result2025.pdf>)

成立條件：此簡式採理想軌道。真實束流有動量展寬與俯仰，須加入電場與垂直運動修正。

### 2. 從衰變正子估進動，再檢查殘差

```text
N(t) ∝ exp[−t/(γτ)]{1+A cos(ωt−φ)}
```

衰變不對稱使正子計數帶有自旋相位。略去束流運動時，計數殘差的頻譜會在振盪頻率及旁帶出現結構，這讓研究者檢驗模型漏項。 [2](<https://muon-g-2.fnal.gov/result2025.pdf>) [3](<https://arxiv.org/html/2606.17323v1>)

成立條件：式子只呈現主振盪。原文式 (3) 另有束流損失、接受度及相位項。

### 3. 以束流分布加權磁場

```text
⟨B⟩μ = ∫ B(x,t) M(x,t) dx dt / ∫ M(x,t) dx dt
```

NMR 探針量測場圖，追蹤器估計緲子分布 M。若軌道偏向磁場梯度較強區，同一張場圖也會得到不同的有效磁場。 [2](<https://muon-g-2.fnal.gov/result2025.pdf>) [5](<https://www.anl.gov/article/muon-g2-experiment-receives-prestigious-breakthrough-prize-in-fundamental-physics>)

成立條件：此為圖 2 的連續權重示意。瞬變場需另校正，積分沒有替代儀器校準。

### 4. 消去磁場並換成無因次量

```text
ω′p = 2μ′pB/ℏ，μB = |e|ℏ/(2me) ⇒ aμ = R′μ (μ′p/μB)(mμ/me)
```

以緲子的異常頻率除以同一有效磁場下的質子頻率，代入波耳磁子的定義，得到原文式 (2)。 [2](<https://muon-g-2.fnal.gov/result2025.pdf>)

成立條件：屏蔽質子磁矩和頻率必須對應同一參考溫度。

### 5. 從共同平均的條件導出最佳權重

```text
χ²(θ)=(r−θ1)ᵀV⁻¹(r−θ1)；∂θχ²=0 ⇒ θ̂=(1ᵀV⁻¹r)/(1ᵀV⁻¹1)，Var(θ̂)=1/(1ᵀV⁻¹1)
```

詳細報告表 27 提供四組頻率比的相關係數 ρᵢⱼ，表 28 提供標準差 uᵢ。先構造 Vᵢⱼ=ρᵢⱼuᵢuⱼ，再以 Cholesky 分解將資料和常數向量白化，同時得到合併估計與殘差 χ²。 [3](<https://arxiv.org/html/2606.17323v1>)

成立條件：各組量測同一參數，V 已給定且正定。表內數字經四捨五入，保留偏移量計算可避開大數相減。

### 6. 沿乘積對數導數傳播常數誤差

```text
令 a=Rcm，δa/a≈δR/R+δc/c+δm/m；相互獨立時 u²(a)/a²=(uR/R)²+(uc/c)²+(um/m)²
```

六期頻率比採短文表 II 最後一列，將其統計與系統不確定度及外部常數各帶入一次。外部常數只在頻率比換算時加入。 [1](<https://journals.aps.org/prl/abstract/10.1103/7clf-sm2v>) [2](<https://muon-g-2.fnal.gov/result2025.pdf>) [3](<https://arxiv.org/html/2606.17323v1>)

成立條件：使用原文的誤差合成方式與一階近似。跨期相關已進入六期列，不能再把同一批四組資料加回去。

## 證據與結果

2025 年短文報告 FNAL 六期合併 aμ = 1,165,920,705(148) × 10⁻¹²，相對標準不確定度 127 ppb。 [1](<https://journals.aps.org/prl/abstract/10.1103/7clf-sm2v>) [2](<https://muon-g-2.fnal.gov/result2025.pdf>)

證據閱讀範圍：full-text
限制：此數值涵蓋 FNAL 六期。合併 Brookhaven 後的世界實驗平均另為 124 ppb，兩者有共用資料。

以 2026 年作者稿表 27–28 的公布精度重算，四組偏移的共同估計為 89.298 ± 50.868（單位 10⁻¹¹），χ² = 0.9660，自由度 3。作者表列偏移 90 ± 51，式 (61) 旁報告 χ² = 0.97。 [3](<https://arxiv.org/html/2606.17323v1>)

證據閱讀範圍：full-text
限制：均值與表列偏移相差 0.70 個末位單位。輸入取自四捨五入後的表格。短文與詳細稿對 χ² 的印出值分別為 0.96 與 0.97，此核對使用後者的矩陣。

## 方法

- 時間序列振盪擬合與殘差頻譜
- NMR 場圖與軌跡權重
- Cholesky 白化與廣義最小平方法
- 共變異數傳播與解析度檢查

## 未解問題

- 若只改變表 27 的非對角元素，四組估計的變動有多少來自權重、有多少來自共同不確定度？固定各組邊際方差，掃描相關強度並追蹤 χ² 及信賴區間。（編輯延伸提案）[3](<https://arxiv.org/html/2606.17323v1>)
- 強子真空極化的領先階貢獻，能否由晶格 QCD 與色散積分得到相容的獨立估計？短文在圖 3 與表 II 附近討論，2025 年白皮書採用晶格結果，新的截面量測使色散途徑的實驗輸入仍有待釐清。（來源提出）[2](<https://muon-g-2.fnal.gov/result2025.pdf>) [1](<https://journals.aps.org/prl/abstract/10.1103/7clf-sm2v>)

## 重現研究設計：重算四組頻率比與六期磁矩表值

輸入：程式內逐項抄錄詳細稿表 27–28 的四列數字、短文表 II 六期頻率比及式 (2) 註腳常數。程式僅需 Python 3.8 以上標準函式庫。

1. 核對表 28 的欄名與倍率，先扣除共同基準 0.00370730000，再以 10⁻¹¹ 為單位記錄各組偏移。
2. 依 noRF、xRF、xyRF5、xyRF6 的順序組裝共變異數，與表 27 的列序逐項對照。
3. 執行 python3 sources/global-frontier/G02-012/check_muon.py。第一段列出共同偏移、標準差、χ² 與自由度。
4. 第二段由另一個輸入（表 II 六期合併列）重算 aμ，核對 10⁻¹² 單位與 ppb。可把矩陣非對角元素設零另作對照，記錄標準差的改變。

基線：詳細稿式 (61)、表 28 的合併列，及短文六期 aμ 數值。

診斷：
- 相關矩陣的正定性
- 四筆觀測減一個共同參數所餘的三個自由度
- 移去數值偏移前後的單位一致性

交付：
- 四組 GLS 均值、標準差及 χ²
- 六期磁矩、絕對與相對標準不確定度

計算資源：一般 CPU，可離線執行。
範圍：已執行表格層級獨立計算。事件波形重建、盲化程序、磁場製圖及探測器擬合均在此計算的上游。
預期用途：六期換算得到 1,165,920,704.606 × 10⁻¹²，標準不確定度 147.755 × 10⁻¹²，相對值 126.728 ppb。三者按發表精度取整即為 1,165,920,705、148 與 127。

## 已執行的數值核對

由作者表格獨立計算，四組頻率比得 χ² = 0.9660（3 個自由度），六期相對標準不確定度為 126.728 ppb。下載單一程式即可離線核對。

[下載核對程式](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G02-012/check_muon.py)

## 本機來源材料

材料清單：sources/global-frontier/G02-012/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://muon-g-2.fnal.gov/result2025.pdf>) 先讀圖 1 的殘差、圖 2 的場圖，再對照式 (2) 和表 II，寫下每一欄的單位。
- [3](<https://arxiv.org/html/2606.17323v1>) 用表 27–28 算出式 (61) 的統計量，逐項比對取整的影響。
- [1](<https://journals.aps.org/prl/abstract/10.1103/7clf-sm2v>) 回到正式出版摘要，分辨 Run-4/5/6、六期與世界平均的精度。
- [4](<https://www.anl.gov/argonne-scientific-publications/pub/198757>) 核對作者機構，用研究分工解讀合作成果。

## 跨學門比較閱讀

- TUM／KATRIN｜如何從 β 衰變端點的曲率，為微中子質量定上限？（G02-005）：KATRIN 從端點譜的形狀限制具有物理邊界的質量平方，緲子合作組則從頻率比估計磁矩。對讀兩份公開資料，檢查何時可以用共變異數傳播誤差，何時需要另外建構信賴區間。

## 參考文獻

[1] Muon g−2 Collaboration. Measurement of the Positive Muon Anomalous Magnetic Moment to 127 ppb. 2025. peer-reviewed. https://journals.aps.org/prl/abstract/10.1103/7clf-sm2v
DOI: 10.1103/7clf-sm2v
查核範圍：核對 Phys. Rev. Lett. 135, 101802 的署名機構、正式出版日及三個不同組合的摘要結果。

[2] Muon g−2 Collaboration. Measurement of the Positive Muon Anomalous Magnetic Moment to 127 ppb（合作組全文與補充說明）. 2025. author-manuscript. https://muon-g-2.fnal.gov/result2025.pdf
DOI: 10.1103/7clf-sm2v
查核範圍：讀式 (1)–(3)、圖 1–3、表 I–II 與外部常數註腳。本筆與期刊短文是同一工作，提供可直接查表的作者版本。

[3] Muon g−2 Collaboration. Final Report on the Measurement of the Positive Muon Anomalous Magnetic Moment at Fermilab to 127 ppb. 2026. arXiv v1. https://arxiv.org/html/2606.17323v1
DOI: 10.1103/l9mn-bblh
查核範圍：數值核對固定使用 v1 的表 27–29、式 (61)–(62)，另閱圖 5 的殘差。長篇報告分析與短文重疊的實驗樣本。

[4] Argonne National Laboratory. Measurement of the Positive Muon Anomalous Magnetic Moment to 127 ppb | Argonne National Laboratory. 2025. official. https://www.anl.gov/argonne-scientific-publications/pub/198757
DOI: 未提供
查核範圍：核對實驗室登錄的 Argonne 作者、HEP 部門與原文 DOI。

[5] Argonne National Laboratory. Muon g-2 experiment receives prestigious Breakthrough Prize in Fundamental Physics. 2026. official. https://www.anl.gov/article/muon-g2-experiment-receives-prestigious-breakthrough-prize-in-fundamental-physics
DOI: 未提供
查核範圍：核對團隊在磁場掃描台車、校準與分析的工作，以及 Peter Winter 的合作組身分。


---

# Evo 基因體模型：長序列似然何時能支持功能推論？

Evo: genomic likelihood, context and out-of-distribution functional inference

學門：X02, L02, L03
機構：Stanford University
關係：2024 原文 Brian L. Hie 列 Stanford Chemical Engineering／Stanford Data Science 與 Arc，Eric Nguyen 等列 Stanford Bioengineering；Patrick D. Hsu 列 Arc 與 UC Berkeley。此題以 Stanford 為主要入口，Arc 是獨立合作機構，並非 Stanford 院內單位。
機構 ni2026-021：2024 原文 Brian L. Hie 列 Stanford Chemical Engineering／Stanford Data Science 與 Arc，Eric Nguyen 等列 Stanford Bioengineering；Patrick D. Hsu 列 Arc 與 UC Berkeley。此題以 Stanford 為主要入口，Arc 是獨立合作機構，並非 Stanford 院內單位。 [1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>) [2](<https://engineering.stanford.edu/news/welcome-evo-generative-ai-genome>)
機構 ni2026-025：2024 原文共同通訊作者 Patrick D. Hsu 署名 UC Berkeley Department of Bioengineering 及 Arc Institute；是實際作者隸屬，不是推薦機構。 [1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>) [3](<https://arcinstitute.org/news/evo-science>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

固定測試物種與基因家族後，變異前後的條件對數似然差是否仍能預測功能，以及增加側翼序列是否提升跨資料集可遷移性？

Evo 把 DNA 當作單核苷酸序列，將蛋白編碼區、調控區與基因組脈絡放入同一自回歸分布。本導讀聚焦原版 Evo 1 的功能評分：模型學到的序列常見性何時與實驗適存度一致，長上下文提供的增益又如何與物種相似性、資料重疊及序列長度分離。生成序列具有合理組織，與已驗證整個基因體可存活，是不同命題。

## 前沿意義

原版研究跨 DNA、RNA 與蛋白編碼序列共用一個模型，挑戰單一任務訓練的邊界。博士級問題在於可識別的評估：高似然可能來自背景組成、同源性或資料頻率，而非因果功能；需要把分布估計、條件脈絡與實驗標籤分開驗證。

## 先備理論

- 自回歸似然、交叉熵與訊息論
- 深度序列模型、長卷積與注意力
- 基因體同源性、變異效應與實驗適存度
- 分層驗證與排序統計

## 形式系統

```text
log pθ(x₁:L)=Σₜ log pθ(xₜ|x<ₜ)；Δℓ=ℓ(xmut,c)−ℓ(xwt,c)
```

- c 是固定側翼脈絡；wt 與 mut 比較須採同一計分區間、方向及 token 定義。
- ℓ 可為總和或每 token 平均；兩者在長度改變時不是同一估計量。

假設：
- 模型權重與 tokenizer 版本固定，評分時使用因果遮罩。
- 序列似然差是模型分數，未假設它等於實驗選擇係數或疾病風險。

將功能問題轉成可檢驗的排序關聯；高相關並不單獨辨認調控機制。

## 核心理論推導

### 1. 從核苷酸建立因果分解

```text
pθ(x)=Πₜpθ(xₜ|x<ₜ)；LCE=−Edata Σₜlog pθ(xₜ|x<ₜ)
```

以觀測序列最大似然學習共現規律；模型不直接接受每個生物功能的監督標籤。 [1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>) [4](<https://github.com/evo-design/evo/tree/15bb34bf85cf84539b9cf60097a7cdc2646eec56>)

成立條件：訓練序列清理、去重、方向與界線 token 按原文；不能將一個隨機切片視為獨立物種。

### 2. 保留長脈絡的運算結構

```text
h′=Hyena(h) 或 Attention(h)；context=8,192→131,072 tokens
```

StripedHyena 交替使用長卷積與注意力，讓單核苷酸解析度的長序列訓練可行；此處只給結構，不虛構核函數或所有層數。 [1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>) [4](<https://github.com/evo-design/evo/tree/15bb34bf85cf84539b9cf60097a7cdc2646eec56>)

成立條件：長度數字描述兩階段原版 checkpoint；當前 repo 的 Evo 1.5／Evo 2 不可替代此版本。

### 3. 對齊下一 token 的機率

```text
logπₜ,k=zₜ,k−logΣⱼexp(zₜ,j)；ℓ=Σₜlogπₜ,xₜ₊₁
```

作者 scoring.py 先去掉最後一個預測，再去掉輸入 BOS，避免把當前 token 當作自身預測；padding 不進有效長度。 [4](<https://github.com/evo-design/evo/tree/15bb34bf85cf84539b9cf60097a7cdc2646eec56>)

成立條件：BOS／EOS 使用作者 tokenizer 的 eod_id；logits 與 token 必須有一致的 batch、位置及詞彙軸。

### 4. 把突變轉成配對分數

```text
Δℓ=log pθ(xmut,c)−log pθ(xwt,c)
```

同一脈絡的配對差可減少共同背景影響；它仍包含局部突變改變後續條件機率的效應，而非單一位點的獨立能量。 [1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>) [4](<https://github.com/evo-design/evo/tree/15bb34bf85cf84539b9cf60097a7cdc2646eec56>)

成立條件：單點替換須等長；插入／刪除需預先決定總和或長度正規化，不能混比較。

### 5. 用外部實驗評估排序

```text
ρS=corr(rank score,rank measured fitness)；AUROC=P(sessential>snonessential)+½P(tie)
```

原文分別用連續適存度相關與必需基因分類評估；若以負 Δℓ 作 essential 分數，須在計算前固定方向。 [1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>)

成立條件：資料以研究／物種分層；ties 用一致規則，相關不等於已校準因果效應。

### 6. 把脈絡消融與物種外推拆開

```text
Δmetric=metric(flanking context)−metric(gene only)
```

對同一測試基因比較固定脈絡長度，另在相似性受控分組中估計增益，避免把更長輸入和更容易的測試集同時改變。 [1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>) [3](<https://arcinstitute.org/news/evo-science>)

成立條件：這是依原文脈絡消融整理的分析設計；家族隔離重抽樣是本導讀的延伸驗證，尚未執行。

## 證據與結果

原版 Evo 使用約 70 億參數，在原核／噬菌體序列上訓練，提供 8k 與 131k 脈絡模型；作者公開 scoring 程式與 checkpoint 入口。 [1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>) [4](<https://github.com/evo-design/evo/tree/15bb34bf85cf84539b9cf60097a7cdc2646eec56>) [2](<https://engineering.stanford.edu/news/welcome-evo-generative-ai-genome>)

證據閱讀範圍：full-text
限制：本輪只保存 2024 commit 的程式小檔，未下載模型權重或執行原論文 benchmark。

原文必需基因分析中，66k 脈絡分數在 58 組資料的 49 組與必需性顯著相關；gene-only 到 8k 有明顯改善，而 8k 到 66k 的平均改善較有限。 [1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>)

證據閱讀範圍：full-text
限制：此為論文 Fig. 5 與對應段落；多重比較採作者校正，不能擴張成所有物種或所有長序列任務都改善。

作者展示跨分子功能評分及帶合理基因組組織的長序列生成。 [1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>) [3](<https://arcinstitute.org/news/evo-science>)

證據閱讀範圍：full-text
限制：合理序列結構不是整個生成基因體的存活實驗；此導讀不把後續 Evo 版本的結果歸給 2024 Evo 1。

## 方法

- 核對固定 checkpoint、tokenizer、BOS 及 padding 的計分對齊。
- 依物種／基因家族分層估計功能分數與外部標籤關聯。
- 重做原文脈絡消融，並將新增洩漏診斷與原結果對照分開。

## 未解問題

- 在嚴格排除近緣物種和同源基因後，長脈絡增益保留多少？（編輯延伸提案）[1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>) [3](<https://arcinstitute.org/news/evo-science>)
- 背景 GC、基因長度與局部組織是否能解釋似然分數的一部分，哪些反事實配對能區分它們？（編輯延伸提案）[1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>) [4](<https://github.com/evo-design/evo/tree/15bb34bf85cf84539b9cf60097a7cdc2646eec56>)

## 重現研究設計：固定原版 scoring 後重建一個公開功能評分切片

輸入：已保存 Apache-2.0 的 2024 scoring.py、README 與 LICENSE；後續仍需對應原版模型、作者 benchmark 標籤及合法取得的測試序列。

1. 固定 15bb34bf85cf84539b9cf60097a7cdc2646eec56 程式與原版 checkpoint revision，核對 README 所述 projection 修正。
2. 先用無生物序列的小型 logits 檢查 BOS 位移、log-softmax 及 padding 排除；此為函式診斷。
3. 從原文已公開評分任務選一個資料切片，核對同源性與標籤定義。
4. 在相同測試集上比較 gene-only 與原文脈絡長度。
5. 重算原文指標與研究層級信賴區間，另報新增隔離分割。

基線：原論文相同任務與相同版本的序列似然評分；簡單組成／同源性基線另行記錄。

診斷：
- BOS 位移、長度與分數方向。
- 測試重疊、同源性、脈絡截斷及跨研究穩定性。

交付：
- 原設定的逐樣本分數、指標與版本清單。
- 未重現項目及獨立延伸測試的差異表。

計算資源：完整 Evo 推論需相容 GPU 與記憶體；本次只執行 CPU logits 小函式檢查，不等於模型推論。
範圍：已取得作者程式，未執行原論文生物功能指標；無生成生物序列或實驗操作。
預期用途：後續才可逐圖報告原始結果差異；目前狀態維持研究導讀。

## 本機來源材料

材料清單：sources/global-frontier/G01-001/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://engineering.stanford.edu/news/welcome-evo-generative-ai-genome>) 辨明研究團隊與機構。
- [1](<https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf>) 讀似然、必需性任務及脈絡消融。
- [4](<https://github.com/evo-design/evo/tree/15bb34bf85cf84539b9cf60097a7cdc2646eec56>) 核對 token 對齊與原版修正。

## 參考文獻

[1] Eric Nguyen, Michael Poli, Matthew G. Durrant, Patrick D. Hsu, Brian L. Hie. Sequence modeling and design from molecular to genome scale with Evo. 2024. peer-reviewed. https://rivaslab.org/teaching/MCB128_AIMB/downloads/Nguyen24.pdf
DOI: 10.1126/science.ado9336
查核範圍：透過學術實驗室所載作者稿，讀作者隸屬、Fig. 5、似然評分及方法相關段落；作者名單節錄。未在本專案保存論文全文。

[2] Stanford University School of Engineering. Welcome Evo, generative AI for the genome. 2024. official. https://engineering.stanford.edu/news/welcome-evo-generative-ai-genome
DOI: 未提供
查核範圍：閱讀 Stanford 官方研究報導，核對 Hie 的 Stanford 任職及 Arc／Berkeley 合作。

[3] Arc Institute. Evo: Creating Generative AI for Genomes. 2024. official. https://arcinstitute.org/news/evo-science
DOI: 未提供
查核範圍：閱讀共同研究機構官方說明，核對 Hie／Hsu 的 Stanford／Berkeley 雙重隸屬；不把 Arc 併入任一大學。

[4] Team Evo. Evo original scoring implementation and release documentation. 2024. author-repository. https://github.com/evo-design/evo/tree/15bb34bf85cf84539b9cf60097a7cdc2646eec56
DOI: 未提供
查核範圍：讀固定 2024-11-15 commit 的 scoring.py、README 與完整 Apache-2.0 授權；已保存三檔並建立 SHA256。

[5] Eric Nguyen, Michael Poli. Learning from DNA: a grand challenge in biology. 2024. official. https://hazyresearch.stanford.edu/blog/2024-03-14-evo
DOI: 未提供
查核範圍：作者於 Stanford Hazy Research 的研究說明；用於架構與研究脈絡，不以早期預印本說明覆蓋期刊結果。


---

# COF-999 直接空氣捕碳：從胺位點熱力學到可用循環容量

COF-999: adsorption thermodynamics, working capacity and direct air capture

學門：C05, C03, C04
機構：University of California, Berkeley (UC Berkeley)
關係：2024 原文及更正列 Zihui Zhou、Tianqiong Ma、Omar M. Yaghi 等於 UC Berkeley Chemistry／Kavli／Bakar；Joachim Sauer 屬 Humboldt、Laura Gagliardi 屬 Chicago。此為 Berkeley 主導材料實驗與跨機構計算合作，未把共同研究者歸為 Berkeley。
機構 ni2026-025：2024 原文及更正列 Zihui Zhou、Tianqiong Ma、Omar M. Yaghi 等於 UC Berkeley Chemistry／Kavli／Bakar；Joachim Sauer 屬 Humboldt、Laura Gagliardi 屬 Chicago。此為 Berkeley 主導材料實驗與跨機構計算合作，未把共同研究者歸為 Berkeley。 [1](<https://www.nature.com/articles/s41586-024-08080-x>) [2](<https://www.universityofcalifornia.edu/news/capturing-carbon-air-just-got-easier>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

水分提高吸附容量的機制，如何與孔道可及性、反應物種及傳質限制分離，且在計入水脫附熱後是否仍提升系統效益？

COF-999 以穩定骨架中的聚胺位點吸附低分壓二氧化碳，研究同時處理孔道、濕度和再生。導讀從物料衡算與吸附構型能量出發，檢查室內容量如何轉換成開放空氣下的循環工作容量；材料性能不能直接等同設備能耗或淨碳移除量。

## 前沿意義

低濃度氣體分離要求位點同時兼具親和力、可逆性及可及性。以有序骨架固定聚胺提供可控制的材料平台，但真正放大仍受氧化、污染、流阻、熱管理及多次循環限制，必須把每個尺度的證據接起來。

## 先備理論

- 吸附熱力學、化學勢與反應平衡
- 多孔材料表徵、固態 NMR 與繞射
- 固定床突破曲線與非穩態物料衡算
- 週期邊界 DFT 與能量參考態

## 形式系統

```text
q=(1/ms)∫(Ḟin yin−Ḟout yout)dt−qblank；qwork=qads−qregen
```

- Ḟ 為總莫耳流率，y 是 CO₂ 莫耳分率，ms 為乾燥吸附劑質量。
- q 單位 mol/g；要轉 mmol/g 必須乘 1000。qblank 為同單位的空白／死體積修正。

假設：
- 進出口流率及濕／乾基準一致，積分包含突破尾端。
- 工作容量需用實際吸附和再生條件，不能以最大平衡容量替代。

容量、速率、循環保持率與熱耗是不同可量測量，需各自對照原始條件。

## 核心理論推導

### 1. 把 ppm 轉成化學驅動

```text
pCO₂=yCO₂P；μCO₂=μ°+RT ln(pCO₂/p°)
```

400 ppm 對應莫耳分率 4×10⁻⁴；極低分壓使弱物理吸附不足，驅動設計較強而可逆的胺化學作用。 [1](<https://www.nature.com/articles/s41586-024-08080-x>) [2](<https://www.universityofcalifornia.edu/news/capturing-carbon-air-just-got-easier>)

成立條件：稀薄近理想氣體；ln 的比值無量綱，P 與標準壓力使用相同單位。

### 2. 分清反應候選與實證

```text
2RNH₂+CO₂ ⇌ RNHCOO⁻+RNH₃⁺
```

胺位點可形成不同吸附物種；濕度可能改變質子轉移及局部氫鍵，需以光譜與構型計算共同限制，而非由容量增加唯一判定。 [1](<https://www.nature.com/articles/s41586-024-08080-x>) [3](<https://zenodo.org/records/13382234>)

成立條件：此反應是乾態銨基氨基甲酸鹽候選的化學計量示意；不聲稱所有位點或濕態僅有此物種。

### 3. 建立一致的 DFT 能量參考

```text
ΔE=Eads−Eempty,same-conf−nCO₂ECO₂−nH₂OEH₂O
```

作者以相近聚胺構形的空骨架作參考，扣除氣體電子能量；比較構型時須保留分子數與基準一致。 [1](<https://www.nature.com/articles/s41586-024-08080-x>) [3](<https://zenodo.org/records/13382234>)

成立條件：ΔE 是電子吸附能，不等於有限溫壓自由能、反應障壁或整廠再生熱。

### 4. 用突破曲線核對動態容量

```text
q=(1/ms)∫(Ḟin yin−Ḟout yout)dt−qblank
```

流入與流出差的積分給床內淨吸附莫耳數；空白校正排除管線儲氣，水分造成流率變動時不可固定出口流量。 [1](<https://www.nature.com/articles/s41586-024-08080-x>) [2](<https://www.universityofcalifornia.edu/news/capturing-carbon-air-just-got-easier>)

成立條件：積分起迄、流量校準、床質量及濕度均記錄；此為原實驗的物料衡算整理，尚未重算原曲線。

### 5. 把吸附量換成週期工作量

```text
qwork=q(Tads,pads,RHads)−q(Treg,preg,RHreg)
```

60 °C 是研究所示再生條件的一部分；只有再生後殘留量也可控，吸附容量才形成可重複捕獲。 [1](<https://www.nature.com/articles/s41586-024-08080-x>) [2](<https://www.universityofcalifornia.edu/news/capturing-carbon-air-just-got-easier>)

成立條件：需固定吹掃流、時間及 CO₂ 分壓；100 次循環不能直接外推多年壽命。

### 6. 建立系統量綱與碳收支

```text
Ecycle=Qsensible+Qdesorb,CO₂+Qdesorb,H₂O+Waux；enet=Ecycle/(ms qwork)
```

熱耗須按每 mol 或每 kg 捕獲 CO₂ 正規化；新增水容量可能同時增加再生負擔。 [1](<https://www.nature.com/articles/s41586-024-08080-x>) [2](<https://www.universityofcalifornia.edu/news/capturing-carbon-air-just-got-easier>)

成立條件：此步是本導讀的工程延伸帳務，不是原文已量得的完整裝置能耗；淨移除還要扣能源與材料生命週期排放。

## 證據與結果

原文報告 400 ppm CO₂ 下乾燥容量 0.96 mmol/g、50% 相對濕度容量 2.05 mmol/g。 [1](<https://www.nature.com/articles/s41586-024-08080-x>)

證據閱讀範圍：abstract
限制：是指定測試條件與材料基準的容量，不是每小時通量，也不能當作所有天候的工作容量。

研究報告超過 100 次開放空氣吸附—脫附循環後保留性能，並展示 60 °C 再生。 [1](<https://www.nature.com/articles/s41586-024-08080-x>) [2](<https://www.universityofcalifornia.edu/news/capturing-carbon-air-just-got-easier>)

證據閱讀範圍：abstract
限制：未由此證明商業設備的總熱耗、污染物耐受或多年耐久；原圖和補充資料需採更正後版本。

2024-12-04 作者更正替換補充 SEM 圖及修正補充圖軸單位；此前主圖 3c 軸刻度亦已修正。 [1](<https://www.nature.com/articles/s41586-024-08080-x>) [4](<https://www.nature.com/articles/s41586-024-08464-z>)

證據閱讀範圍：full-text
限制：更正必須列入版本控制；不能用舊圖刻度數位化後宣稱原結果不符。

## 方法

- 交叉閱讀固態光譜、吸附等溫線與原始構型，分離物種假說。
- 按流量、濕度、床質量與死體積重建動態物料衡算。
- 將吸附容量、再生殘留量及循環衰退分開分析，保留更正紀錄。

## 未解問題

- 若控制骨架孔結構與胺負載，濕度效應可否由物種比例和傳質模型同時解釋？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-024-08080-x>) [3](<https://zenodo.org/records/13382234>)
- 在真實污染與水分循環下，容量保持率和再生熱之間的最佳操作點是否移動？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-024-08080-x>) [2](<https://www.universityofcalifornia.edu/news/capturing-carbon-air-just-got-easier>)

## 重現研究設計：從作者 DFT 構型與更正後圖表建立材料證據鏈

輸入：Zenodo 13382234 v1 的 DFT_optimized_structures.zip（CC BY 4.0，已下載）；實驗 Source Data 與更正後補充資料仍須逐檔核實。

1. 固定論文、更正及 Zenodo 版本，核對全部構型名稱、分子數與單位。
2. 讀作者結構檔，分開空骨架、乾態與含水吸附模型。
3. 按相同電子結構方法和參考構型才可重算 ΔE；不能只從座標得出能量。
4. 取得合法的原始突破表格後，依進出口物料衡算及空白校正重算容量。
5. 將乾濕條件、再生殘留量與循環序號分開對照原圖。

基線：作者對應構型的電子吸附能及相同條件實驗容量；不能跨不同氣體基準混算。

診斷：
- 檔案單位、構型計量、能量基準與更正版圖軸。
- 流量積分、死體積、濕乾基準及工作容量。

交付：
- 構型—光譜—吸附條件的逐項來源表。
- 原圖重算差異與尚缺輸入清單。

計算資源：結構檔檢查可 CPU；週期 DFT 重算需要相同程式、泛函、色散及收斂設定，本輪未執行。
範圍：已取得作者計算結構資料，尚未重現 DFT 能量、合成實驗或捕碳循環。
預期用途：完成資料與設定對齊後才可報告指定數值是否重現；下載本身不算原始結果通過。

## 本機來源材料

材料清單：sources/global-frontier/G01-002/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://www.universityofcalifornia.edu/news/capturing-carbon-air-just-got-easier>) 辨明材料工作與機構分工。
- [1](<https://www.nature.com/articles/s41586-024-08080-x>) 先分離容量、濕度及再生條件。
- [4](<https://www.nature.com/articles/s41586-024-08464-z>) 套用更正後影像與單位。
- [3](<https://zenodo.org/records/13382234>) 核對計算構型及再散布授權。

## 參考文獻

[1] Zihui Zhou, Tianqiong Ma, Heyang Zhang, Saumil Chheda, Joachim Sauer, Omar M. Yaghi. Carbon dioxide capture from open air using covalent organic frameworks. 2024. peer-reviewed. https://www.nature.com/articles/s41586-024-08080-x
DOI: 10.1038/s41586-024-08080-x
查核範圍：期刊直開受限；已由期刊可檢索內文核對摘要、作者隸屬、資料聲明、DFT 參考能與更正紀錄，未聲稱讀完全部補充資訊；作者節錄。

[2] Robert Sanders, University of California, Berkeley. Capturing carbon from the air just got easier. 2024. official. https://www.universityofcalifornia.edu/news/capturing-carbon-air-just-got-easier
DOI: 未提供
查核範圍：閱讀 UC 官方轉載的 Berkeley 原始研究報導，核對 Zhou／Yaghi 研究團隊與材料操作限制。

[3] Zihui Zhou, Tianqiong Ma, Saumil Chheda, Joachim Sauer, Omar M. Yaghi. Computational results for the publication Carbon dioxide capture from open air using covalent organic frameworks. 2024. author-repository. https://zenodo.org/records/13382234
DOI: 10.5281/zenodo.13382234
查核範圍：核對作者存放的 v1、檔案大小、CC BY 4.0 API metadata 與 MD5；下載優化結構壓縮檔，作者名單節錄。

[4] Zihui Zhou, Tianqiong Ma, Omar M. Yaghi. Author Correction: Carbon dioxide capture from open air using covalent organic frameworks. 2024. peer-reviewed. https://www.nature.com/articles/s41586-024-08464-z
DOI: 10.1038/s41586-024-08464-z
查核範圍：閱讀期刊更正全文：補充 SEM 影像及軸單位，並核對 Berkeley／Chicago／Humboldt 歷史署名；名單節錄。


---

# 原子集合圖態：從鄰接矩陣到可驗證的空間糾纏

Atomic-ensemble graph states: adjacency eigenmodes, nullifiers and steering

學門：P03, P05, X06
機構：Stanford University
關係：2024 期刊原文四名作者均列 Stanford Department of Physics；Philipp Kunkel 與 Monika Schleier-Smith 另列 SLAC。此處按期刊版本署名，未以早期預印本把所有作者均回填為 SLAC。
機構 ni2026-021：2024 期刊原文四名作者均列 Stanford Department of Physics；Philipp Kunkel 與 Monika Schleier-Smith 另列 SLAC。此處按期刊版本署名，未以早期預印本把所有作者均回填為 SLAC。 [1](<https://www.nature.com/articles/s41567-024-02407-1>) [2](<https://sites.google.com/stanford.edu/sslab/research/publications>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

有限壓縮、原子數與耦合不均時，如何把目標圖的理想 nullifier 條件轉成不被讀出校正誤導的實驗糾纏見證？

本研究的節點是原子集合的連續變量模態，邊描述其量子關聯。腔內光子介導全域作用搭配局部自旋旋轉，使同一裝置能改變被壓縮的集體模態。導讀從鄰接矩陣的譜分解推到 nullifier 共變異數，再分別檢驗非完全可分性與 EPR steering；這些不是已執行通用量子計算的宣稱。

## 前沿意義

全域交互作用通常產生對稱集體態，本工作利用局部控制重新編程多模態關聯。可擴展的關鍵不只增加原子數，而是模態選擇性、雜訊傳播及見證的可辨識性；大圖的有限壓縮成本仍不能由四模態示範直接推斷。

## 先備理論

- 集體自旋與連續變量近似
- Gaussian 共變異數矩陣與辛變換
- 量子糾纏見證及 EPR steering
- 光腔介導交互作用與讀出校正

## 形式系統

```text
n=p−Ax；Cov(n)=(−A,I) Γ (−A,I)ᵀ；[xᵢ,pⱼ]≈2iδᵢⱼ
```

- 原文 x=Fˣ/√(CN)、p=Qʸᶻ/√(CN)；C 由交換子期望定義為對比度，理想初始投影雜訊基準為 Var(x)=Var(p)=1。
- A 是實對稱鄰接矩陣，Γ 為依 (x₁…xM,p₁…pM) 排序的對稱共變異數矩陣。

假設：
- 正則對易近似限於原文的弱激發集體自旋區域；顯著 depletion 時要回到自旋交換子。
- 讀出雜訊校正及原子數正規化需獨立校準。

理想圖態令所有 nullifier 方差趨零；實驗只達有限方差，須與適用的可分態界比較。

## 核心理論推導

### 1. 固定集體正交量的歸一化

```text
Var(xᵢ)Var(pᵢ)≥1；Γab=⟨{Δra,Δrb}⟩/2
```

先按量得對比度 C 與原子數 N 正規化集體自旋，讓不確定性乘積下界為 1；若改採 [q,p]=i，所有門檻要一致轉換。 [1](<https://www.nature.com/articles/s41567-024-02407-1>) [4](<https://web.stanford.edu/~schleier/publications/cooper_arXiv_2212.11961_main.pdf>)

成立條件：弱激發近似與相同原子數正規化；不能混用光學慣例的真空方差 1/2。

### 2. 以譜分解選定可壓縮模態

```text
A=OᵀΛO；x̃=Ox；p̃=Op
```

以正交矩陣的列作模態向量，保留正則交換關係；目標 n 在模態基底化成 p̃−Λx̃。 [1](<https://www.nature.com/articles/s41567-024-02407-1>) [4](<https://web.stanford.edu/~schleier/publications/cooper_arXiv_2212.11961_main.pdf>)

成立條件：O 為實正交矩陣；明確選列向量慣例以避免原文 V 記號方向混淆。

### 3. 由特徵值決定壓縮方向

```text
qφ=x̃ cosφ−p̃ sinφ=−sinφ(p̃−cotφ x̃)；λ=cotφ；φ=arccotλ
```

原文讀出正交量直接以 φ 定義；其與 nullifier 成比例時，反壓縮軸沿 p̃=λx̃。單位權重四邊形的 λ=(2,0,0,−2)，對應約 27°、90°、90°、153°。 [1](<https://www.nature.com/articles/s41567-024-02407-1>)

成立條件：φ 採原文 qφ 的 spinor-phase／正交量慣例，不另加倍或減半；λ=0 時 φ=90°，arccot 分支取 (0,π)。

### 4. 把模態壓縮帶回觀測協方差

```text
Γn=BΓBᵀ，B=(−A,I)
```

此線性傳播保留節點間相關；忽略非對角協方差會把實際 nullifier 噪聲錯估。 [1](<https://www.nature.com/articles/s41567-024-02407-1>) [4](<https://web.stanford.edu/~schleier/publications/cooper_arXiv_2212.11961_main.pdf>)

成立條件：Γ 必須來自相容的正交量與校準，對稱化後檢查半正定及不確定性條件。

### 5. 推導方形圖的非完全可分界

```text
vᵢ=Var(nᵢ)/3；V=Σᵢvᵢ/4≥2√2/3
```

對乘積態，節點間協方差消失；每個節點貢獻 Var(pᵢ)+2Var(xᵢ)≥2√2，再以方差對混合的凹性延伸到完全可分態。 [4](<https://web.stanford.edu/~schleier/publications/cooper_arXiv_2212.11961_main.pdf>)

成立條件：A 是單位權重四邊形、每點度數 2；V 低於此界排除完全可分，不自動等於真正四方糾纏或容錯門檻。

### 6. 把雙向 steering 與圖態見證分開

```text
g*=ΓRR⁻¹ΓRL；Vinfer=ΓLL−ΓLRΓRR⁻¹ΓRL；Vx,infer Vp,infer<1
```

最佳線性推論是 Schur complement；左右兩方向各自估計，乘積低於局部不確定界才支持相應方向的 steering。 [1](<https://www.nature.com/articles/s41567-024-02407-1>) [4](<https://web.stanford.edu/~schleier/publications/cooper_arXiv_2212.11961_main.pdf>)

成立條件：ΓRR 可逆且矩陣維度對應同一被推論正交量；有限樣本權重與讀出光子噪聲須連同誤差傳播。

## 證據與結果

原文以腔內全域作用及局部旋轉，呈現可調兩子系統關聯與雙向 EPR steering。 [1](<https://www.nature.com/articles/s41567-024-02407-1>)

證據閱讀範圍：full-text
限制：steering 依條件方差、歸一化與讀出校準判定；此處沒有重新分析原始 shot 或聲稱完成獨立見證。

作者製備四模態方形圖態，使用 nullifier 方差及集體模態測量表徵目標關聯。 [1](<https://www.nature.com/articles/s41567-024-02407-1>) [4](<https://web.stanford.edu/~schleier/publications/cooper_arXiv_2212.11961_main.pdf>)

證據閱讀範圍：full-text
限制：四個模態是原子集合而非四個單原子 qubit；有限壓縮圖態示範不是已完成通用或容錯計算。

作者公開約 357 kB 的實驗資料存檔，記錄版本為 2023-03-02 的預印本伴隨資料，並由期刊連回資料來源。 [3](<https://zenodo.org/records/7693696>)

證據閱讀範圍：full-text
限制：存檔早於 2024 正式版本，後續重現必須逐圖核對版本，不能假定所有圖表與期刊終版逐一相同。

## 方法

- 追蹤光子介導擠壓與局部旋轉對各集體模態的作用。
- 利用完整協方差重建 nullifier 方差，分開可分態界與雙向 steering。
- 核對原子數、耦合不均及 photon shot noise 的校準如何進入不確定度。

## 未解問題

- 非均勻耦合與原子數漂移下，最佳模態基底是否需要連同量測一起更新，何時失去可辨識性？（編輯延伸提案）[1](<https://www.nature.com/articles/s41567-024-02407-1>) [4](<https://web.stanford.edu/~schleier/publications/cooper_arXiv_2212.11961_main.pdf>)
- 增加節點與圖度數後，有限壓縮、讀出雜訊和光散射如何共同限制可證明的糾纏與量測增益？（編輯延伸提案）[1](<https://www.nature.com/articles/s41567-024-02407-1>)

## 重現研究設計：從作者資料重建圖態 nullifier 與 steering 證據

輸入：Zenodo 7693696 v1.0.0 的 engineering_graph_states_data.zip（CC BY 4.0，已下載）、2024 期刊圖表與補充校準；先辨識存檔是否只有處理後資料。

1. 固定 2023 資料與 2024 論文版本，建立圖名和資料檔對照。
2. 讀資料格式及 README，辨識 shot、處理後方差和已扣除的偵測噪聲，避免重複扣除。
3. 依原文正交量歸一化重建協方差與線性 nullifier。
4. 計算方形圖的平均正規化方差及可分態界，並傳播共變異數誤差。
5. 另對左右推論各自估計最佳權重和 steering 乘積，逐項對照原文數值。

基線：初始投影雜訊基準、完全可分態 V≥2√2/3 及局部推論乘積下界 1；三者不得混同。

診斷：
- 版本對照、矩陣順序、對易歸一化與校準是否重複扣除。
- 協方差半正定、推論權重過擬合與有限樣本信賴區間。

交付：
- 逐模態／逐 nullifier 的數值和原圖差異表。
- 雙向 steering 及噪聲校準敏感度報告。

計算資源：已處理資料再分析可 CPU；實驗重現需要原子腔 QED、局部旋轉與讀出設備。
範圍：本輪保存作者資料並核對理論條件，未執行原始實驗資料的圖表重算。
預期用途：待完成版本映射及誤差傳播後，再報告指定原圖或見證是否重現；目前維持未重現。

## 本機來源材料

材料清單：sources/global-frontier/G01-003/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://www.nature.com/articles/s41567-024-02407-1>) 確認期刊終版裝置、署名和觀測。
- [4](<https://web.stanford.edu/~schleier/publications/cooper_arXiv_2212.11961_main.pdf>) 逐步核對 nullifier 可分態界推導。
- [3](<https://zenodo.org/records/7693696>) 核對資料版本與公開授權。

## 參考文獻

[1] Eric S. Cooper, Philipp Kunkel, Avikar Periwal, Monika Schleier-Smith. Graph states of atomic ensembles engineered by photon-mediated entanglement. 2024. peer-reviewed. https://www.nature.com/articles/s41567-024-02407-1
DOI: 10.1038/s41567-024-02407-1
查核範圍：讀期刊可檢索全文的正交量、steering、graph generation、作者隸屬及 CC BY 4.0 聲明；期刊直開偶有登入阻擋。

[2] Schleier-Smith Lab, Stanford University. Schleier-Smith Lab: Publications. 頁面未標年份. official. https://sites.google.com/stanford.edu/sslab/research/publications
DOI: 未提供
查核範圍：閱讀 Stanford 網域實驗室出版清單，核對四名作者、2024 Nature Physics 作品及作者稿連結。

[3] Eric S. Cooper, Philipp Kunkel, Avikar Periwal, Monika Schleier-Smith. Engineering Graph States of Atomic Ensembles by Photon-Mediated Entanglement: data. 2023. author-repository. https://zenodo.org/records/7693696
DOI: 10.5281/zenodo.7693696
查核範圍：核對版本 1.0.0、日期、作者、CC BY 4.0 API metadata 與 MD5；保存壓縮資料，不把 2023 存檔日期改寫為 2024。

[4] Eric S. Cooper, Philipp Kunkel, Avikar Periwal, Monika Schleier-Smith. Engineering Graph States of Atomic Ensembles by Photon-Mediated Entanglement. 2022. preprint. https://web.stanford.edu/~schleier/publications/cooper_arXiv_2212.11961_main.pdf
DOI: 10.48550/arXiv.2212.11961
查核範圍：讀 Stanford 作者稿的 nullifier 見證推導與不確定性歸一化；2022 為 arXiv 首次提交年份，PDF 本地版本未另標日，不冒稱等同全部期刊終版。


---

# IP Paris／LOA 合作：電漿尾波如何同時提高電子束能量與亮度

Plasma wakefields as energy and brightness transformers

學門：P02
機構：Institut Polytechnique de Paris
關係：2025 年論文作者 Sébastien Corde 同列 SLAC 與 Laboratoire d’Optique Appliquée（ENSTA、CNRS、École Polytechnique、Institut Polytechnique de Paris）。IP Paris 官方研究入口及 LOA UPX 名單核對其 École polytechnique 教授關係。實驗在 SLAC FACET-II、由 UCLA／SLAC 等跨機構合作，並非巴黎單獨主導；本網站以榜外補充收錄，沒有補造 Nature Index 名次。

狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

在驅動束逐發抖動及電流輪廓不可直接量測時，能量轉換比與亮度增益有多少可由資料識別，多少依賴電漿模型？

電漿加速器能產生極強電場，但實際光源需要能量、電流、發射度與穩定性一起達標。本題追查密度下降注入、驅動束耗能、束流負載及能譜反演如何串成證據鏈，特別區分直接量測的能譜、輸運擬合的發射度與模型推估的峰值電流。

## 前沿意義

難題已從單純取得高梯度，移到受控注入和六維相空間品質。能量比大於二並不表示整機效率大於一，個別高品質 shot 亦不代表連續運轉可用率。

## 先備理論

- 相對論 Vlasov–Maxwell 與 PIC
- 非線性 blowout 尾波與束流負載
- Courant–Snyder 輸運與發射度
- 帶物理約束的非線性反問題

## 形式系統

```text
ΔW=−e∫E_z ds；R_E=ΔW_w/|ΔW_d|；B_n=2I/(ε_nx ε_ny)
```

- w、d 分別為被加速束及驅動束；e>0。
- I 為峰值電流；ε_n 為歸一化橫向發射度。

假設：
- 亮度採本文慣例，兩方向發射度及電流須屬同一束。
- 能量比是每粒子能量變化之比，不能替代總電荷加權能量效率。

必須把光譜、束斑與電流重建的誤差傳到亮度，才可判定品質增益。

## 核心理論推導

### 1. 密度下降改變尾波相速度

```text
ω_p²=n_e e²/(m_e ε₀)，λ_p=2πc/ω_p
```

下降密度拉長局部尾波，使部分電漿電子有機會追上相位而被捕獲；單有低密度不保證注入。 [1](<https://www.nature.com/articles/s41467-025-65742-8.pdf>)

成立條件：局部冷電漿尺度估算；真實捕獲由三維動力學決定，不能用此尺度式算出注入電荷。

### 2. 把長程輸運與短程注入分開求解

```text
QPAD → 驅動束 6D 相空間 → OSIRIS 注入 → QPAD 加速
```

短注入區用較完整粒子動力學，長距離採準靜態近似；交接介面必須保存相空間及電荷設定。 [1](<https://www.nature.com/articles/s41467-025-65742-8.pdf>)

成立條件：準靜態適用於緩變尾波；作者為匹配量測有重標定注入束宏粒子電荷，不是無調參預測。

### 3. 累積場並納入動態束流負載

```text
ΔW(ξ)=−e Σ_k ∫_{段k} E_z(ξ,s;I,θ_k)ds
```

以十段多鞘層模型處理演化；電流改變尾波場，不能先固定場再任意增加電荷。 [1](<https://www.nature.com/articles/s41467-025-65742-8.pdf>)

成立條件：θ_k 由不含注入束的 QPAD 擬合；分段模型只在作者驗證的加速區間使用。

### 4. 以色散輸運估計發射度

```text
σ_x²(E)=(ε_n/γ)[M₁₁²β₀−2M₁₁M₁₂α₀+M₁₂²(1+α₀²)/β₀]
```

不同能量切片的聚焦提供單次束斑擬合，減少逐發抖動污染；殘差可暴露模型失配。 [1](<https://www.nature.com/articles/s41467-025-65742-8.pdf>)

成立條件：線性輸運矩陣已校準；採用可共同描述各能量切片的 Twiss 參數，解析度需納入。

### 5. 由能譜反演電流輪廓

```text
min_{I(ξ)≥0} ||S_model[I]−S_obs||²，∫I dξ/c=Q
```

固定電荷守恆仍可能有多解；應以多個起始輪廓和擾動譜測試解的穩定性。 [1](<https://www.nature.com/articles/s41467-025-65742-8.pdf>)

成立條件：此式是導讀用最佳化記號；作者用隨機梯度下降，並以 PIC 模擬真值驗證反演。

### 6. 將能量比與亮度分開驗收

```text
R_E,lower=ΔW_w/(10 GeV)；δlog B_n=δlog I−δlog ε_nx−δlog ε_ny
```

公開圖 2b 的分母用驅動束最大可損失能量，形成保守比值；亮度則另需相空間品質。 [1](<https://www.nature.com/articles/s41467-025-65742-8.pdf>) [3](<https://zenodo.org/records/17260117>)

成立條件：10 GeV 為該實驗驅動能量；相機飽和電荷是下限，圖中箭頭不能當對稱誤差棒。

## 證據與結果

原文展示超過 20 GeV 的注入束；一個 26 GeV 範例報告 0.7% 有效 r.m.s. 能散。 [1](<https://www.nature.com/articles/s41467-025-65742-8.pdf>)

證據閱讀範圍：full-text
限制：不同最佳量測可能來自不同 shot；有效 r.m.s. 由 FWHM/2.355 定義，不等同任意非高斯分布的真正二階矩。

作者由束斑輸運及電流反演得到顯著亮度提升，並報告transformer ratio（加速／減速能量比）大於二的事件。 [1](<https://www.nature.com/articles/s41467-025-65742-8.pdf>)

證據閱讀範圍：full-text
限制：電流是模型推估；驅動束部分電子損失逾九成能量，不等於裝置總效率九成。

## 方法

- PIC 跨尺度相空間交接
- 單次能量相依輸運擬合
- 能譜約束電流反演與不確定性傳播

## 未解問題

- 預游離電漿與驅動／注入束輪廓整形能否增加電荷，同時維持能散及亮度？（來源提出）[1](<https://www.nature.com/articles/s41467-025-65742-8.pdf>)
- 若允許不同氣體密度及電流尖峰模型，反演亮度的可信區間會擴大多少？（編輯延伸提案）[1](<https://www.nature.com/articles/s41467-025-65742-8.pdf>)

## 重現研究設計：先重建圖 2b，再測試電流反演的可識別性

輸入：Zenodo v1 公開資料與 MATLAB/Python 腳本；本地已有圖 2b HDF5、原始繪圖程式及 README。OSIRIS／QPAD 須向 consortium 簽授權，並非可任意散布的完整模擬套件。

1. 核對本地 manifest 雜湊及欄位單位。
2. 以原作者腳本載入 charge、transformer_ratio 和飽和旗標。
3. 保留飽和箭頭，對照圖 2b 兩支分布及既有擬合線。
4. 區分讀取作者 fit 曲線與重新估計參數，分別記錄。
5. 取得模擬許可後，檢查注入區與準靜態區交接的電荷及能量。
6. 用模擬真值和多起始電流輪廓檢驗反演退化。

基線：作者圖 2b 原始資料曲線；PIC 真值是另一層驗證

診斷：
- 飽和事件數
- 電荷單位一致性
- 能譜殘差
- 電流輪廓多解敏感度

交付：
- 資料與版本清單
- 原圖對照及誤差表
- 未能重建環節與原因

計算資源：圖 2b 用一般 CPU 與 MATLAB；完整 PIC 需要經授權程式及 HPC，未估算未驗證的時數。
範圍：公開小檔支援繪圖級對照，不包含完整加速器運轉與原始波形分析。
預期用途：本輪僅查核來源、保存授權檔案並制定方案，尚未執行原始分析；下載成功不等於科學結果已重現。

## 本機來源材料

材料清單：sources/global-frontier/G01-004/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://www.nature.com/articles/s41467-025-65742-8.pdf>) 先讀原始方法、結果與限制。
- [2](<https://researchportal.ip-paris.fr/en/organisations/laboratoire-doptique-appliqu%C3%A9e/>) 核對作者機構關係。
- [3](<https://zenodo.org/records/17260117>) 查資料／文件可取得範圍與版本。
- [4](<https://loa.ensta-paris.fr/fr/recherche/groupe-de-recherche-upx/>) 核對研究群實際方向。

## 參考文獻

[1] Chaojie Zhang, Douglas Storey, Alexander Knetsch, Sébastien Corde, Chan Joshi. Plasma-wakefield accelerator simultaneously boosts electron beam energy and brightness. 2025. peer-reviewed. https://www.nature.com/articles/s41467-025-65742-8.pdf
DOI: 10.1038/s41467-025-65742-8
查核範圍：已讀全文的能量、發射度、反演、PIC、資料與程式段；作者名單節錄，PDF 第一頁核對 Corde 雙隸屬。

[2] Institut Polytechnique de Paris. Laboratoire d’optique appliquée — Institut Polytechnique de Paris. 2026. official. https://researchportal.ip-paris.fr/en/organisations/laboratoire-doptique-appliqu%C3%A9e/
DOI: 未提供
查核範圍：已讀合作單位 CNRS、École Polytechnique、ENSTA 及 Corde 名單；無發布日期，year 為查核年。

[3] Chaojie Zhang, Douglas Storey, Sébastien Corde. Source Data for: Plasma-Wakefield Accelerator Simultaneously Boosts Electron Beam Energy and Brightness. 2025. open-data. https://zenodo.org/records/17260117
DOI: 10.5281/zenodo.17260117
查核範圍：核對 v1、檔案清單及 API 中 CC-BY-4.0；已下載並閱讀圖 2b 原始腳本和欄位，未執行。

[4] Laboratoire d’Optique Appliquée. UPX — Laboratoire d’Optique Appliquée. 2026. official. https://loa.ensta-paris.fr/fr/recherche/groupe-de-recherche-upx/
DOI: 未提供
查核範圍：核對研究方向與 Sebastien Corde, Prof. (Ecole Polytechnique)；無發布日期，year 為查核年。


---

# TUM：以 tensor jump method 模擬耗散量子多體系統

Tensor jump method for large-scale open quantum dynamics

學門：X01
機構：Technical University of Munich (TUM)
關係：2025 年原文將 Aaron Sander、Richard M. Milbradt、Robert Wille、Christian B. Mendl 列為 Technical University of Munich；TUM Chair for Design Automation 官方頁另核對 Sander 身分。這是與 WIAS、柏林自由大學等合作，不將其他作者機構歸入 TUM。
機構 ni2026-083：2025 年原文將 Aaron Sander、Richard M. Milbradt、Robert Wille、Christian B. Mendl 列為 Technical University of Munich；TUM Chair for Design Automation 官方頁另核對 Sander 身分。這是與 WIAS、柏林自由大學等合作，不將其他作者機構歸入 TUM。 [1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>) [2](<https://www.cda.cit.tum.de/team/sander/>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

對固定局域可觀測量，如何同時選擇軌跡數 N、步長 Δt 與 bond dimension χ，使耗散動力學的總誤差有可檢驗的預算？

密度矩陣隨自旋數指數增長，隨機軌跡雖減少一次方維度，仍可能無法處理多體糾纏。此題結合矩陣乘積態、動態 TDVP、耗散收縮及 sampling MPS，研究如何把蒙地卡羅誤差與時間離散、投影誤差分開控制，而非只以能跑多少自旋評估演算法。

## 前沿意義

方法將隨機量子跳躍與張量網路整合；最關鍵限制是糾纏和投影偏差不會因增加軌跡數自動消失。千自旋展示是指定模型基準，並非所有開放量子系統都可有效模擬。

## 先備理論

- GKSL／Lindblad 半群
- 量子軌跡與 Monte Carlo wave function
- MPS 正規形與 TDVP 切空間投影
- 算符分裂誤差及統計收斂

## 形式系統

```text
ρ̇=−i[H₀,ρ]+Σ_m γ_m(L_mρL_m†−½{L_m†L_m,ρ})
```

- ℏ=1；γ_m≥0；N 是獨立軌跡數。
- χ 是 MPS bond 上限，不是物理自旋維度。

假設：
- Markov、完全正且保跡的 Lindblad 模型；作者高效收縮採局域噪聲。

先指定物理生成元，再選其軌跡表示；有限 χ 近似不能重新定義成精確動力學。

## 核心理論推導

### 1. 分開有效 Hamiltonian 的兩部分

```text
H_eff=H₀−(i/2)Σ_m γ_m L_m†L_m ≡ H₀+H_D
```

非跳躍演化損失的範數給出跳躍機率；將非 Hermitian 衰減與 unitary 演化分離。 [1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>)

成立條件：各 γ 非負；態先正規化；單步跳躍近似需以步長收斂檢查。

### 2. 對非跳躍層採對稱分裂

```text
exp(−iH_eff Δt)=D(Δt/2)U(Δt)D(Δt/2)+O(Δt³)
```

局部三階缺陷在有限時間累積，不能宣稱整體誤差三階；跳躍與投影另行計帳。 [1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>)

成立條件：算符及其交換子在指定有限系統可控；U=exp(−iH₀Δt)，D=exp(−iH_DΔt)。

### 3. 以動態 TDVP 控制 MPS 流形

```text
∂ₜ|ψ(A)⟩=−iP_T(A)H₀|ψ(A)⟩
```

二站點更新容許 bond 增長，到 χ 上限後轉一站點；避免把耗散直接塞進 Hermitian TDVP。 [1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>)

成立條件：有限 χ 切空間投影仍有偏差；守恆性不保證所有局域可觀測量精確。

### 4. 局域跳躍及重新正規化

```text
p_m≈Δt γ_m⟨L_m†L_m⟩；|ψ⟩↦L_m|ψ⟩/||L_mψ||
```

以耗散後範數損失決定是否跳躍，再依通道相對權重抽樣。 [1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>)

成立條件：此 p_m 是一階說明式；實際 TJM 按耗散收縮層計算範數，不可混用成另一演算法。

### 5. sampling MPS 保留半步層

```text
F_init=J D(Δt/2)，F_mid=J D(Δt)U(Δt)，F_final=J D(Δt/2)U(Δt)
```

內部 sampling 態與可量測軌跡態有別；輸出時在副本施加最後半步，避免破壞後續算符次序。 [1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>)

成立條件：乘積由右向左作用；每個 J 依該層範數重新抽樣；時間索引須依原文初始化慣例。

### 6. 統計誤差與系統偏差分離

```text
⟨O⟩_N=N⁻¹Σ_a⟨ψ_a|O|ψ_a⟩；SE=√(Var(O_a)/N)
```

先固定 Δt、χ 掃描 N，再固定統計精度掃描離散設定；N⁻¹ᐟ² 只描述抽樣部分。 [1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>) [3](<https://github.com/munich-quantum-toolkit/yaqs>)

成立條件：獨立有限方差軌跡；不可把有限維矩陣範數等價解讀為所有觀測及精度下常數都與系統大小無關。

## 證據與結果

原文以小型 Ising 鏈比較直接 Lindblad 求解，並分析時間步長與軌跡數帶來的誤差。 [1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>)

證據閱讀範圍：full-text
限制：小系統對照不足以驗證任意大系統；需另掃描 bond 截斷與糾纏。

作者展示 1,000 自旋 XXX 鏈：χ=4、100 條噪聲軌跡、Δt=0.5 的基準約需 7.5 小時。 [1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>)

證據閱讀範圍：full-text
限制：這是作者指定硬體與參數的運行結果，本輪未重跑；不能外推成一般高糾纏模型的計算成本。

## 方法

- 分裂耗散與動態 TDVP
- 獨立軌跡並行與局域可觀測量收縮
- 三軸收斂掃描：N、Δt、χ

## 未解問題

- 強糾纏淬火下，是否可用局域誤差指標自動增大 χ，避免只看軌跡誤差而誤判收斂？（編輯延伸提案）[1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>)
- 加入相關多站點耗散後，收縮成本、跳躍抽樣與步長誤差會如何改變？（編輯延伸提案）[1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>)

## 重現研究設計：從小鏈 Lindblad 基準驗證 TJM 誤差分解

輸入：MQT YAQS 為 MIT 開源；本地保存一個固定 commit 的 analog_tjm.py 及 LICENSE。論文數值資料需向通訊作者合理請求，現行 main 不保證等同論文版本。

1. 先固定論文相容版本、依賴及亂數種子策略。
2. 建立小型橫場 Ising 鏈及原文局域衰減、去相干設定。
3. 用直接密度矩陣演化產生獨立基準。
4. 固定 χ、Δt，以多個 N 檢查誤差斜率及信賴區間。
5. 增大 χ 並減半步長，檢查偏差是否低於抽樣誤差。
6. 最後才擴到大鏈；輸出時間、記憶體、截斷資訊及局域磁化。

基線：同一生成元的直接 Lindblad 小系統解

診斷：
- trace／正規化
- 磁化差
- N⁻¹ᐟ² 斜率
- χ 與步長敏感度

交付：
- 資料與版本清單
- 原圖對照及誤差表
- 未能重建環節與原因

計算資源：小鏈可用一般多核心 CPU；千站點與作者硬體時數僅作參考，不保證本機耗時。
範圍：本輪保存程式供稽核，未安裝或執行 YAQS；大系統只能作收斂與局域交叉檢查。
預期用途：本輪僅查核來源、保存授權檔案並制定方案，尚未執行原始分析；下載成功不等於科學結果已重現。

## 本機來源材料

材料清單：sources/global-frontier/G01-005/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf>) 先讀原始方法、結果與限制。
- [2](<https://www.cda.cit.tum.de/team/sander/>) 核對作者機構關係。
- [3](<https://github.com/munich-quantum-toolkit/yaqs>) 核對原始程式及授權。
- [4](<https://mqt.readthedocs.io/projects/yaqs/en/latest/>) 查資料／文件可取得範圍與版本。

## 參考文獻

[1] Aaron Sander, Maximilian Fröhlich, Martin Eigel, Jens Eisert, Patrick Gelß, Michael Hintermüller, Richard M. Milbradt, Robert Wille, Christian B. Mendl. Large-scale stochastic simulation of open quantum systems. 2025. peer-reviewed. https://www.cda.cit.tum.de/files/eda/2025_large_scale_stochastic_simulation.pdf
DOI: 10.1038/s41467-025-66846-x
查核範圍：已讀 TUM 作者網站所存期刊全文：作者隸屬、算符分裂、sampling MPS、算法、千站點及資料聲明。

[2] Technical University of Munich. Aaron Sander — Chair for Design Automation. 2026. official. https://www.cda.cit.tum.de/team/sander/
DOI: 未提供
查核範圍：核對 TUM School of Computation, Information and Technology 與研究人員頁；無發布日期，year 為查核年。

[3] Chair for Design Automation, TUM. MQT YAQS source repository. 2026. open-source. https://github.com/munich-quantum-toolkit/yaqs
DOI: 未提供
查核範圍：已查 MIT LICENSE，保存 commit d08b984431880085e7c8ef9afa03c2b1748276af 的 analog_tjm.py；不是已執行的論文快照。

[4] Munich Quantum Toolkit. MQT YAQS documentation. 2026. open-source. https://mqt.readthedocs.io/projects/yaqs/en/latest/
DOI: 未提供
查核範圍：已查官方文件入口、analog simulation 及參數導航；latest 會變更，year 為查核年。


---

# LMU：混合維度 Hubbard 模型中的個別條紋與隱藏自旋序

Individual stripes and hidden spin order in a mixed-dimensional Fermi–Hubbard system

學門：P07
機構：Ludwig Maximilians University of Munich (LMU)
關係：2025 年原文將 Henning Schlömer、Fabian Grusdt 列於 LMU Arnold Sommerfeld Center／物理學院，Immanuel Bloch 亦有 LMU 物理學院隸屬。實驗與 MPQ、MCQST 合作；通訊作者 Bourgund、Hilker 的原文隸屬為 MPQ／MCQST，不把兩者直接稱為 LMU 教員。LMU 官方新聞確認合作關係。
機構 ni2026-105：2025 年原文將 Henning Schlömer、Fabian Grusdt 列於 LMU Arnold Sommerfeld Center／物理學院，Immanuel Bloch 亦有 LMU 物理學院隸屬。實驗與 MPQ、MCQST 合作；通訊作者 Bourgund、Hilker 的原文隸屬為 MPQ／MCQST，不把兩者直接稱為 LMU 教員。LMU 官方新聞確認合作關係。 [1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>) [2](<https://www.lmu.de/en/about-lmu/structure/central-university-administration/media-relations-and-communications/press-room/press-release/quantum-simulation-first-signs-of-stripe-formation-56b8e31c.html>)
狀態：研究導讀，原始結果尚未重現
查核：2026-11-23

## 研究問題

當空穴只能主要沿 x 運動、自旋仍沿兩方向交換時，哪些統計量能區分獨立空穴對、有限長條紋及真正長程電荷有序？

在摻洞的反鐵磁系統，單張照片出現對齊空穴可能只是偶然。此題從超晶格造成的混合維度出發，將有效交換耦合、連通空穴相關、條紋長度統計與自旋 string correlator 串聯，研究如何建立超越兩粒子聚集的證據，同時避免把局部結構誤判成熱力學條紋相。

## 前沿意義

混合維度提高可觀測的磁性吸引尺度，讓量子氣體顯微鏡接近原先難以觸及的摻雜關聯區；但實驗溫度、系統尺寸及殘餘橫向運動仍限制相的判定。

## 先備理論

- 強耦合 Hubbard 與 Schrieffer–Wolff 變換
- 有限溫度 MPS purification
- 高階連通關聯及重抽樣
- 反鐵磁畴壁與 squeezed-space 表示

## 形式系統

```text
H=−Σ⟨ij⟩σ t_ij P(c†ᵢσcⱼσ+h.c.)P +Σ⟨ij⟩J_ij(Sᵢ·Sⱼ−nᵢnⱼ/4)
```

- P 排除雙佔據；t_x 非零，最近鄰 t_y 受抑制。
- J_x、J_y 為自旋交換，nᵢʰ 為空穴佔據。

假設：
- U 及 |U±Δ| 大於裸穿隧，使強耦合展開受控。
- 保留殘餘次近鄰穿隧作系統誤差，不能將其設為實驗上精確零。

限制電荷運動與保留自旋交換是兩件不同的事；共同促成條紋方向的有效吸引。

## 核心理論推導

### 1. 虛躍遷保留橫向交換

```text
J_y=2(t′_y)²[(U−Δ)⁻¹+(U+Δ)⁻¹]
```

兩個中間雙佔據態有不同能量代價；偏置抑制共振穿隧仍保留超交換。 [1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>)

成立條件：|U±Δ|≫t′_y；接近 Δ=U 的共振區此二階式失效。

### 2. 有限系統連通空穴相關

```text
g_hh(d)−1=平均_i[⟨nᵢʰnᵢ₊dʰ⟩/(⟨nᵢʰ⟩⟨nᵢ₊dʰ⟩)−1−δ₀]
```

扣除有限粒子數與摻雜分箱造成的全域偏置，否則隨機模型也可能顯示假反相關。 [1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>)

成立條件：各格點平均空穴數非零；δ₀ 須依同一系統尺寸與粒子數分布估計。

### 3. 高階關聯排除只含兩粒子對的解釋

```text
κ₃(A,B,C)=⟨ABC⟩−⟨AB⟩⟨C⟩−⟨AC⟩⟨B⟩−⟨BC⟩⟨A⟩+2⟨A⟩⟨B⟩⟨C⟩
```

以空穴佔據建連通三點量，檢查垂直延伸結構是否超出兩點項所能解釋。 [1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>)

成立條件：此為一般 cumulant 展開；和原圖比較還需使用作者的空間平均及正規化，不能直接拿此式數值替代。

### 4. 用自旋 string 消除空穴引起的奇偶翻轉

```text
C_string,raw(i,d)=⟨Sᶻᵢ [∏_{j=1}^{d−1}(−1)^(nʰᵢ₊j)] Sᶻᵢ₊d⟩
```

若洞兩側呈反相畴壁，補償奇偶符號會恢復隱藏自旋相關。 [1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>)

成立條件：此處列未正規化核心；原圖另扣一點均值並除標準差。局部正相關不能單獨證明長程序。

### 5. 將快照轉成可反駁的條紋統計

```text
δζ(ℓ)=ζ_mixD(長度≥ℓ)−ζ_random(長度≥ℓ)
```

使用相鄰鏈空穴橫向距離至多一格的操作定義，並固定同一摻雜與幾何的隨機基準。 [1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>) [3](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-024-08270-7/MediaObjects/41586_2024_8270_MOESM4_ESM.xlsx>)

成立條件：每條連通路徑的重複計數規則須與作者一致；演算法閾值是定義的一部分。

### 6. 分開實驗有限結構與理論有序相

```text
ρ_β=Tr_aux |Ψ_β⟩⟨Ψ_β|，|Ψ_β⟩∝exp(−βH/2)|Ψ₀⟩
```

purification 與鏈別粒子守恆可比較溫度和有限寬度；2023 理論的結構因子峰分裂不能直接移植為 2025 實驗已測得。 [1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>) [4](<https://par.nsf.gov/servlets/purl/10429890>)

成立條件：理論需檢查 bond、長寬與邊界；實驗交換各向異性及殘餘穿隧不同。

## 證據與結果

實驗的空穴關聯及條紋長度分布呈現超出隨機排列的延伸結構，支持個別波動條紋。 [1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>)

證據閱讀範圍：full-text
限制：公開圖 4 是處理後統計；本輪未取得全部實驗快照，無法獨立重跑選樣與 bootstrap。

跨洞自旋相關及 string correlator 的符號變化與反鐵磁畴壁相容。 [1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>)

證據閱讀範圍：full-text
限制：相關長度有限；未在此實驗證明長程條紋相或超導。2023 理論相圖不能當作本實驗量測結果。

## 方法

- 超晶格混合維度量子模擬
- 空穴高階關聯與隨機快照基準
- 有限溫度 MPS 及自旋 string 診斷

## 未解問題

- 個別條紋間交互作用是否產生長程排序；升溫時空穴是否出現真正解束縛轉變？（來源提出）[1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>)
- 改變條紋連通閾值、空穴偵測錯誤率及摻雜分箱後，超額長度分布是否仍穩健？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>)

## 重現研究設計：重建圖 4 統計，再檢驗條紋操作定義的穩健性

輸入：公開 CC-BY-4.0 Source Data Fig. 4 已下載；含 Fig 4a、Fig 4a inset、Fig 4b 三工作表。完整快照及分析程式依原文須向通訊作者合理請求，未見可直接下載的完整程式倉庫。

1. 核對 xlsx 雜湊、三工作表名稱及欄位。
2. 重繪 mixD、2d、random 及 theory 的長度分布，保留每個點。
3. 檢查 inset 的差值與主圖相減是否相符，釐清正規化。
4. 申請逐張快照、遮罩與作者分析版本後才重算連通路徑。
5. 按原文以快照為單位 bootstrap，保持同一摻雜分箱。
6. 改變偵測錯誤率與連通閾值，並和有限溫度小梯子 MPS 比較。

基線：作者圖 4 及相同幾何／粒子數條件的隨機空穴分布

診斷：
- 分布正規化
- 主圖／差值一致性
- 抽樣區間
- 閾值及有限尺寸敏感度

交付：
- 資料與版本清單
- 原圖對照及誤差表
- 未能重建環節與原因

計算資源：繪圖與快照統計可用 CPU；低溫寬梯子 MPS 可能需大量記憶體，取決於 bond 收斂。
範圍：公開表格可做圖表級對照；不能由表格倒推出原始 11,675 次實驗快照。
預期用途：本輪僅查核來源、保存授權檔案並制定方案，尚未執行原始分析；下載成功不等於科學結果已重現。

## 本機來源材料

材料清單：sources/global-frontier/G01-006/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [1](<https://www.nature.com/articles/s41586-024-08270-7.pdf>) 先讀原始方法、結果與限制。
- [2](<https://www.lmu.de/en/about-lmu/structure/central-university-administration/media-relations-and-communications/press-room/press-release/quantum-simulation-first-signs-of-stripe-formation-56b8e31c.html>) 核對作者機構關係。
- [3](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-024-08270-7/MediaObjects/41586_2024_8270_MOESM4_ESM.xlsx>) 查資料／文件可取得範圍與版本。
- [4](<https://par.nsf.gov/servlets/purl/10429890>) 比較理論設定與實驗條件。

## 參考文獻

[1] Dominik Bourgund, Thomas Chalopin, Petar Bojović, Henning Schlömer, Si Wang, Titus Franz, Sarah Hirthe, Annabelle Bohrdt, Fabian Grusdt, Immanuel Bloch, Timon A. Hilker. Formation of individual stripes in a mixed-dimensional cold-atom Fermi–Hubbard system. 2025. peer-reviewed. https://www.nature.com/articles/s41586-024-08270-7.pdf
DOI: 10.1038/s41586-024-08270-7
查核範圍：已讀期刊全文的隸屬、式 1–6、實驗參數、Methods、有效模型與資料聲明；日期按 PDF 的 Published online。

[2] LMU Munich. Quantum simulation: First signs of stripe formation. 2025. official. https://www.lmu.de/en/about-lmu/structure/central-university-administration/media-relations-and-communications/press-room/press-release/quantum-simulation-first-signs-of-stripe-formation-56b8e31c.html
DOI: 未提供
查核範圍：已讀 LMU 官方新聞核對 MPQ、MCQST、LMU 合作；科學細節以原文為準。

[3] Dominik Bourgund, Timon A. Hilker. Source Data Fig. 4 — Formation of individual stripes. 2025. open-data. https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-024-08270-7/MediaObjects/41586_2024_8270_MOESM4_ESM.xlsx
DOI: 未提供
查核範圍：期刊原頁 Source Data Fig. 4 連結；已下載 14,409 bytes 並讀 ZIP/XML 欄位及三工作表，未執行統計。

[4] Henning Schlömer, Annabelle Bohrdt, Lode Pollet, Ulrich Schollwöck, Fabian Grusdt. Robust stripes in the mixed-dimensional t−J model. 2023. peer-reviewed. https://par.nsf.gov/servlets/purl/10429890
DOI: 10.1103/PhysRevResearch.5.L022027
查核範圍：已讀作者公開全文的 Hamiltonian、守恆 purification、有限寬度結構因子及限制；為理論背景，並非同一實驗資料。


---

# Cas9 與核小體的競爭：把可接近性、切割及產物滯留分開

Cas9–Nucleosome Recognition: Accessibility, Cleavage and Post-cleavage Retention

學門：C06, L02, X03, X06
機構：The University of Tokyo (UTokyo)
關係：原文列濡木理團隊於東京大學理學系生物科學，胡桃坂仁志團隊於同校定量生命科學研究所及理學系；兩位為通訊作者。水稻試驗由 NARO 等合作者參與，並非東京大學單獨完成。
機構 ni2026-016：原文列濡木理團隊於東京大學理學系生物科學，胡桃坂仁志團隊於同校定量生命科學研究所及理學系；兩位為通訊作者。水稻試驗由 NARO 等合作者參與，並非東京大學單獨完成。 [1](<https://www.nature.com/articles/s41467-024-54768-z>) [2](<https://www.iqb.u-tokyo.ac.jp/kurumizakalab/news.html>)
狀態：研究導讀，尚未重現
查核：2026-11-23

## 研究問題

Cas9 對核小體進出端與 linker DNA 的結合，何時促進切割、何時只是穩定切割後產物？靜態結構與突變實驗如何排除兩種解釋？

真核 DNA 並非裸露底物。這篇研究以多色原位電泳區分核小體、Cas9 與 DNA，配合切割後複合體的冷凍電顯結構，檢驗「結合越穩，編輯越好」是否成立。重點是辨識可接近性、反應完成與產物滯留三種不同觀察量。

## 前沿意義

結構呈現的是被分離出的狀態，不能直接當作反應的時間順序。本作把 DNA 解纏、非特異接觸及細胞內效應連起來，同時揭露體外增益無法直接外推至染色質中的限制。

## 先備理論

- 單粒子冷凍電顯、FSC 與局部解析度
- 蛋白質－DNA 結合平衡與酵素動力學
- 核小體超螺旋位置、DNA breathing 與多色電泳定量

## 形式系統

```text
f_bound=I_complex/(I_free+I_complex)；f_cut=I_products/(I_substrate+I_products)
```

- I 為扣除背景並校正標記／片段差異後的相應訊號；兩個比例是不同觀察量。
- 此式整理原文電泳定量邏輯，並非已擬合的反應速率模型。

假設：
- 通道串色、飽和與片段標記差異已檢查；不能跨螢光通道直接相比絕對強度。
- 冷凍電顯選到的 DNA-attached 複合體為切割後狀態，不代表全部溶液構形。

複合體增加可能來自較快結合、較慢解離或產物累積，必須與切割訊號和對照共同解讀。

## 核心理論推導

### 1. 在共同底物分母上估計結合與切割

```text
q_j=(I_j−B_j)/η_j；b=Σ_bound q_j/Σ_all q_j；c=Σ_cut q_j/Σ_all q_j
```

編輯重分析定義：I_j 為帶積分、B_j 為同尺寸局部背景、η_j 為預先校準的訊號響應；以 DNA 標記通道建立共同底物分母，再用其他通道辨識複合體。逐位置得到可比較的 b、c。 [1](<https://www.nature.com/articles/s41467-024-54768-z>)

成立條件：每初始 DNA 底物的標記數與回收需一致，重疊／飽和帶須排除或建模；跨通道總強度不能直接相加。原文以 ImageJ 定量，未聲稱原作者使用此校正模型。

### 2. 從分類而非單一平均建立結構

```text
p(image)=Σ_c p(c) p(image|projection(ρ_c))
```

原文觀察 Cas9 與核小體相對位置波動，再分析 DNA-attached 類別；混合構形平均會模糊接觸面。 [1](<https://www.nature.com/articles/s41467-024-54768-z>) [4](<https://www.ebi.ac.uk/emdb/EMD-39431>)

成立條件：此為單粒子分類的概念似然；原文使用 cryoSPARC，不聲稱重寫其最佳化器。

### 3. 辨識反應狀態與解析度邊界

```text
FSC(k)=ΣF₁F₂*/√(Σ|F₁|²Σ|F₂|²)
```

HNH／REC2 無序及切口附近 DNA 密度缺失支持切割後狀態；半圖與模型驗證用來約束解讀。 [1](<https://www.nature.com/articles/s41467-024-54768-z>) [3](<https://www.rcsb.org/structure/8YNY>) [4](<https://www.ebi.ac.uk/emdb/EMD-39431>)

成立條件：正文方法寫 4.56 Å，PDB／EMDB 登錄為 4.52 Å；保留兩者，未釐清差異前不挑一個冒稱一致。

### 4. 以聯合狀態界指出終點分率的不可識別性

```text
b=p_B,pre+p_B,post；c=p_F,post+p_B,post；max(0,b+c−1)≤p_B,post≤min(b,c)
```

編輯推理：將同一底物群分成結合／游離與切割前／後四狀態。只有結合邊際 b 與切割邊際 c，通常不能唯一決定切割後仍結合的比例；因此 PI edge 使結合下降而切割不變，與產物滯留變動相容，但不單獨證明該機制。 [1](<https://www.nature.com/articles/s41467-024-54768-z>)

成立條件：界限要求 b、c 對同一底物母群與相容條件；不同時間或分母的實驗不能直接代入。四狀態為編輯識別性分析，非原文已擬合的速率模型；需狀態專一量測才能縮小界限。

### 5. 用可計算效應差連接體外與細胞讀出

```text
δ_s=mean(f_mut,s)−mean(f_WT,s)；Ψ=δ_vivo−δ_vitro；SE_paired(δ_s)=sd(f_mut,s−f_WT,s)/√n_s
```

編輯重分析：各系統先估變體相對野生型的比例差，再比較 Ψ；有原始批次／標的配對才使用配對差標準誤，並按批次重抽樣檢查不確定度。這使「細胞內增益較小」成為能對數值與樣本層級查核的陳述。 [1](<https://www.nature.com/articles/s41467-024-54768-z>)

成立條件：沒有原始配對記錄時改用兩組均值差及相應誤差，不能人造配對。體外切割與細胞編輯是不同端點，Ψ 僅是描述性交互對比，不能直接證明同一速率或染色質機制；此分析未執行。

## 證據與結果

原文顯示 linker／進出端可被接近，緊纏核心的區域受到阻擋；結構中約 15 bp DNA 從組蛋白核心剝離。 [1](<https://www.nature.com/articles/s41467-024-54768-z>)

證據閱讀範圍：full-text
限制：結構不能區分先自發解纏再捕捉，或 Cas9 主動誘導解纏；使用的是特定重組核小體。

PI edge 突變降低複合體形成卻未顯著改變相應切割；另一組 core-DNA 接觸突變在體外提高切割，水稻細胞中的增益較有限。 [1](<https://www.nature.com/articles/s41467-024-54768-z>)

證據閱讀範圍：full-text
限制：不能把所有 PI 接觸視為同一作用；此文不足以證明通用的細胞內編輯增強。

## 方法

- 以 Cas9、histone H4、DNA 的不同標記及多個核小體位置拆分結合與切割。
- 冷凍電顯分類 DNA-attached 構形，檢查缺失密度、模型對接與半圖一致性。
- 將去尾組蛋白、PI edge 與 core-DNA 接觸突變分組，再比較裸 DNA、核小體及細胞內結果。

## 未解問題

- 如何分辨 Cas9 捕捉自發解纏和 Cas9 誘導解纏的先後順序？（來源提出）[1](<https://www.nature.com/articles/s41467-024-54768-z>)
- 以時間解析或單分子資料聯合擬合結合、切割與解離速率，能否預測體外增益何時在細胞內消失？（編輯延伸提案）[1](<https://www.nature.com/articles/s41467-024-54768-z>)

## 重現研究設計：重算原結構接觸與結合／切割差異

輸入：PDB 8YNY、EMD-39431 主圖與半圖、原文 Source Data、樣品／突變對照表；原始顯微影像是否另存須再確認。

1. 核對 8YNY／EMD-39431 版本、座標鏈及公開日期；保留正文與登錄解析度差異。
2. 對原圖與半圖計算 FSC／局部品質，檢查模型接觸是否位於低解析區。
3. 依原圖不同通道、底物和變體重算帶強度及結合／切割比例，不把兩比例合併。
4. 對照每個獨立樣本和細胞內位點的效應分布；列出統計方法、誤差棒和失配來源。

基線：原文 Fig. 1–4、野生型與裸 DNA；結構對照以登錄模型及半圖為準。

診斷：
- 通道串色、背景、飽和與片段標記。
- 結構局部解析度及體外／細胞內方向是否一致。

交付：
- 逐變體效應及原圖數值對照表。
- 接觸／密度可信區域與解析度差異紀錄。

計算資源：座標分析可用 CPU；密度圖與半圖重分析需足夠 RAM，從原始微影像重建通常需 GPU 與更大儲存。
範圍：已歸檔 CC0 座標；沒有重新製備樣品、重建粒子影像或執行細胞實驗。
預期用途：預期產出與原圖／原表對照的數值、版本和差異報告；目前只完成來源閱讀及指定小檔歸檔，未執行原始研究重現。

## 本機來源材料

材料清單：sources/global-frontier/G01-007/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://www.iqb.u-tokyo.ac.jp/kurumizakalab/news.html>) 確認東京兩個研究群與原文關係。
- [1](<https://www.nature.com/articles/s41467-024-54768-z>) 依結合、結構、不同接觸突變和細胞內結果讀。
- [3](<https://www.rcsb.org/structure/8YNY>) 檢查座標與驗證資訊。
- [4](<https://www.ebi.ac.uk/emdb/EMD-39431>) 查半圖、密度圖及登錄解析度。

## 參考文獻

[1] Reina Nagamura, Tomoya Kujirai, Junko Kato, Yutaro Shuto, Tsukasa Kusakizako, Hisato Hirano, Masaki Endo, Seiichi Toki, Hiroaki Saika, Hitoshi Kurumizaka, Osamu Nureki. Structural insights into how Cas9 targets nucleosomes. 2024. peer-reviewed. https://www.nature.com/articles/s41467-024-54768-z
DOI: 10.1038/s41467-024-54768-z
查核範圍：讀取公開 HTML 的結果、方法、討論、作者隸屬與資料聲明；未逐一閱讀全部補充檔。正文僅暫存 /tmp，未歸檔全文。

[2] 東京大學胡桃坂研究室. Kurumizaka Laboratory — News. 頁面未標年份. official. https://www.iqb.u-tokyo.ac.jp/kurumizakalab/news.html
DOI: 未提供
查核範圍：官方網頁確認 2025-01-06 論文發布條目；期刊正式日期仍為 2024-12-30。

[3] Reina Nagamura, Tomoya Kujirai, Tsukasa Kusakizako, Hisato Hirano, Hitoshi Kurumizaka, Osamu Nureki. 8YNY: Structure of Cas9-sgRNA ribonucleoprotein bound to nucleosome. 2025. official. https://www.rcsb.org/structure/8YNY
DOI: 10.2210/pdb8YNY/pdb
查核範圍：直接讀登錄與 4.52 Å／發布日期，已下載原始 cif.gz；未完成結構數值驗證。

[4] Reina Nagamura, Tomoya Kujirai, Hitoshi Kurumizaka, Osamu Nureki. EMD-39431: Structure of Cas9-sgRNA ribonucleoprotein bound to nucleosome. 2025. official. https://www.ebi.ac.uk/emdb/EMD-39431
DOI: 未提供
查核範圍：直接讀登錄，確認主圖、兩半圖、元資料與驗證報告連結；未下載大圖。


---

# 孔內沉澱作為記憶狀態：電壓如何把固態奈米孔變成離子元件？

Voltage-Controlled Precipitation and Stateful Transport in Solid-State Nanopores

學門：C03, C05, P02, X06
機構：The University of Osaka (UOsaka)
關係：原文第一單位為 Osaka University 的 Institute of Scientific and Industrial Research，筒井真楠與川合知二為通訊作者；東京大學與義大利團隊合著。名冊 Osaka 與現行 The University of Osaka 為同一母機構，不因英譯變更重複計數。
機構 ni2026-094：原文第一單位為 Osaka University 的 Institute of Scientific and Industrial Research，筒井真楠與川合知二為通訊作者；東京大學與義大利團隊合著。名冊 Osaka 與現行 The University of Osaka 為同一母機構，不因英譯變更重複計數。 [1](<https://www.nature.com/articles/s41467-025-56052-0>) [2](<https://resou.osaka-u.ac.jp/ja/research/2025/20250205_2>)
狀態：研究導讀，尚未重現
查核：2026-11-23

## 研究問題

在高離子強度、孔徑遠大於屏蔽長度時，如何證明極端整流來自孔內沉澱，而不是離子遷移率、濃差電位或焦耳熱？

這篇研究把傳統固定幾何孔道改成會沉澱與溶解的化學系統。強整流並非只由帶電壁面選擇離子造成；研究透過不同鹽、無磷酸鹽、電壓掃描速度及局部溫度對照，建立孔內反應的證據鏈。

## 前沿意義

電流讀值同時改變孔道的化學狀態，量測本身成為系統歷史的一部分。需要把靜態傳輸、反應時間及初始化分開，才能判斷記憶效應是否可重複。

## 先備理論

- 電解質輸運、Debye／Dukhin 長度與 access resistance
- 沉澱溶解平衡與非平衡反應動力學
- 遲滯、狀態變數與低電流雜訊計量

## 形式系統

```text
R_pore≈ρ[4L/(πd²)+1/d]；r_rec=|I(+1 V)/I(−1 V)|
```

- 第一式為均勻電解液下圓柱孔加兩側 access resistance 的基準。
- ρ 為電阻率、L 為膜厚、d 為有效孔徑；反應孔的 d 隨歷史改變。

假設：
- Maxwell–Hall 基準適用於無顯著表面導電、近似圓孔及均勻導電率。
- 沉澱後不能用單一電流值唯一反推孔徑，因局部成分及幾何也改變。

先用無反應控制建立傳輸基線，再以獨立化學證據解釋額外非線性。

## 核心理論推導

### 1. 從可解析的歐姆孔建立基準

```text
G₀=1/{ρ[4L/(πd²)+1/d]}
```

以均勻 NaCl 控制檢查幾何與電導尺度，再比較不同鹽的遷移率效應。 [1](<https://www.nature.com/articles/s41467-025-56052-0>)

成立條件：此式不拿來擬合沉澱後不規則窄縫。

### 2. 用反應組分對照識別機制

```text
M²⁺+phosphate ⇌ metal-phosphate(s)
```

無磷酸鹽控制消除強阻塞，且混合液沉澱有光譜證據；因此單純鹽濃度或遷移率不足以解釋。 [1](<https://www.nature.com/articles/s41467-025-56052-0>)

成立條件：式子僅表示化學類別；不同 pH、金屬與磷酸根質子化不應套一個固定化學計量。

### 3. 用時間尺度拆分反應與掃描

```text
τ_scan≈ΔV/r_scan；τ_reaction/τ_scan 決定可達狀態
```

較慢掃描讓大孔也能累積沉澱，說明整流不是與時間無關的材料常數。 [1](<https://www.nature.com/articles/s41467-025-56052-0>)

成立條件：τ_reaction 是導讀的時間尺度記號，原文未給通用單一速率常數。

### 4. 以熱量和電位控制排除替代原因

```text
P_Joule=IV；ΔT=(V_thermo−V₀)/S_cal
```

局部熱電偶經外部加熱校準；在電流受抑時仍見暫態升溫，與化學放熱共同解讀。另以大孔估電極氧化還原位移。 [1](<https://www.nature.com/articles/s41467-025-56052-0>)

成立條件：熱電偶空間解析、掃描慢速與熱傳都限制反應焓定量；不可直接令反應熱等於 I V。

### 5. 以刪失界限及誤差傳遞檢查整流與記憶

```text
G_read=I_read/V_read；r=x/y；若 x≥x_L 且 0≤y≤L，則 r≥x_L/L；Var(r)/r²≈Var(x)/x²+Var(y)/y²−2Cov(x,y)/(xy)
```

固定初始化與讀取電壓比較循環。另提出編輯量測審查：x=|I(+1 V)|、y=|I(−1 V)|；若反向電流只能確定低於底限 L，報整流下界而非用零／任意小數造精確倍數。遠離底限時才用一階誤差傳遞，保留同次掃描的共變。 [1](<https://www.nature.com/articles/s41467-025-56052-0>) [3](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-56052-0/MediaObjects/41467_2025_56052_MOESM6_ESM.xlsx>)

成立條件：x_L 與 L 須來自校準並具有共同涵蓋意義；刪失時通常無有限上界。近零分母不適用一階常態近似。這是新增的不確定度／刪失審查方法，未宣稱原文已做，也未宣稱原文所有反向讀值皆被刪失。

## 證據與結果

300 nm 孔的 MnCl₂／含磷酸鹽 NaCl 配置，在指定掃描條件下報告整流比超過 40,000。 [1](<https://www.nature.com/articles/s41467-025-56052-0>)

證據閱讀範圍：full-text
限制：比值依孔徑、掃描速度與電流底限；三次掃描的誤差不是不同晶片的大量重複。

經預先電壓循環初始化後，300 nm 孔呈夾縮遲滯與電壓脈衝調節導電，讀出功率可低於奈瓦。 [1](<https://www.nature.com/articles/s41467-025-56052-0>)

證據閱讀範圍：full-text
限制：低功率不是完整系統能耗；原文指出未訓練的孔通常無法穩定由脈衝控制，長期陣列耐久仍待測。

## 方法

- 以同鹽／不同鹽及去除磷酸鹽的控制，分離普通離子遷移與沉澱反應。
- 配合 XPS／Raman 的化學訊號及 Au/Pt 奈米熱電偶，交叉檢查孔內反應。
- 按孔徑、掃速、預訓練和讀取電壓分析整流與脈衝歷史，保留電極氧化還原電位修正。

## 未解問題

- 在多孔陣列中，反應物耗盡與孔間耦合如何限制可獨立寫入的元件密度？（編輯延伸提案）[1](<https://www.nature.com/articles/s41467-025-56052-0>)
- 把儀器、寫入脈衝與初始化能耗納入後，記憶保留與能耗的最佳折衷在哪裡？（編輯延伸提案）[1](<https://www.nature.com/articles/s41467-025-56052-0>)

## 重現研究設計：重算整流比、掃速依賴與脈衝循環

輸入：原文 Source Data XLSX、Supplementary Data 1、原圖對應條件；完整原始時間軌跡依資料聲明需聯絡作者。Visual Basic 儀器程式未見公開 repo。

1. 逐工作表配對孔徑、鹽種、pH、掃速與電壓極性，先重算均勻鹽控制。
2. 在 ±1 V 與一致取樣方式計算整流比，將接近儀器底限的分母列為限制。
3. 重建掃速與初始化的不同歷史，禁止把不同孔或掃描重複當成同一獨立樣本。
4. 以 +0.1 V 讀值重算脈衝循環增減及能耗，另比較無磷酸鹽與熱電偶控制。

基線：Fig. 2 與 Fig. 5 的原圖／原條件；普通歐姆孔及未初始化狀態為必要控制。

診斷：
- 電流底限、電極位移、基線及取樣頻率。
- 同孔循環與跨孔重複分開、寫讀能耗與資料缺漏。

交付：
- 逐孔 I–V、整流比與循環曲線對照。
- 完整原始資料和儀器程式的缺口清單。

計算資源：已整理曲線可用 CPU；器件重做需奈米加工、低雜訊電流及熱電偶校準設施。
範圍：本輪只查原文與官方資料入口，未下載受限授權資料或重做元件。
預期用途：預期產出與原圖／原表對照的數值、版本和差異報告；目前只完成來源閱讀及指定小檔歸檔，未執行原始研究重現。

## 本機來源材料

材料清單：sources/global-frontier/G01-008/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://resou.osaka-u.ac.jp/ja/research/2025/20250205_2>) 核對大阪產業科學研究所與合作分工。
- [1](<https://www.nature.com/articles/s41467-025-56052-0>) 依替代機制排除、反應、熱量與脈衝控制閱讀。
- [3](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-56052-0/MediaObjects/41467_2025_56052_MOESM6_ESM.xlsx>) 核對原圖可重算的數據範圍。
- [4](<https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-56052-0/MediaObjects/41467_2025_56052_MOESM3_ESM.xlsx>) 查看補充資料入口，區別公開圖表與需索取的原始資料。

## 參考文獻

[1] Makusu Tsutsui, Wei-Lun Hsu, Chien Hsu, Denis Garoli, Shukun Weng, Hirofumi Daiguji, Tomoji Kawai. Transmembrane voltage-gated nanopores controlled by electrically tunable in-pore chemistry. 2025. peer-reviewed. https://www.nature.com/articles/s41467-025-56052-0
DOI: 10.1038/s41467-025-56052-0
查核範圍：已讀公開 HTML 的主要結果、方法、作者隸屬、資料聲明及 CC-BY-NC-ND-4.0；全文只暫存 /tmp，未分享。

[2] 大阪大學. 次世代のDNAシークエンサーに向けた革新的新技術. 2025. official. https://resou.osaka-u.ac.jp/ja/research/2025/20250205_2
DOI: 未提供
查核範圍：已讀官方報導及產業科學研究所／國際合作者關係；沒有將單分子檢出誇稱成完整定序。

[3] Makusu Tsutsui, Tomoji Kawai. Source Data for voltage-gated nanopores. 2025. official. https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-56052-0/MediaObjects/41467_2025_56052_MOESM6_ESM.xlsx
DOI: 未提供
查核範圍：從原文 HTML 核對 Source Data 連結；未下載、未檢查工作表或另行確認資料再散布授權。

[4] Makusu Tsutsui, Tomoji Kawai. Supplementary Data 1 for voltage-gated nanopores. 2025. official. https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-025-56052-0/MediaObjects/41467_2025_56052_MOESM3_ESM.xlsx
DOI: 未提供
查核範圍：由原文補充資料列表核對檔案來源，未將連結存在視為已重現或已讀檔。


---

# 全球湖面季節性：遙測融合如何改變長期趨勢的解讀？

Global Lake Seasonality: Multisensor Fusion and Scale-aware Attribution

學門：X04, E03, M06, X02
機構：Tsinghua University
關係：原文與清華水利系官方新聞確認李洛祺、龍笛、王一鳴屬北京清華大學水利系及相關水科學實驗室；龍笛為通訊作者。R. Iestyn Woolway 屬 Bangor University，為合作單位而非清華分支。
機構 ni2026-008：原文與清華水利系官方新聞確認李洛祺、龍笛、王一鳴屬北京清華大學水利系及相關水科學實驗室；龍笛為通訊作者。R. Iestyn Woolway 屬 Bangor University，為合作單位而非清華分支。 [1](<https://www.nature.com/articles/s41586-025-09046-3>) [2](<https://www.civil.tsinghua.edu.cn/he/info/1043/2239.htm>)
狀態：研究導讀，尚未重現
查核：2026-11-23

## 研究問題

融合模型補出的高頻湖面變化，如何在標籤依賴、結冰遮罩及時間尺度選擇下仍能支持「季節性主導」的可檢查統計命題？

單一衛星常在時間頻率和空間細節間取捨，雲與冰又使觀測缺漏並非隨機。本作融合 MODIS 與 Landsat 衍生的 GSW，將月尺度湖面序列與季節、年際及長期變化相接。導讀保留作者資料欄位的實際定義，不把季節指標誤稱為方差解釋率。

## 前沿意義

科學結論依賴觀測模型與變異量定義。數百萬湖泊的連續性改善帶來新統計能力，也要求區分地表面積、儲水量和人為調控的因果機制。

## 先備理論

- 多源遙測、光譜水體分類與空間抽樣
- 季節－趨勢分解、序列自相關及比例檢定
- U-Net、空間注意力與訓練／驗證資料依賴

## 形式系統

```text
D_s = mean_y[sd_month(A_y)] / {mean_y[sd_month(A_y)] + sd_y[mean_month(A_y)]}
```

- A_y 是某湖在年份 y 的月面積；依作者 frozen flags 遮罩。
- 分子為 README 的 mean_seasonal_amplitude，第二項為 annual_means_std。

假設：
- 每年的有效月份與缺漏處理需對齊作者程式；季節不完整的年份可能偏移標準差。
- D_s 為標準差尺度相加後的比例，不是 Var(season)/Var(total)，也不是物理因果貢獻。

D_s>0.5 表示作者定義的年內尺度大於年平均的跨年尺度；不代表湖泊不受長期氣候變化影響。

## 核心理論推導

### 1. 先把觀測與歷史先驗分開

```text
x_t=(MODIS_t[6 bands],GSW_occurrence,GSW_recurrence)
```

U-Net 融合高頻光譜與高解析歷史水體資訊；歷史先驗不能被誤讀為當月直接觀測。 [1](<https://www.nature.com/articles/s41586-025-09046-3>)

成立條件：架構與輸入由公開延伸圖核對；未取得全部訓練超參數。

### 2. 從像素判定轉成湖面估計

```text
A_l(t)=Σ_{p∈polygon_l} a_p · 1{water_p(t)}
```

固定湖泊邊界、合併重疊規則和像素面積，再與 GSW 有效像素比較 precision／recall。 [1](<https://www.nature.com/articles/s41586-025-09046-3>) [4](<https://zenodo.org/records/15536395/files/README.md?download=1>)

成立條件：投影與像素面積、同月不同日期、共享標籤使誤差不是獨立白雜訊。

### 3. 遮罩後分開年內與跨年尺度

```text
s̄=mean_y(sd_month A_y)；s_a=sd_y(mean_month A_y)
```

作者資料旗標要求排除凍結月份，避免把結冰誤當乾涸；分別計算年內和年平均的跨年變化。 [4](<https://zenodo.org/records/15536395/files/README.md?download=1>)

成立條件：有效月份不足的處理需用原碼確認；不可自行補零。

### 4. 用作者定義判斷季節主導

```text
D_s=s̄/(s̄+s_a)；dominant ⇔ D_s>0.5
```

分別依湖數與面積彙整，不將比例當成正交方差分解；分母為零時需明列規則。 [4](<https://zenodo.org/records/15536395/files/README.md?download=1>) [1](<https://www.nature.com/articles/s41586-025-09046-3>)

成立條件：標準差相加的指標不具有變異數可加性的意義。

### 5. 將極端偏離與長期變化置於同量綱

```text
E_low=d_min/(|d_min|+23|b_STL|+s̄)
```

README 用低水極端相對年平均的負偏離 d_min，與 23 年趨勢量及平均季節尺度比較，保留負號表乾化。 [4](<https://zenodo.org/records/15536395/files/README.md?download=1>)

成立條件：單位均為面積；極端旗標門檻仍須原正文／程式確認，不能以任意分位數替代。

### 6. 比較頻率而非只比事件數

```text
Δf=n₂/N₂−n₁/N₁
```

比較 2001–2011 與 2013–2023 的有效觀測頻率；README 記載 proportions z-test，序列相依是額外敏感度問題。 [4](<https://zenodo.org/records/15536395/files/README.md?download=1>)

成立條件：相鄰月份不一定獨立，編輯建議再做區塊重抽樣；未稱原文已採用。

## 證據與結果

原文報告 2001–2023 年約 140 萬湖泊月序列，對 GSW 的流域中位使用者／生產者精度為 93%／96%。 [1](<https://www.nature.com/articles/s41586-025-09046-3>)

證據閱讀範圍：abstract
限制：GSW 同時參與模型資料建構，這不是完全獨立真值；雲、冰與月內時點差異仍影響精度。

原文報告季節主導湖泊約占全球湖面積 66%、湖數約六成；作者 README 明定其季節指標由兩個標準差尺度的比值形成。 [1](<https://www.nature.com/articles/s41586-025-09046-3>) [4](<https://zenodo.org/records/15536395/files/README.md?download=1>)

證據閱讀範圍：abstract
限制：面積加權與湖數統計不同；公開 README 能核對指標，但訂閱正文全部方法與 Code Ocean 腳本尚未取得。

## 方法

- 依原文 Extended Data Fig. 9 以六個 MODIS 波段和 GSW occurrence／recurrence 建立八通道輸入。
- 按流域訓練含空間注意力的 U-Net，再建立固定湖泊 ID 的月面積和結冰標記。
- 按作者 README 重算年內／跨年尺度、STL 趨勢欄位及兩時段極端頻率，檢查時間抽樣影響。

## 未解問題

- 使用真正獨立的 Sentinel／現地測量，季節主導比例會如何變動，尤其是先驗中罕見的新水域？（編輯延伸提案）[1](<https://www.nature.com/articles/s41586-025-09046-3>) [4](<https://zenodo.org/records/15536395/files/README.md?download=1>)
- 不同結冰月份、極端門檻和時間自相關處理，是否改變小湖與受調控水庫的結論？（編輯延伸提案）[4](<https://zenodo.org/records/15536395/files/README.md?download=1>)

## 重現研究設計：以作者月序列重算季節主導與極端指標

輸入：Zenodo 15536395 v7 的 README、5.5 GB 月序列表與 22.9 GB 分析表；原文引用的版本 DOI 14568609；Code Ocean 2429222；LakeATLAS ID 與 frozen flags。

1. 先固定版本並比較原文引用 DOI 與 v7 差異，只用 README 不足以執行重算。
2. 以可串流方式挑一個流域，再按原規則處理重疊湖泊與結冰月份。
3. 重算 s̄、s_a、D_s，檢查原分析欄位與單位／比例百分數編碼。
4. 重算低水極端相對量與兩時段頻率；核對原極端門檻後才擴大全球彙整。
5. 把不同有效月份與區塊重抽樣列為新增敏感度分析，與原值重現分開。

基線：原文 Fig. 2／Fig. 5 與作者 all_analysis 欄位；同一湖泊、版本、遮罩和統計權重。

診斷：
- 零分母、結冰／缺測、ID 合併、比例與百分數。
- 精度驗證共享 GSW 標籤、時間相依及面積加權。

交付：
- 流域逐湖原值／重算值對照與差異。
- 版本／遮罩／估計量定義及敏感度報告。

計算資源：分塊 CSV 重分析可用 CPU 與數十 GB 磁碟；完整遙測融合訓練需要 GEE、HPC 及更大量影像，非筆電直接重跑。
範圍：已歸檔 CC-BY-4.0 README，未下載兩個大型 CSV；訂閱全文及 Code Ocean 未完整取得，不能宣稱方法鏈已全部重現。
預期用途：預期產出與原圖／原表對照的數值、版本和差異報告；目前只完成來源閱讀及指定小檔歸檔，未執行原始研究重現。

## 本機來源材料

材料清單：sources/global-frontier/G01-009/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://www.civil.tsinghua.edu.cn/he/info/1043/2239.htm>) 確認清華水利系作者與合作方。
- [1](<https://www.nature.com/articles/s41586-025-09046-3>) 讀摘要、延伸圖與資料版本聲明。
- [3](<https://zenodo.org/records/15536395>) 固定可追溯版本及下載大小。
- [4](<https://zenodo.org/records/15536395/files/README.md?download=1>) 核對每個統計量的實際欄位公式。
- [5](<https://codeocean.com/capsule/2429222/tree>) 後續取得腳本後確認遮罩與極端門檻。

## 參考文獻

[1] Luoqi Li, Di Long, Yiming Wang, R. Iestyn Woolway. Global dominance of seasonality in shaping lake-surface-extent dynamics. 2025. peer-reviewed. https://www.nature.com/articles/s41586-025-09046-3
DOI: 10.1038/s41586-025-09046-3
查核範圍：已讀摘要、Extended Data Fig. 1–10、作者隸屬與資料程式聲明；HTML 明示訂閱正文，未讀完整正文方法，不標全文結果。

[2] 清華大學水利水電工程系. 水利系龙笛教授团队揭示全球百万湖泊水域面积的多尺度动态与季节性主导机制. 2025. official. https://www.civil.tsinghua.edu.cn/he/info/1043/2239.htm
DOI: 未提供
查核範圍：直接閱讀官方全文與第一／通訊作者、Bangor 合作關係。

[3] Luoqi Li, Di Long, Yiming Wang, R. Iestyn Woolway. Global dominance of seasonality in shaping lake-surface-extent dynamics — dataset v7. 2025. official. https://zenodo.org/records/15536395
DOI: 10.5281/zenodo.15536395
查核範圍：已讀 v7 登錄，HTML 授權為 CC-BY-4.0；技術建立日期 2025-05-28，頁面 publication date 為 2025-01-07，不混稱同一天。未下載大型 CSV。

[4] Luoqi Li, Di Long, Yiming Wang, R. Iestyn Woolway. README: monthly lake surface extent and analysis column definitions. 2025. official. https://zenodo.org/records/15536395/files/README.md?download=1
DOI: 未提供
查核範圍：已下載未修改的 15,155 bytes README、讀取公式與 frozen flags 說明，SHA-256 和 CC-BY-4.0 記入 manifest。

[5] Luoqi Li, Di Long. Author analysis capsule for global lake surface extent. 頁面未標年份. official. https://codeocean.com/capsule/2429222/tree
DOI: 未提供
查核範圍：由原文 Code availability 核對入口；直接工具存取 403，未讀腳本、未確認其獨立授權。


---

# SMRTnet：不輸入 RNA 三級結構時，分子互作預測還能辨識什麼？

SMRTnet: Multimodal RNA–Small-Molecule Prediction without Tertiary-Structure Inputs

學門：X02, C06, L02, M06
機構：Peking University (PKU)
關係：本篇為北京清華大學張強鋒與北京大學汪陽明團隊合作；汪陽明是共同通訊作者，原文列北大未來技術學院分子醫學研究所、基因功能與調控實驗室及 BEACON。多位第一作者屬清華，不將北大合著寫成北大單獨主導。
機構 ni2026-006：本篇為北京清華大學張強鋒與北京大學汪陽明團隊合作；汪陽明是共同通訊作者，原文列北大未來技術學院分子醫學研究所、基因功能與調控實驗室及 BEACON。多位第一作者屬清華，不將北大合著寫成北大單獨主導。 [1](<https://www.nature.com/articles/s41587-025-02942-z>) [2](<https://www.life.tsinghua.edu.cn/info/1131/7335.htm>)
狀態：研究導讀，尚未重現
查核：2026-11-23

## 研究問題

以 31 nt 局部視窗與隨機負配對訓練的分類器，如何在未見小分子、未知 RNA 構形及實際篩選基率下保持可用排序，而不把分數誤當結合常數？

SMRTnet 以 RNA 序列及二級結構、分子 SMILES 和圖結構整合互作訊號。它省去推論時的 RNA 三維輸入，但訓練標籤仍來自 PDB 複合體；必須區分資料來源、分類分數、物理親和力及細胞內功能。

## 前沿意義

研究把序列語言模型和局部結構資訊接到互作與實驗驗證，但真正難點是冷啟動泛化、負樣本定義及跨尺度證據；高 auROC 不保證新的 RNA／化學空間皆有效。

## 先備理論

- RNA 二級結構與構形族群、配體結合熱力學
- Transformer、圖注意力與跨模態表示
- 類別不平衡、冷啟動切分及分類校準

## 形式系統

```text
p=σ(FC(MDF(h_Rseq,h_Rstruct,h_Mseq,h_Mgraph)))；score_final=medianₖ pₖ
```

- RNA 分支使用 RNASwan-seq 與 CNN–ResNet；分子分支使用 MoLFormer 與 GAT。
- MDF 結合 co-attention／self-attention；k 為五折模型，輸出是互作分類分數。

假設：
- 輸入二級結構及 canonical SMILES 合法；31 nt 視窗無法表示所有長程三級接觸。
- 隨機配對負例只排除已知互作，不代表每一對都被實驗證實不結合。

不需三級結構作推論輸入，不等於不使用結構資料訓練；sigmoid 分數不是 Kd 或自由能。

## 核心理論推導

### 1. 把結構資料轉成有邊界的標籤

```text
dataset={(RNA_fragment₃₁,secondary,ligand,y)}
```

先由 PDB 提取接觸正例，再生成排除已知互作的負配對，標記究竟是已觀測互作還是未觀測配對。 [1](<https://www.nature.com/articles/s41587-025-02942-z>) [3](<https://github.com/Yuhan-Fei/SMRTnet>)

成立條件：資料標籤不是所有溶液條件下的普遍結合真值。

### 2. 各模態保留不同歸納偏好

```text
h_R=(LM_R(x),CNN_Res(x,bracket))；h_M=(LM_M(SMILES),GAT(graph))
```

序列分支提供上下文，結構分支提供配對／原子鄰接；七種消融用來檢查增益來自何處。 [1](<https://www.nature.com/articles/s41587-025-02942-z>) [3](<https://github.com/Yuhan-Fei/SMRTnet>)

成立條件：模型多一個分支不自動證明學到因果物理，須對齊容量與訓練。

### 3. 跨注意力整合再產生分數

```text
Attention(Q,K,V)=softmax(QKᵀ/√d)V；p=σ(logit)
```

原文 MDF 逐步整合 RNA－分子互作表示，再以分類解碼；此式表述標準注意力核心，不代替所有 MDF 層。 [1](<https://www.nature.com/articles/s41587-025-02942-z>) [3](<https://github.com/Yuhan-Fei/SMRTnet>)

成立條件：attention 熱點屬模型歸因，不能獨立當作原子接觸測量。

### 4. 把泛化主張限制在切分單位

```text
ligands_train ∩ ligands_test = ∅；p_final=median(p₁,…,p₅)
```

依原文小分子切分與五折集成重建評估；另外區分 RNA 家族及分子骨架相似性。 [1](<https://www.nature.com/articles/s41587-025-02942-z>)

成立條件：後兩種更嚴格切分屬編輯提出的壓力測試，不能誤稱原文均已完成。

### 5. 以適合篩選的閾值評估

```text
F₀.₅=1.25·precision·recall/(0.25·precision+recall)
```

原文以 F0.5 選分類閾值；在稀少命中情境需同報 precision-recall 與候選選取規則。 [1](<https://www.nature.com/articles/s41587-025-02942-z>)

成立條件：F0.5 偏重 precision，但分數基率改變會影響 PPV，不能把測試比例直接當篩選比例。

### 6. 讓構形與實驗驗證檢查解釋

```text
prediction → MST binding → site perturbation → cellular readout
```

以 loop／序列變體及結合實測檢驗模型位點，再將細胞讀值置於更下游的獨立證據層級。 [1](<https://www.nature.com/articles/s41587-025-02942-z>)

成立條件：二級結構預測與實驗構形未必一致；相關排序不等於所有機制已確認。

## 證據與結果

作者由 1,061 個 PDB 複合體建構 8,672 組 RNA 片段－分子正例，採 ligand-based split；五折不同正負比例的 auROC 約 0.830–0.844。 [1](<https://www.nature.com/articles/s41587-025-02942-z>)

證據閱讀範圍：full-text
限制：未見 ligand 不等於未見化學骨架或 RNA 家族；隨機負例及同源局部片段可使外推較容易。

對十個 RNA 標的、7,350 分子庫的預測後實驗驗證得到 40 個 nM 至 μM 親和力命中；MYC IRES 案例另做結合與細胞表型檢查。 [1](<https://www.nature.com/articles/s41587-025-02942-z>)

證據閱讀範圍：full-text
限制：命中數只對所測清單成立；蛋白下降／細胞表型並非已證明唯一 RNA on-target 機制，更不是臨床療效。

## 方法

- 以 RNA 語言與二級結構分支、分子語言與圖分支進行互補特徵學習及模態消融。
- 依小分子隔離訓練／驗證／測試，改變負樣本比例與種子，採五折中位數集成。
- 以原文基準、位點／loop 突變及 MST 實測階段檢查排序、局部解釋與結合證據。

## 未解問題

- 以 RNA 家族與小分子骨架同時隔離測試時，哪些模態仍提供增益，是否需要重新校準？（編輯延伸提案）[1](<https://www.nature.com/articles/s41587-025-02942-z>) [3](<https://github.com/Yuhan-Fei/SMRTnet>)
- 若同一 RNA 的多個構形及離子條件改變，可否以構形加權預測替代單一二級結構，並用結合實測分辨？（編輯延伸提案）[1](<https://www.nature.com/articles/s41587-025-02942-z>)

## 重現研究設計：固定原碼與資料切分重算互作分類及消融

輸入：作者 SMRTnet repo、data 目錄、原文 Supplementary Tables 1–6、Zenodo 14715564 權重及 14986116 原始 PDB 資料；固定各模型與 tokenization 版本。

1. 核對已保存 commit 3bb10428207cafcefa860defdd8e72cd5ea47988 與期刊使用版本的差異；保存資料 hash 及授權。
2. 先執行作者小基準推論，確認 31 nt 視窗、二級結構和分子圖預處理一致。
3. 依原 ligand split／五折與負例比例重算 auROC、PR、F0.5 閾值及集成分數，禁止在測試集調閾值。
4. 重跑原模態消融後，再將骨架／RNA 家族隔離測試明列為新增分析。
5. 將候選名單與 MST 結果逐筆配對；計算重現不替代新實驗。

基線：原文 Fig. 2、原負例比例和七種消融；比較方法應用同一可用輸入與測試清單。

診斷：
- 同源／化學骨架洩漏、負例定義、token 與視窗聚合。
- 基率改變、集成／單模型差異、校準及測試集閾值洩漏。

交付：
- 逐項原值／重算值與資料切分版本表。
- 消融、冷啟動壓力測試及實驗對照清單。

計算資源：少量推論需依作者依賴及權重配置 RAM／GPU；完整 RNA 語言預訓練使用大規模序列與 GPU，不由小型 model.py 歸檔完成。
範圍：已保存 MIT model.py 與 LICENSE，未下載全部權重／資料或執行模型；第三方資料授權不由程式 MIT 自動涵蓋。
預期用途：預期產出與原圖／原表對照的數值、版本和差異報告；目前只完成來源閱讀及指定小檔歸檔，未執行原始研究重現。

## 本機來源材料

材料清單：sources/global-frontier/G01-010/manifest.json
包含來源 URL、授權、SHA-256 與取得範圍；保存材料不代表完成原始結果重現。

## 閱讀次序

- [2](<https://www.life.tsinghua.edu.cn/info/1131/7335.htm>) 確認清華／北大共同通訊與第一作者關係。
- [1](<https://www.nature.com/articles/s41587-025-02942-z>) 先讀標籤、切分、模態消融，再讀結合與細胞證據。
- [3](<https://github.com/Yuhan-Fei/SMRTnet>) 核對模型與輸入規則，不執行不明依賴。
- [4](<https://github.com/Yuhan-Fei/SMRTnet/tree/main/data>) 區別處理後資料、原始 PDB 與權重的存放位置。

## 參考文獻

[1] Yuhan Fei, Pengfei Wang, Jiasheng Zhang, Xinyue Shan, Zilin Cai, Jianbo Ma, Yangming Wang, Qiangfeng Cliff Zhang. Predicting small molecule–RNA interactions without RNA tertiary structures. 2026. peer-reviewed. https://www.nature.com/articles/s41587-025-02942-z
DOI: 10.1038/s41587-025-02942-z
查核範圍：已讀公開 HTML 結果、架構／資料切分方法、作者隸屬及資料程式聲明。2026-01-07 更新是致謝增補；未逐項重算全部附錄。

[2] 清華大學生命科學學院. 生命学院张强锋和合作者开发SMRTnet：一种不依赖RNA三维结构的靶向RNA小分子药物发现的人工智能方法. 2026. official. https://www.life.tsinghua.edu.cn/info/1131/7335.htm
DOI: 未提供
查核範圍：官方共同研究報導，明列北大未來技術學院汪陽明為共同通訊；並非北大網站，北大歷史隸屬另核對原文。

[3] Yuhan Fei, Pengfei Wang, Jiasheng Zhang. SMRTnet author code and model implementation. 頁面未標年份. official. https://github.com/Yuhan-Fei/SMRTnet
DOI: 未提供
查核範圍：直接讀 README 與 MIT LICENSE，下載固定 commit 的 model.py／LICENSE；未執行程式，現行 commit 不冒稱就是發表快照。

[4] SMRTnet authors. SMRTnet processed interaction datasets. 頁面未標年份. official. https://github.com/Yuhan-Fei/SMRTnet/tree/main/data
DOI: 未提供
查核範圍：原文及作者 repo 核對處理後資料入口；原始資料另指向 Zenodo 14986116，權重指向 14715564。此次未下載全部資料，也未將 code license 視為第三方資料的統一授權。
