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

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-036) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-036.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-036.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-036.vtt)

- 0:00 研究問題
- 0:21 研究證據
- 0:36 逐步推導
- 2:16 數值核對
- 2:44 證據限制
- 2:50 延伸研究
- 2:58 自我測驗
- 3:12 解答與來源

## 研究與證據

大阪大學理學研究科宮本愛子、川室太希等比較圓規座星系的空間分區光譜。

表 2 在 2000 年 3 月與 6 月給出東區線通量中心值 0.75、0.38，西區均約 0.85，單位 10⁻¹³ erg cm⁻² s⁻¹。

## 小郭逐步推理

1. 先分線與連續譜

2. 比較空間區域

3. 有延遲才能反解回聲面

## 公式與成立條件

1. 區分線與背景

   EW≈F_line/f_cont(E₀)

   窄線面積除局部連續譜密度得到能量寬度。

   條件　連續譜在窄線附近平緩

2. 消去共同尺度

   D=(F_E₂/F_E₁)/(F_W₂/F_W₁)

   同一歷元共用的乘性校正相消，但加性核光污染仍在。

   條件　各分母為正

3. 推導路程差

   Δℓ=√(R²+z²)+(D₀−z)−D₀

   源至雲再至地球，扣掉直達路程 D₀。

   條件　D₀ 遠大於雲尺度

4. 反解回聲面

   z=[R²−(cτ)²]/(2cτ)

   指定延遲後才得到拋物面上的深度。兩次觀測的時間差不自動等於 τ。

   條件　τ 正且能辨認同一次照明

5. 擴展至雲群

   Fᵣ(t)=∫Ψᵣ(τ)L(t−τ)dτ+Bᵣ(t)

   延遲核吸收雲厚度與螢光效率。需共同約束光源史與污染。

   條件　近線性響應

## 未解與延伸問題

- 在同時估計核源點擴散翼與各區背景後，哪些分區仍排斥恆定線通量？（編者延伸）
- 若加入獨立分子氣體速度先驗，哪些前後位置分支可以排除？（編者延伸）

## 重算範圍

已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。

西區兩期等值寬度中心值從 2.4 到 1.3 keV，說明線通量與相對連續譜強度有別。 等值寬度與通量的估計相關。作者以更多歷元討論可能回聲。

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

大阪大學. 超巨大ブラックホール周辺のX線エコーで 銀河中心の構造を解明 - ResOU (2026)。校方研究說明。大阪大學理學研究科宮本愛子、川室太希等比較圓規座星系的空間分區光譜。
https://resou.osaka-u.ac.jp/ja/research/2026/20260302_1

Aiko Miyamoto, Taiki Kawamuro, Hirokazu Odaka, Takuma Izumi 等. arXiv 2601.13660 · 圓規座星系的鐵線光回聲如何約束三維位置 (2026)。同篇作者稿。與主文同一研究，供定位公式與圖表。核對作者稿表 2 在 2000 年兩次觀測的東西區鐵線通量及等值寬度，對照圖 6 的長期光變。
https://arxiv.org/pdf/2601.13660

Chandra X-ray Center. Chandra Data Archive。資料入口。依原文表 1 的觀測編號取得各期事件與校正資料。
https://cxc.harvard.edu/cda/

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-036
