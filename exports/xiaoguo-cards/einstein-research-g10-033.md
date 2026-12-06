# 深一層反而顯得較年輕，如何先排除單純量測誤差？
類別: 參考資料
來源: https://doi.org/10.1017/RDC.2026.10255
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-033
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-033/check.py
關鍵字: G10-033、東京大學、放射性碳、熊野灘、事件層、Marine20
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

最上方八片中，3.0 到 4.0 cm 這一對表觀倒置約 383 碳年，遠大於單純分析誤差，值得再查碳來源。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-033) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-033.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-033.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-033.vtt)

- 0:00 研究問題
- 0:21 研究證據
- 0:36 逐步推導
- 2:14 數值核對
- 2:34 證據限制
- 2:40 延伸研究
- 2:49 自我測驗
- 3:01 解答與來源

## 研究與證據

東京大學團隊在熊野灘岩芯進行高密度放射性碳定年。

表 1 在 3.0 至 4.0 cm 的兩片 F 值從 0.8087 升至 0.8482。

## 小郭逐步推理

1. 用分率比消共同常數

2. 傳播兩片量測誤差

3. 另用儲庫校正檢驗沉積解釋

## 公式與成立條件

1. 定義表觀時鐘

   F=exp(−t/8033)

   使用傳統放射性碳年慣例，與真實曆年校正分開。

   條件　已標準化分率

2. 消去共同基準

   Δt=−8033 ln(F₂/F₁)

   兩點相減可消去共同乘法因子。

   條件　2 在較深處，兩者皆正

3. 線性化誤差

   σΔ=8033 √[(σ₁/F₁)²+(σ₂/F₂)²]

   對數導數為倒數。共享校正誤差時另有交叉項。

   條件　獨立近高斯小誤差

4. 尋找異常

   z=Δt/σΔ

   負值較大時優先回查。相鄰差共用樣本，不能當成獨立檢定。

   條件　只作候選排序

5. 加入混合機制

   F_mix=(1−p)F_new+pF_old

   按碳量加權後才取對數，年齡直接平均一般會偏老。

   條件　兩端元且 p 為舊碳比例

## 未解與延伸問題

- 若地方儲庫偏移隨水團變動，最大的相鄰倒置需要多大偏移才能消除？（編者延伸）
- 把年代跳變與粒徑及元素剖面盲比，哪些界面在不同岩芯仍能對齊？（編者延伸）

## 重算範圍

已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。

研究用連續定年辨認肉眼難見的事件層。 碳年差不等於校正曆年差，更不能直接當成事件間隔。

## 可以推到哪裡

倒置沒有唯一事件成因，舊碳混合也能產生相同現象。

## 自己算一次

為何不能直接平均兩種碳的年齡？

混合守恆的是碳原子與其同位素比例，對數轉換和平均不可交換。

## 數值核對

逐對計算表 1 頂部八片的傳統碳年差與分析誤差。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-033/check.py

## 來源與查閱範圍

Akiko Omura, Yusuke Yokoyama, Shoko Hirabayashi, Yosuke Miyairi 等. Sequential high-density radiocarbon dating to detect invisible event layers in marine sediments (2026)。Radiocarbon 原始研究。逐列核對表 1 最上方八段 F¹⁴C、誤差及校正年代欄。
https://doi.org/10.1017/RDC.2026.10255

東京大學. Underwater record of “hidden” disasters discovered | The University of Tokyo (2026)。校方研究說明。東京大學團隊在熊野灘岩芯進行高密度放射性碳定年。
https://www.u-tokyo.ac.jp/focus/en/press/z0508_00482.html

Akiko Omura, Yusuke Yokoyama, Shoko Hirabayashi, Yosuke Miyairi 等. 開放全文 · 岩芯的年代倒置如何揭露看不見的搬運層 (2026)。同篇公開版本。與主文同一研究，供定位公式與圖表。逐列核對表 1 最上方八段 F¹⁴C、誤差及校正年代欄。
https://www.cambridge.org/core/services/aop-cambridge-core/content/view/E11AED48E35794E40D7297F81730DE21/S0033822226102550a.pdf/sequential_highdensity_radiocarbon_dating_to_detect_invisible_event_layers_in_marine_sediments.pdf

T. J. Heaton 等. Marine20—The Marine Radiocarbon Age Calibration Curve (0–55,000 cal BP) (2020)。延伸論文。區分海洋校正曲線、地方儲庫偏移與原始活度。
https://doi.org/10.1017/RDC.2020.68

M. Stuiver、H. A. Polach. Discussion: Reporting of ¹⁴C Data (1977)。方法原文。傳統碳年及活度報告慣例，供對照 8033 年係數。
https://doi.org/10.1017/S0033822200003672

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-033
