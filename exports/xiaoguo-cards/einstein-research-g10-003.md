# 碳奈米管量子位元的 Ramsey 相干只維持 228 奈秒，多少可以歸因於能量弛豫？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-025-62283-y
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-003
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-003/check.py
關鍵字: G10-003、巴黎理工學院聯盟（IP Paris）／École polytechnique、超導量子電路、密度矩陣、誤差傳播、碳奈米管量子位元
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

用同一閘極偏壓下量到的能量弛豫時間推算相干上限，再將兩種衰減率相減。這個差量把其他相位擾動合併成有效尺度，後續才可用偏壓依賴與回波試驗辨認電荷雜訊。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-003) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-003.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-003.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-003.vtt)

- 0:00 研究問題
- 0:28 研究證據
- 1:02 逐步推導
- 2:49 數值核對
- 3:38 證據限制
- 3:53 延伸研究
- 4:01 自我測驗
- 4:13 解答與來源

## 研究與證據

H. Riechert、S. Annabi 等列 École polytechnique、CNRS 與 IP Paris 的凝態物理實驗室。

元件 B 在閘極 −4.2376 V 的弛豫時間為 191 ± 2 ns，Ramsey 相干時間為 228 ± 12 ns。

## 小郭逐步推理

1. 從同一偏壓的兩幅時域圖取值。激發態機率衰減的時間是 191 ns，相干只受此機制限制時可達 382 ns。

2. 將量到的 228 ns 取倒數，再扣掉 382 ns 的倒數，得到額外相位衰減率。相減的是速率。

3. 把差率反轉得到約 566 ns。若包絡形狀或慢漂移改變，這個有效時間也會變，需回到原始時域資料比較。

## 公式與成立條件

1. 用雙光子譜核對能級非等距

   2f_drive=f₀₂=f₀₁+f₁₂

   圖 3a 的雙光子共振比 f₀₁ 低 71 MHz，因此 f₁₂−f₀₁ 為 −142 MHz。

   條件　弱驅動近似，忽略功率引起的頻移。

2. 從佔據衰減推相干衰減

   ρ₁₁(t)=ρ₁₁(0)e^(−t/T₁)，ρ₀₁(t)∝e^(−t/2T₁)

   振幅阻尼通道使激發態振幅按存活機率平方根縮小，非對角元因此只承受一半的速率。

   條件　二能級、低溫且弛豫近似無記憶。

3. 加入額外相位散布

   1/T₂*=1/(2T₁)+Γφ

   若兩個包絡獨立相乘且均近似指數，取對數後衰減率相加。

   條件　準靜態高斯雜訊可給非指數包絡，此時 Γφ 只具操作性意義。

4. 傳遞兩個擬合時間的誤差

   σ²_Γ≈(σ₂/T₂*²)²+[σ₁/(2T₁²)]²

   對兩時間微分，平方後乘各自變異。若同時擬合，需另加交叉共變異項。

   條件　把圖示誤差當獨立的一階標準不確定度。

5. 反演有效相位時間

   Tφ=1/Γφ，σφ≈σ_Γ/Γφ²

   同偏壓代入後約 566 ± 74 ns。光靠能量弛豫的相干上限是 382 ns，實際值更短。

   條件　當差率接近零時，反演分布會偏斜，應改報界限。

## 未解與延伸問題

- 頻率斜率接近零時，二階電荷耦合能否解釋剩餘 Ramsey 衰減？（編者延伸）
- 在相同積分時間下加入回波，會消除多少偏壓依賴？（編者延伸）

## 重算範圍

由圖 3 的同偏壓時間及雙光子頻差核算。誤差採獨立擬合與一階近似。 其餘研究流程尚待執行。

掃描閘極後作者觀察到相干時間與頻率相關，並將電荷雜訊列為限制。全掃描的弛豫和相干最大值分別約 942 和 233 ns。 兩個最佳值未必發生於同一偏壓，不能任意配對估計純退相干。

## 可以推到哪裡

若雜訊在不同次量測之間緩慢漂移，等效退相干率會隨平均時間改變。兩個最佳值未必發生於同一偏壓，不能任意配對估計純退相干。

## 自己算一次

T₂* 比 T₁ 長是否違反弛豫上限？

此模型的上限是 2T₁。228 ns 低於 382 ns，仍容許額外相位衰減。

## 數值核對

由圖 3 的同偏壓時間及雙光子頻差核算。誤差採獨立擬合與一階近似。 程式輸出 有效純退相干時間 565.6 ± 74.4 ns，非簡諧性 -142 MHz。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-003/check.py

## 來源與查閱範圍

H Riechert, S Annabi, A Peugeot, H Duprez 等. The carbon nanotube gatemon qubit (2025)。Nature Communications 原始研究。查讀期刊全文的研究設計、圖 2–4，特別是圖 3b、3d與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。
https://doi.org/10.1038/s41467-025-62283-y

H Riechert, S Annabi, A Peugeot, H Duprez 等. 作者與機構署名 · The carbon nanotube gatemon qubit (2025)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。H. Riechert、S. Annabi 等列 École polytechnique、CNRS 與 IP Paris 的凝態物理實驗室。
https://pmc.ncbi.nlm.nih.gov/articles/PMC12325722/

T. W. Larsen, K. D. Petersson, F. Kuemmeth, T. S. Jespersen 等. Semiconductor-Nanowire-Based Superconducting Qubit (2015)。Physical Review Letters · 延伸文獻。由主文參考資料第 4 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1103/PhysRevLett.115.127001

Joel I-Jan Wang, Daniel Rodan-Legrain, Landry Bretheau, Daniel L. Campbell 等. Coherent control of a hybrid superconducting circuit made with graphene-based van der Waals heterostructures (2019)。Nature Nanotechnology · 延伸文獻。由主文參考資料第 10 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1038/s41565-018-0329-2

. 碳奈米管量子位元資料與重繪程式。論文所列公開入口。依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。
https://doi.org/10.5281/zenodo.15584225

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-003
