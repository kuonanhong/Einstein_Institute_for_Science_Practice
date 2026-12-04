# 碗形分子 TPA-TOS 的放光量子產率約 0.66，這個數字能決定單重態的輻射速率嗎？
類別: 參考資料
來源: https://doi.org/10.1039/D5QM00818B
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-039
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-039/check.py
關鍵字: G09-039、大阪大學、近紅外放光、電荷轉移、量子產率、延遲螢光、室溫磷光
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

只知道 0.66，無法唯一決定單重態輻射速率。三重態也可發光，或回到單重態才放光。每條路徑都對總產率有貢獻。

## 研究與證據

大阪大學 Yumi Yakiyama、Junyi Han 等與慶應義塾大學合作研究碗形受體 TPA-TOS 的近紅外放光。篇名、DOI 與量子產率以皇家化學學會期刊為準。

作者報告氮氣下己烷中的 TPA-TOS 在約 703 nm 放光，量子產率約 0.66。

## 小郭逐步推理

1. 0.66 表示平均每吸收一百個光子放出約六十六個。

2. 單態模型才可把總產率直接除以該態壽命。

3. 碗形分子的延遲放光使分時光譜與溫度依賴格外重要。

## 可以推到哪裡

己烷、氮氣及光譜校準都是此數值的條件。換到乙腈需重新量測。

## 自己算一次

假設每次激發直接放光機率 0.50，另有 0.40 進入三重態，其中 0.40 放光且沒有回跳，總產率是多少？

0.50+0.40×0.40=0.66。同一總值能容納不同放光分配。

## 數值核對

用相同產率的兩個教學模型檢查速率可辨識性

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-039/check.py

## 來源與查閱範圍

Yumi Yakiyama, Junyi Han, Hayato Sakai, Taku Hasobe, Youhei Takeda, Ryohei Kishi, Kei Ohkubo, Hidehiro Sakurai. High quantum yield NIR emission via charge transfer states in buckybowl-TPA based D–A systems (2026)。Materials Chemistry Frontiers 原始研究。讀取 RSC 期刊摘要及溶劑光譜、時間解析討論段落。校方英文稿末尾的 DOI 指向其他出版品，本文依期刊頁修正。
https://doi.org/10.1039/D5QM00818B

Yumi Yakiyama, Junyi Han, Hayato Sakai, Taku Hasobe, Youhei Takeda, Ryohei Kishi, Kei Ohkubo, Hidehiro Sakurai. High quantum yield NIR emission via charge transfer states in buckybowl-TPA based D–A systems (2026)。同篇公開版本。核對己烷、氮氣及 703 nm 放光條件，對照乙腈中的快速衰減與補充光譜。
https://pubs.rsc.org/en/content/articlehtml/2026/qm/d5qm00818b

IUPAC. Quantum yield (null)。方法或常數。核對光化學量子產率的分母為吸收的光子數。
https://doi.org/10.1351/goldbook.Q04991

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-039
