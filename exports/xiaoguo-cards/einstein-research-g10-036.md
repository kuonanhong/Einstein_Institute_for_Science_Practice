# 東側鐵線變暗而西側近似不變，能否直接量出兩團氣體的前後距離？
類別: 參考資料
來源: https://doi.org/10.1093/pasj/psag002
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-036
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-036/check.py
關鍵字: G10-036、大阪大學、Chandra、光回聲、圓規座、螢光鐵線
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

兩期東西通量雙比約 0.51，只反映相對變化。若沒有可辨識的照明時刻，還不能從兩次觀測相隔幾天推定深度。

## 研究與證據

大阪大學理學研究科宮本愛子、川室太希等比較圓規座星系的空間分區光譜。

表 2 在 2000 年 3 月與 6 月給出東區線通量中心值 0.75、0.38，西區均約 0.85，單位 10⁻¹³ erg cm⁻² s⁻¹。

## 小郭逐步推理

1. 先分線與連續譜

2. 比較空間區域

3. 有延遲才能反解回聲面

## 可以推到哪裡

中心值比值沒有包含低計數時的不對稱誤差。

## 自己算一次

西區線通量相同，等值寬度為何仍會減少？

局部連續譜增強就足以造成這種變化。

## 數值核對

用表 2 前兩期中心值核算東西雙比與隱含連續譜比。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-036/check.py

## 來源與查閱範圍

Aiko Miyamoto, Taiki Kawamuro, Hirokazu Odaka, Takuma Izumi 等. Possible time-variable iron-Kα emission in the circumnuclear region of the Circinus galaxy (2026)。Publications of the Astronomical Society of Japan 原始研究。核對作者稿表 2 在 2000 年兩次觀測的東西區鐵線通量及等值寬度，對照圖 6 的長期光變。
https://doi.org/10.1093/pasj/psag002

Aiko Miyamoto, Taiki Kawamuro, Hirokazu Odaka, Takuma Izumi 等. arXiv 2601.13660 · 圓規座星系的鐵線光回聲如何約束三維位置 (2026)。同篇作者稿。與主文同一研究，供定位公式與圖表。核對作者稿表 2 在 2000 年兩次觀測的東西區鐵線通量及等值寬度，對照圖 6 的長期光變。
https://arxiv.org/pdf/2601.13660

Chandra X-ray Center. Chandra Data Archive (null)。資料入口。依原文表 1 的觀測編號取得各期事件與校正資料。
https://cxc.harvard.edu/cda/

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-036
