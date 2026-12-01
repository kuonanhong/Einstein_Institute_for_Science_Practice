# 全球前沿第二輯 · 博士級論文導讀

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
