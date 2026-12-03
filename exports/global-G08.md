# 全球前沿第八輯 · 博士級論文導讀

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
