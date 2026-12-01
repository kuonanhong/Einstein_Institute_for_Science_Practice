# 全球前沿第六輯 · 博士級論文導讀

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
