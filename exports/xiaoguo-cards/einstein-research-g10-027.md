# 為何不能直接把兩條初始時間相除檢驗平方根律？
類別: 參考資料
來源: https://doi.org/10.1038/s41567-026-03423-z
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-027
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-027/check.py
關鍵字: G10-027、加州大學柏克萊分校、TiSe₂、激子、電荷密度波、超快光譜
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

要扣掉時間偏移，確認實際泵浦，並估背景載子的貢獻。

## 研究與證據

Zong、Lin 等的研究包含柏克萊化學系與勞倫斯柏克萊國家實驗室合作。

圖四顯示高於有序轉變仍有依泵浦強度變化的快速響應。

## 小郭逐步推理

1. 圖四擬合含約 25 fs 的常數時間，直接取比會壓低差異。

2. 忽略熱載子時，扣除偏移的時間比約為泵浦比的平方根。

3. 一般兩檔預測約 3.16，350 K 因高檔下調而變成約 2.35。

## 可以推到哪裡

簡化電漿尺度未包含完整能帶與儀器卷積。

## 自己算一次

熱載子遠多於光生載子時，比值趨近多少？

若其他參數相同，兩個分母趨同，比值接近一。

## 數值核對

已按圖四泵浦值核算兩組低背景極限比。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-027/check.py

## 來源與查閱範圍

Alfred Zong, Sheng-Chih Lin 等. Short-range excitonic correlations and enhanced excitonic susceptibility in 1T-TiSe2 (2026)。Nature Physics 期刊論文。讀短程關聯與轉變附近的響應增強。
https://doi.org/10.1038/s41567-026-03423-z

Alfred Zong, Sheng-Chih Lin 等. Short-range excitonic correlations and enhanced excitonic susceptibility in 1T-TiSe2 (2026)。期刊全文。查圖四 d、e 的時間偏移、兩種泵浦與 350 K 例外。
https://www.nature.com/articles/s41567-026-03423-z.pdf

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-027
