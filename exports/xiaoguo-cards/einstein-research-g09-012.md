# 有八十一萬個小地震機制解，為什麼仍難讀出絕對應力？
類別: 參考資料
來源: https://doi.org/10.1029/2025JB032164
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-012
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-012/check.py
關鍵字: G09-012、加州大學柏克萊分校、同濟大學與合作團隊、震源機制、應力反演、主應力、加州、斷層
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

滑移方向保留了張量的一部分資訊。把所有主應力乘相同正數，再加同一常數，預測方向不變。

## 研究與證據

期刊首頁列 Bürgmann、Taira、Allen 的柏克萊地震實驗室隸屬，第一作者 Cheng 列同濟大學。

研究取得 810,562 個高品質機制解，約佔 1981 至 2021 年已重新定位地震的 51.5%，並建立二維、三維模型。

## 小郭逐步推理

1. 先把牽引投影到斷層面。

2. 等向壓力投影後消失，整體倍數在單位化時消失。

3. 加州研究因此報告主應力方向與相對比值，還要看不同節面與網格取樣。

## 可以推到哪裡

絕對量需要額外的力學或原位量測約束。

## 自己算一次

主應力由 (9,5,1) 變成 (34,22,10)，依本文定義 R 怎麼變？

兩者都為 1/2，因為後者是前者各乘三再加七。

## 數值核對

用三種合成斷層方向驗證 Σ→3Σ+7I 保留滑移方向及 R=0.5。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-012/check.py

## 來源與查閱範圍

Yifang Cheng, Roland Bürgmann, Taka'aki Taira, Zonghu Liao, Richard M. Allen. Stress Model of California: Fault-Stress Interactions Across a Complex Plate Boundary System From Focal Mechanisms of Small Earthquakes (2026)。JGR Solid Earth 131。核對摘要機制解數、研究範圍及式三。
https://doi.org/10.1029/2025JB032164

Yifang Cheng, Roland Bürgmann, Taka'aki Taira, Zonghu Liao, Richard M. Allen. California stress model, author-hosted journal article (2026)。柏克萊作者全文。對讀第三節的節面選擇、應力比定義與網格品質條件。
https://rallen.berkeley.edu/pub/2026Cheng/ChengEtAl-CAstress-JGR-2026.pdf

Cheng, Yifang, Burgmann, Roland, Taira, Takaaki, Liao, Zonghu, Allen, Richard. Statewide California focal mechanism catalog and stress model (1981-2021) (2025)。Mendeley Data v2。依期刊資料引文固定第二版，供逐格檢查。
https://doi.org/10.17632/2np9vw5v7w.2

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-012
