# 兩次事件在兩個測網的疊加振幅都變大，就能說斷層只改變滑移量嗎？
類別: 參考資料
來源: https://doi.org/10.1029/2024JB029755
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-032
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-032/check.py
關鍵字: G10-032、東京大學、DONET、疊波、破火山口、海底壓力
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

兩網的倍率約為 1.71 與 1.56。共同倍率有小幅失配，需要誤差與完整波形才能評估分段活動。

## 研究與證據

東京大學地震研究所 Sandanbata 團隊使用 DONET 海底壓力紀錄研究北硫黃島附近海底破火山口。

圖 4 兩網峰值分別由 0.96、0.73 增至 1.64、1.14 mm 水柱。

## 小郭逐步推理

1. 先對齊波列

2. 再檢查共同倍率

3. 最後比較到時與極性

## 可以推到哪裡

只有峰值會丟失正負時序和脈衝間隔。

## 自己算一次

若兩網倍率完全一致，能唯一確定震源形狀嗎？

不能。不同空間位移也可能投影到相同的兩個峰值。

## 數值核對

以圖 4 峰值擬合單一倍率，檢查殘差正交。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-032/check.py

## 來源與查閱範圍

Osamu Sandanbata, Tatsuhiko Saito. Segmented Trapdoor Fault in Kita‐Ioto Caldera, Japan: Insights From Millimeter Tsunami Waves Captured by an Array Network of Ocean Bottom Pressure Gauges (2024)。Journal of Geophysical Research: Solid Earth 原始研究。核對圖 4 疊加峰值及兩次小事件的波形比較。
https://doi.org/10.1029/2024JB029755

Osamu Sandanbata, Tatsuhiko Saito. 開放全文 · 毫米海嘯能否用同一個震源倍率解釋 (2024)。同篇公開版本。與主文同一研究，供定位公式與圖表。核對圖 4 疊加峰值及兩次小事件的波形比較。
https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2024JB029755

O. Sandanbata、T. Saito. Quantifying Magma Overpressure Beneath a Submarine Caldera: A Mechanical Modeling Approach to Tsunamigenic Trapdoor Faulting Near Kita-Ioto Island, Japan (2024)。延伸論文。延伸閱讀破火山口形變與力學模型的聯繫。
https://doi.org/10.1029/2023JB027917

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-032
