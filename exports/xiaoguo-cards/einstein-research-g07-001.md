# 看見和原文相同的三日週期，便能相信算出的行星質量嗎？
類別: 參考資料
來源: https://doi.org/10.1051/0004-6361/202451311
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G07-001
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G07-001/check_barnard.py
關鍵字: G07-001、日內瓦大學與 ESPRESSO 研究團隊、巴納德星、ESPRESSO、徑向速度、系外行星、恆星活動
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

週期影響相位能否在多年觀測中對齊，最低質量則近似正比於速度半振幅。巴納德星的資料讓這兩個檢驗得到不同結果。

## 研究與證據

研究由加那利群島天體物理研究所 J. I. González Hernández 領銜。共同作者 F. Pepe、C. Lovis 和 X. Dumusque 的署名單位為日內瓦大學天文系日內瓦天文臺。

原作者單行星模型給 P=3.1533±0.0006 日，K=0.55±0.07 m/s，最低質量 0.37±0.05 M⊕。2025 年 MAROON-X 資料獨立確認 b、c、d，與 ESPRESSO 合用確認第四顆行星。

## 小郭逐步推理

1. 同一台儀器取相鄰速度差，能消去常數零點並抑制慢變活動。40 對差分給 3.15298 日，距原文週期僅 0.00032 日。

2. 差分所得振幅 0.72626 m/s，高於作者活動模型的 0.55 m/s。短期活動與其他短週期行星仍會進入配對殘差。

3. 代入作者振幅與主星質量 0.162 M☉，圓軌道解為 0.37481 個地球質量。因未知傾角，測量給出 mₚ sin i。

## 可以推到哪裡

窄窗檢查適合回答已知訊號在此方法下是否保留。擴展為未知行星搜尋時，取樣窗、相關雜訊、試探週期數及多行星模型均須重新評估。

## 自己算一次

若 P、e、M★ 均固定，錯用 0.72626 代替 0.55 m/s，最低質量約高估多少？

比值 0.72626/0.55 約為 1.32，最低質量約高估 32%，由約 0.375 增至 0.495 個地球質量。

## 數值核對

從 149 筆速度重算局部週期 3.15298 日，從原文振幅重算 0.37481 個地球質量。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G07-001/check_barnard.py

## 來源與查閱範圍

J. I. González Hernández, A. Suárez Mascareño, A. M. Silva, ESPRESSO 研究團隊. A sub-Earth-mass planet orbiting Barnard’s star (2024)。Astronomy & Astrophysics 690, A79。查對主星質量、單行星軌道解、活動模型與作者署名。
https://doi.org/10.1051/0004-6361/202451311

J. I. González Hernández 等, CDS/VizieR. Barnard’s star radial velocity curves: ESPRESSO template-matching velocities and FWHM (2025)。CDS/VizieR J/A+A/690/A79，table5，2025 年編目。下載 149 筆，核對 BJD、RV、e_RV、Subset、FWHM 及計量單位。
https://doi.org/10.26093/cds/vizier.36900079

Ritvik Basant, Rafael Luque, Jacob L. Bean 等. Four Sub-Earth Planets Orbiting Barnard’s Star from MAROON-X and ESPRESSO (2025)。The Astrophysical Journal Letters 982, L1；連至作者全文。核對 MAROON-X 的 112 筆獨立速度，以及 b、c、d 與第四顆行星所需的不同資料組合。
https://arxiv.org/abs/2503.08095

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G07-001
