# 愛因斯坦環能秤出星系中心的總質量，為什麼還需要恆星光譜才能估算暗物質？
類別: 參考資料
來源: https://doi.org/10.1051/0004-6361/202453014
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G06-001
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G06-001/check_lens.py
關鍵字: G06-001、義大利國家天文物理研究所（INAF）與 Euclid 合作團隊、Euclid、NGC 6505、愛因斯坦環、暗物質、恆星初始質量函數
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

光線對圈內所有投影質量產生的引力都有反應。在 NGC 6505，環與兩個紅移給出約 1.53×10¹¹ 個太陽質量；要估其中約 11% 的暗物質，還得約束恆星成分。

## 研究與證據

本論文由馬普天文物理研究所 C. M. O’Riordan 領銜。聯名作者 M. Castellano 隸屬 INAF 羅馬天文臺，G. Castignani 隸屬 INAF 波隆那天文物理與太空科學觀測站。發現者 B. Altieri 任職歐洲太空總署。

Euclid 合作團隊報告環半徑約 2.5 角秒，對應約 2.1 kpc。透鏡與恆星運動的聯合模型給出圈內暗物質分率 11.1%，下、上誤差分別為 3.5 與 5.4 個百分點。

## 小郭逐步推理

1. 負責偏折的是前景星系。把 2.500 角秒與兩個星系的角直徑距離合用，可求出圓化半徑 2.139 kpc 及圈內總質量。

2. 同一總質量可由較重的恆星成分和較輕的暗暈共同構成，也可反過來。作者將中心速度彌散 303±15 km/s、星族測光與暗暈模型加入，限制恆星質量。

3. 代入聯合模型給出的恆星質量約 1.36×10¹¹ 個太陽質量，餘額約占 11%。因此引用分率時，要把投影口徑和恆星運動模型一併交代。

## 可以推到哪裡

這個分率只適用於約 2.1 kpc 的中央投影口徑。星族質光比、暗暈剖面、軌道各向異性與前景星系的本動都會影響成分推斷。

## 自己算一次

假設距離全都固定，環半徑往上修正 2%，圈內總質量會增加多少？能否同時決定暗物質分率？

質量正比於角半徑平方，增加 1.02²−1=4.04%。要得到新口徑的暗物質分率，還須估算新口徑內的恆星質量。

## 數值核對

依刊載的紅移與角半徑算得 2.13904 kpc 及 1.527989×10¹¹ 個太陽質量，與原文取位值一致。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G06-001/check_lens.py

## 來源與查閱範圍

C. M. O’Riordan, L. J. Oldham, Euclid Collaboration. Euclid: A complete Einstein ring in NGC 6505 (2025)。Astronomy & Astrophysics 694, A145。核對出版紀錄與摘要的環半徑、光譜結果與中央暗物質分率。
https://doi.org/10.1051/0004-6361/202453014

C. M. O’Riordan, L. J. Oldham, Euclid Collaboration. Euclid: A complete Einstein ring in NGC 6505 (2025)。作者全文 v1，2025-02-10。查閱作者隸屬、表 2 五種透鏡模型、3.3–3.5 節與 4.2 節的距離和本動速度討論。
https://arxiv.org/html/2502.06505v1

Planck Collaboration. Planck 2015 results. XIII. Cosmological parameters (2016)。Astronomy & Astrophysics 594, A13。核對本研究採用的 H₀ 與物質密度 Ωₘ 的數值來源。
https://arxiv.org/abs/1502.01589

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G06-001
