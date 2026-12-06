# 三條譜線重合為何不足以認定三階例外點？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-025-62573-5
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-046
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-046/check.py
關鍵字: G10-046、清華大學（北京）、三階例外點、非厄米、層析
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

重根只決定代數重數。還要檢查本徵空間維數、廣義本徵向量鏈，並分清條件演化和含量子跳躍的生成元。

## 研究與證據

原文作者列有 Center for Quantum Information, Institute for Interdisciplinary Information Sciences, Tsinghua University, Beijing, PR China。此處按共同署名歸類。

受耗散的囚禁離子實驗把吸收光譜、本徵態層析與淬火動力學並列，分別探查有效哈密頓量及 Liouvillian 的退化。 在文中定義的耦合與耗散比 Ω/γ=1 處，有效三能階的三個本徵態合併。作者另用密度矩陣演化辨識內禀 Liouvillian 例外點，單看有效哈密頓量會漏掉這種情況。

## 小郭逐步推理

1. 在文中定義的耦合與耗散比 Ω/γ=1 處，有效三能階的三個本徵態合併。作者另用密度矩陣演化辨識內禀 Liouvillian 例外點，單看有效哈密頓量會漏掉這種情況。

2. 其餘元素置零，保留最短的三級鏈。 H=λ₀I+N，N₁₂=N₂₃=1。

3. 冪級數截斷，二次項記錄第三級鏈。 exp(−iNt)=I−itN−t²N²/2。

4. 擾動放大千倍，標準形的譜半徑放大十倍。沿連續分支三圈才復原。

## 可以推到哪裡

下列 Jordan 塊示範一般擾動方向。特定對稱路徑可能出現不同冪次，不能據此宣稱實驗量到立方根增益。

## 自己算一次

若擾動是 εI，還有立方根分裂嗎？

沒有。所有根一起平移，鏈長保持三。

## 數值核對

擾動放大千倍，標準形的譜半徑放大十倍。沿連續分支三圈才復原。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-046/check.py

## 來源與查閱範圍

Chen YY, Li K, Zhang L 等. Quantum tomography of a third-order exceptional point in a dissipative trapped ion (2025)。Nature Communications。原始研究，出版版本與正文圖表對讀。
https://doi.org/10.1038/s41467-025-62573-5

Chen YY, Li K, Zhang L 等. Quantum tomography of a third-order exceptional point in a dissipative trapped ion（公開全文） (2025)。PubMed Central。圖 1 譜、圖 2 態、圖 3 淬火。另讀文末內禀 Liouvillian 例外點的討論。
https://pmc.ncbi.nlm.nih.gov/articles/PMC12343828/

Liang Feng, Zi Jing Wong, Ren-Min Ma 等. Single-mode laser by parity-time symmetry breaking (2014)。Science。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1126/science.1258479

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-046
