# 全球前沿第三輯 · 博士級論文導讀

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
