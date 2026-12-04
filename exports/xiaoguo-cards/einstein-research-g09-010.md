# 附近亮星造成一毫角秒的位置偏差，真的足以改變黑洞秤重嗎？
類別: 參考資料
來源: https://doi.org/10.3847/1538-4357/aced4a
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-010
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-010/check.py
關鍵字: G09-010、加州大學柏克萊分校天文系、重力微透鏡、天體測量、黑洞、OGLE-2011-BLG-0462、視差
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

OB110462 的最大光心位移約 1.69 毫角秒，一毫角秒已和訊號同量級。

## 研究與證據

作者稿首頁列 Casey Y. Lam、Jessica R. Lu 均屬柏克萊天文系。另列 Sahu 團隊的後續獨立分析供比較。

Lam 與 Lu 重分析得約 6.0 個太陽質量，68% 區間約 5.0 至 7.2。相隔約 0.4 角秒的亮星能使退亮期位置估計改變約 1 mas。

## 小郭逐步推理

1. 光變時長混合了速度與角尺度。

2. 哈伯測位約束角半徑，年度視差讓質量可解。

3. 把 2023 年表列中位數代入得約 5.88 個太陽質量，聯合分析約為 6.0。

## 可以推到哪裡

質量區間需保留兩參數的相依性和鄰星校正誤差。

## 自己算一次

固定角半徑，若視差振幅被高估兩成，質量會偏向哪裡？

估計值除以 1.2，約低估 16.7%。

## 數值核對

從 4.79 mas 與 0.10 重得最大光心偏移 1.69 mas，代入質量約 5.88 個太陽質量。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-010/check.py

## 來源與查閱範圍

Casey Y. Lam, Jessica R. Lu. A Reanalysis of the Isolated Black Hole Candidate OGLE-2011-BLG-0462/MOA-2011-BLG-191 (2023)。The Astrophysical Journal 955, 116。核對重分析的質量與亮鄰星問題。
https://doi.org/10.3847/1538-4357/aced4a

Casey Y. Lam, Jessica R. Lu. A re-analysis of the isolated black hole candidate OGLE-2011-BLG-0462/MOA-2011-BLG-191 (2023)。作者全文。查讀參數表的 θE、πE、最大光心偏移與圖十二的位置偏差。
https://arxiv.org/pdf/2308.03302

Kailash C. Sahu 等. OGLE-2011-BLG-0462: An Isolated Stellar-Mass Black Hole Confirmed Using New HST Astrometry and Updated Photometry (2025)。後續獨立作者稿。核對更新質量與逐幅鄰星扣除的重要性。
https://arxiv.org/abs/2503.07820

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-010
