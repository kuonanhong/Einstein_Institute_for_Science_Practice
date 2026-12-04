# 為什麼推算 GN-z11 的系統紅移時，要先把萊曼 α 的峰位置留出來？
類別: 參考資料
來源: https://doi.org/10.1051/0004-6361/202346159
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-050
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-050/check.py
關鍵字: G09-050、牛津大學與 JADES 團隊、JADES、GN-z11、萊曼α、韋伯
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

萊曼 α 會被中性氫反覆共振散射，逃逸時的峰位會隨氣體分布而變。先用多條其他星雲線定出共同紅移，才能量出這條線相對星系的速度差。

## 研究與證據

第一作者 Bunker 列牛津大學物理系。JADES 合作團隊使用韋伯 NIRSpec 取得跨波段光譜。

JADES 從 0.8–5.3 μm 光譜得到系統紅移 10.603，萊曼 α 相對向紅端偏移約 555 km/s。這組多線結果修訂了先前地面觀測的指認。

## 小郭逐步推理

1. 不同線種應能由同一個伸長量解釋，離群線要檢查物理位移。 λᵢ,obs≈(1+zsys)λᵢ,0。

2. 局部速度小，可對相對論都卜勒因子保留一階。 Δλ/λref≈Δv/c。

3. 由作者的速度偏移換得約 26.11 Å，等效紅移增量約 0.02148。

## 可以推到哪裡

線峰位移混合源內氣體運動、共振轉移及星系際吸收，無法單憑偏移量解出中性氫比例。

## 自己算一次

若忽略 1+zsys，直接令 Δz=Δv/c，會少算多少倍？

正確的紅移差約為這個近似的 11.603 倍。

## 數值核對

由作者的速度偏移換得約 26.11 Å，等效紅移增量約 0.02148。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-050/check.py

## 來源與查閱範圍

Andrew J. Bunker, Aayush Saxena, Alex J. Cameron 等. JADES NIRSpec Spectroscopy of GN-z11: Lyman-α emission and possible enhanced nitrogen abundance in a z = 10.60 luminous galaxy (2023)。Astronomy & Astrophysics。正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。
https://doi.org/10.1051/0004-6361/202346159

Andrew J. Bunker, Aayush Saxena, Alex J. Cameron 等. JADES NIRSpec Spectroscopy of GN-z11: Lyman-α emission and possible enhanced nitrogen abundance in a z = 10.60 luminous galaxy（作者稿） (2023)。arXiv 2302.07256v2，年份採首版。查讀系統紅移、多線辨識及萊曼 α 速度偏移，與 G09-046 的早期三峰對照。
https://arxiv.org/pdf/2302.07256v2

Linhua Jiang, Nobunari Kashikawa, Shu Wang 等. Evidence for GN-z11 as a luminous galaxy at redshift 10.957 (2020)。Nature Astronomy。對讀兩篇 GN-z11 的波長、線種指認與系統紅移。
https://doi.org/10.1038/s41550-020-01275-y

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-050
