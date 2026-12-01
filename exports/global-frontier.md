# 全球前沿論文導讀合輯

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
