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

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-032) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-032.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-032.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-032.vtt)

- 0:00 研究問題
- 0:21 研究證據
- 0:38 逐步推導
- 2:14 數值核對
- 2:34 證據限制
- 2:39 延伸研究
- 2:46 自我測驗
- 3:00 解答與來源

## 研究與證據

東京大學地震研究所 Sandanbata 團隊使用 DONET 海底壓力紀錄研究北硫黃島附近海底破火山口。

圖 4 兩網峰值分別由 0.96、0.73 增至 1.64、1.14 mm 水柱。

## 小郭逐步推理

1. 先對齊波列

2. 再檢查共同倍率

3. 最後比較到時與極性

## 公式與成立條件

1. 壓力換算

   p≈ρgη

   長波近靜水，水柱高度與壓力近似線性。

   條件　波長遠大於水深

2. 移時疊波

   s(t)=Σwⱼpⱼ(t+τⱼ)/Σwⱼ

   按預測走時對齊，相干波累加，非相干誤差衰減。

   條件　時移固定且權重和非零

3. 提出可否證預測

   u₂=a u₁ ⇒ s₂=a s₁

   線性傳播和同一疊波算子保持比例，正倍率也保持峰值比。

   條件　相同站群及震源時函數形狀

4. 擬合共同倍率

   ∂ₐ∥y−ax∥²=−2xᵀ(y−ax)=0

   給出兩網等權、把首年視為固定的條件解。

   條件　x 非零

5. 檢查失配

   r=y−âx，xᵀr=0

   殘差與原向量正交，尚餘一個方向檢查形狀。兩年皆有誤差時需聯合估計。

   條件　無截距且等權

## 未解與延伸問題

- 從事件前噪音重抽樣，兩網倍率差在時移誤差下是否仍可辨？（編者延伸）
- 把破火山口力學位移場作為先驗，哪些站的到時最能區分兩段滑移？（編者延伸）

## 重算範圍

已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。

作者利用海嘯波形支持分段活門式斷層活動。 下列幅值擬合未比較空間震源，也沒有顯著性檢定。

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

東京大學. Segmented trapdoor fault in a submarine caldera revealed with milli-meter tsunami waveform record – Earthquake Research Institute, the University of Tokyo (2024)。校方研究說明。東京大學地震研究所 Sandanbata 團隊使用 DONET 海底壓力紀錄研究北硫黃島附近海底破火山口。
https://www.eri.u-tokyo.ac.jp/en/research/6579/

Osamu Sandanbata, Tatsuhiko Saito. 開放全文 · 毫米海嘯能否用同一個震源倍率解釋 (2024)。同篇公開版本。與主文同一研究，供定位公式與圖表。核對圖 4 疊加峰值及兩次小事件的波形比較。
https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2024JB029755

O. Sandanbata、T. Saito. Quantifying Magma Overpressure Beneath a Submarine Caldera: A Mechanical Modeling Approach to Tsunamigenic Trapdoor Faulting Near Kita-Ioto Island, Japan (2024)。延伸論文。延伸閱讀破火山口形變與力學模型的聯繫。
https://doi.org/10.1029/2023JB027917

National Research Institute for Earth Science and Disaster Resilience. NIED DONET (2019)。研究資料入口。原文資料聲明指向此測網。2016 年 4 月以後的壓力資料由 NIED 提供，延伸重做仍需波形及海底地形。
https://doi.org/10.17598/NIED.0008

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-032
