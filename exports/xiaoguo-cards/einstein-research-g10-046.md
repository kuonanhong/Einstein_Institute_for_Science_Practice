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

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-046) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-046.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-046.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-046.vtt)

- 0:00 研究問題
- 0:22 研究證據
- 1:08 逐步推導
- 2:30 數值核對
- 2:47 證據限制
- 2:58 延伸研究
- 3:07 自我測驗
- 3:20 解答與來源

## 研究與證據

原文作者列有 Center for Quantum Information, Institute for Interdisciplinary Information Sciences, Tsinghua University, Beijing, PR China。此處按共同署名歸類。

受耗散的囚禁離子實驗把吸收光譜、本徵態層析與淬火動力學並列，分別探查有效哈密頓量及 Liouvillian 的退化。 在文中定義的耦合與耗散比 Ω/γ=1 處，有效三能階的三個本徵態合併。作者另用密度矩陣演化辨識內禀 Liouvillian 例外點，單看有效哈密頓量會漏掉這種情況。

## 小郭逐步推理

1. 在文中定義的耦合與耗散比 Ω/γ=1 處，有效三能階的三個本徵態合併。作者另用密度矩陣演化辨識內禀 Liouvillian 例外點，單看有效哈密頓量會漏掉這種情況。

2. 其餘元素置零，保留最短的三級鏈。 H=λ₀I+N，N₁₂=N₂₃=1。

3. 冪級數截斷，二次項記錄第三級鏈。 exp(−iNt)=I−itN−t²N²/2。

4. 擾動放大千倍，標準形的譜半徑放大十倍。沿連續分支三圈才復原。

## 公式與成立條件

1. 去除共同譜值

   H=λ₀I+N，N₁₂=N₂₃=1

   其餘元素置零，保留最短的三級鏈。

   條件　已在 Jordan 基底

2. 查核鏈長

   N³=0，N²≠0，dim ker N=1

   只有第一個基向量留在核，與三重普通退化可區分。

   條件　精確退化

3. 預測時間訊號

   exp(−iNt)=I−itN−t²N²/2

   冪級數截斷，二次項記錄第三級鏈。

   條件　初態與讀出能看見 N²

4. 閉合鏈

   det[zI−N−εE₃₁]=z³−ε

   行列式新增循環置換項。

   條件　只擾動左下角

5. 追蹤分支

   zₖ=ε^(1/3) exp(2πik/3)

   繞原點一周交換分支，三周回原位。

   條件　連續跟蹤相位且避開零點

## 未解與延伸問題

- 若只能量到一個密度矩陣元素，哪些初態能把二次項與兩個相近指數區分？（編者延伸）
- 加入保持受限對稱的擾動後，特徵多項式哪一項先出現？（編者延伸）

## 重算範圍

已執行範圍限於程式中列出的數值或教學算例。

擾動放大千倍，標準形的譜半徑放大十倍。沿連續分支三圈才復原。 學院依列出的條件獨立計算。這是解析標準形的數值核對。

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

Chen YY, Li K, Zhang L 等. 清華大學（北京）｜原文署名與機構 (2025)。PubMed 作者單位。原文作者列有 Center for Quantum Information, Institute for Interdisciplinary Information Sciences, Tsinghua University, Beijing, PR China。此處按共同署名歸類。
https://pubmed.ncbi.nlm.nih.gov/40796773/

Liang Feng, Zi Jing Wong, Ren-Min Ma 等. Single-mode laser by parity-time symmetry breaking (2014)。Science。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1126/science.1258479

Hossein Hodaei, Mohammad-Ali Miri, Matthias Heinrich 等. Parity-time–symmetric microring lasers (2014)。Science。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1126/science.1258480

原論文所列研究團隊. 三階例外點量測資料。研究材料。依文章的資料或程式可用性聲明定位，未執行該外部資料包。
https://doi.org/10.6084/m9.figshare.29301071

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-046
