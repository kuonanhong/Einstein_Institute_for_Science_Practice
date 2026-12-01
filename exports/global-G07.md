# 全球前沿第七輯 · 博士級論文導讀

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
