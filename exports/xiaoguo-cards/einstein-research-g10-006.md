# 光腔把鉺離子的衰減加快 95 倍，為什麼仍要實測核自旋讀出錯誤？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-026-77060-8
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-006
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-006/check.py
關鍵字: G10-006、慕尼黑工業大學（TUM）、光腔量子電動力學、光子計數、統計決策、鉺核自旋讀出
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

壽命決定一次激發後的等待尺度。判斷核自旋要看亮態與暗態光子數分布重疊多少，還要計入製備不純、收光損失和讀出期間的翻轉。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-006) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-006.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-006.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-006.vtt)

- 0:00 研究問題
- 0:25 研究證據
- 0:55 逐步推導
- 2:40 數值核對
- 3:37 證據限制
- 3:53 延伸研究
- 4:02 自我測驗
- 4:18 解答與來源

## 研究與證據

Alexander Ulanowski、Johannes Früh 等署名 TUM 物理系與慕尼黑量子科技中心。

低溫晶體中的單個 ¹⁶⁷Er 離子與腔模耦合後，光學激發態壽命由體材料的 11.4 ms 縮至約 0.12 ms。

## 小郭逐步推理

1. 先把光子離開激發態與光子被計數分開。衰減變快，光仍可能進入其他模態。

2. 再問同一輪激發能否維持原核自旋。若中途翻轉，亮暗兩群就會混合。

3. 最後把門檻放回兩張實測直方圖。只有同時知道兩種錯誤，才知道讀出可否可靠使用。

## 公式與成立條件

1. 由存活機率求速率比

   p(t)=exp(−Γt)，Γc/Γ₀=τ₀/τc=95

   對 dp/dt=−Γp 積分，令 p=e⁻¹ 讀出 τ。兩個數字需用相同時間單位。

   條件　以單一有效指數描述激發態衰減。

2. 估算腔增加的通道

   β增=(Γc−Γ₀)/Γc=1−1/95

   把原來所有通道的速率扣除，約 98.95% 歸於新增衰減。還要乘逃逸與收集效率才能估計可用訊號。

   條件　原通道速率維持不變，增量全歸腔耦合。

3. 把暗計數換成事件數

   λ=43.9 s⁻¹ × ΣⱼΔtⱼ

   累加各次開窗時間才得到期望背景。平均一筆暗計數需累積開窗約 22.78 ms。

   條件　暗計數平穩，另有殘餘螢光時需額外建模。

4. 推導純背景誤判率

   P(K≥5∣D)=1−exp(−λ) Σᵢ₌₀⁴ λⁱ/i!

   把零至四筆的 Poisson 機率由一扣除，可作為純儀器背景基準。若尾端過厚，可改用含自旋跳轉的隱藏狀態模型。

   條件　只在暗態沒有其他光源且計數獨立時成立。

5. 由兩張直方圖選門檻

   F(h)=min{P(K≥h∣B),P(K<h∣D)}

   門檻升高會減少假亮，卻增加漏亮。依正文較小成功率的定義，逐一比較整數 h 並於留出序列驗證。

   條件　兩類標記依製備程序指定，保留製備失誤對整體結果的影響。

## 未解與延伸問題

- 在固定總量測時間下，依即時計數提早停止可否提高較差類別的成功率？（編者延伸）
- 若腔共振漂移與翻轉同時存在，加入獨立共振紀錄能否分離兩種誤差？（編者延伸）

## 重算範圍

以公開壽命及暗計數率換算速率比、條件式新增占比與一筆背景的平均開窗時間。未重擬讀出保真度。 其餘研究流程尚待執行。

每序列用 110 個激發脈衝，至少 5 筆計數判為亮態。作者報告讀出保真度約 91±2%，另用動態解耦使核自旋相干超過 0.2 s。 製備誤差未扣除。比較圖說與正文時須分列兩態成功率、平均值和較小值。

## 可以推到哪裡

總衰減率比無法單獨決定偵測器收到多少保自旋光子。製備誤差未扣除。比較圖說與正文時須分列兩態成功率、平均值和較小值。

## 自己算一次

為何不能直接用 110 乘 0.12 ms 當成背景積分時間？

壽命是隨機衰減的時間常數。背景只在實際開窗時累積，每次窗寬須由時序設定取得。

## 數值核對

以公開壽命及暗計數率換算速率比、條件式新增占比與一筆背景的平均開窗時間。未重擬讀出保真度。 程式輸出 總衰減率比 95.0，假設其餘通道不變時新增占比 98.95%，平均一筆暗計數需開窗 22.78 ms。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-006/check.py

## 來源與查閱範圍

Alexander Ulanowski, Johannes Früh, Fabian Salamon, Adrian Holzäpfel 等. Cavity-enhanced optical readout and control of nuclear spin qubits (2026)。Nature Communications 原始研究。查讀期刊全文的研究設計、圖 2–4 的壽命、計數分布及核自旋操控與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。
https://doi.org/10.1038/s41467-026-77060-8

Alexander Ulanowski, Johannes Früh, Fabian Salamon, Adrian Holzäpfel 等. 作者與機構署名 · Cavity-enhanced optical readout and control of nuclear spin qubits (2026)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Alexander Ulanowski、Johannes Früh 等署名 TUM 物理系與慕尼黑量子科技中心。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13526025/

C. M. Knaut, A. Suleymanzade, Y.-C. Wei, D. R. Assumpcao 等. Entanglement of nanophotonic quantum memory nodes in a telecom network (2024)。Nature · 延伸文獻。由主文參考資料第 4 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1038/s41586-024-07252-z

Marianne Le Dantec, Miloš Rančić, Sen Lin, Eric Billaud 等. Twenty-three–millisecond electron spin coherence of erbium ions in a natural-abundance crystal (2021)。Science Advances · 延伸文獻。由主文參考資料第 42 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1126/sciadv.abj9786

. mediaTUM 鉺核自旋量測資料。論文所列公開入口。依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。
https://doi.org/10.14459/2026mp1851784

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-006
