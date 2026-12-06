# 第四期累積六萬多個訊號後，再多一倍觀測時間能改善多少通量精度？
類別: 參考資料
來源: https://doi.org/10.1103/PhysRevD.109.092001
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-034
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-034/check.py
關鍵字: G10-034、東京大學、Super-Kamiokande、太陽微中子、系統誤差
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

固定系統誤差時，曝光加倍只讓總標準誤下降約 2.8%。校正工作與低能背景辨識會影響下一步精度。

## 研究與證據

東京大學宇宙線研究所神岡團隊參與 Super-Kamiokande 國際合作。作者單位見原文，實驗頁介紹觀測設施。

表 I 四期有效時間合計 5805 天，第四期 2970 天，門檻為 3.49 MeV。

## 小郭逐步推理

1. 核對有效天數

2. 分開誤差來源

3. 只縮小統計項

## 可以推到哪裡

實驗延長也可能改善校正，因此外推是條件預測。

## 自己算一次

為何不能用六萬五千的平方根代替擬合誤差？

訊號經背景分離與方向擬合取得，並非標籤已知的純訊號計數。

## 數值核對

核對表 I 總天數、第四期淨率及條件式曝光收益。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-034/check.py

## 來源與查閱範圍

K. Abe 等, Super-Kamiokande Collaboration. Solar neutrino measurements using the full data period of Super-Kamiokande-IV (2024)。Physical Review D 原始研究。核對作者稿摘要的訊號與通量誤差、表 I 四期有效天數和反沖電子門檻。
https://doi.org/10.1103/PhysRevD.109.092001

K. Abe 等, Super-Kamiokande Collaboration. arXiv 2312.12907 · 超級神岡的太陽微中子精度由什麼限制 (2023)。同篇作者稿。與主文同一研究，供定位公式與圖表。核對作者稿摘要的訊號與通量誤差、表 I 四期有效天數和反沖電子門檻。
https://arxiv.org/pdf/2312.12907

K. Abe 等. First Indication of Terrestrial Matter Effects on Solar Neutrino Oscillation (2014)。延伸論文。閱讀日夜比較如何消去部分共同通量尺度。
https://doi.org/10.1103/PhysRevLett.112.091805

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-034
