# 全球前沿第五輯 · 博士級論文導讀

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
