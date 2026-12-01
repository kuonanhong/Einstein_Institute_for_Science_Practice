# 全球前沿第四輯 · 博士級論文導讀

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
