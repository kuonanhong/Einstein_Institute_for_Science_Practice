# 為什麼把鈣的交換當量百分比直接當作離子百分比會誤讀小行星的水？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-026-78348-5
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-029
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-029/check.py
關鍵字: G10-029、東京大學、龍宮、皂石、水岩反應、化學形態
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

鈣補償四分之一電荷，占交換離子數約 15%。重建流體還要知道礦物如何選擇離子。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-029) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-029.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-029.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-029.vtt)

- 0:00 研究問題
- 0:21 研究證據
- 0:37 逐步推導
- 2:04 數值核對
- 2:26 證據限制
- 2:31 延伸研究
- 2:40 自我測驗
- 2:55 解答與來源

## 研究與證據

東京大學理學系研究科的 Kawai 等研究隼鳥二號帶回的龍宮樣本。

表 1 給出的 Na、K、Mg、Ca 當量分率為 0.64、0.04、0.07、0.25，容量為 414 meq/kg。

## 小郭逐步推理

1. 當量先乘容量

2. 再除價數

3. 最後用交換平衡連回流體

## 公式與成立條件

1. 封閉位點

   ΣXᵢ=1

   層間負電荷須由吸附陽離子補償。

   條件　略去次要離子

2. 換成當量

   Qᵢ=C Xᵢ

   鈣占四分之一，對應 103.5 meq/kg。

   條件　採表 1 容量

3. 數離子

   nᵢ=Qᵢ/zᵢ

   鈣每粒補償兩單位電荷，故僅 51.75 mmol/kg。

   條件　鎂鈣皆二價

4. 重新歸一

   xᵢ=nᵢ/Σnⱼ

   四離子合計 347.76 mmol/kg，鈣粒子分率約 14.88%。

   條件　同一乾重基準

5. 連回流體

   K=(a_CaX₂ a_Na⁺²)/(a_NaX² a_Ca²⁺)

   對 Ca²⁺+2NaX ⇌ CaX₂+2Na⁺ 寫質量作用式。只有給定相內活度與 K 才能反推流體比值。

   條件　假設交換平衡，X 在反應式中代表位點

## 未解與延伸問題

- 若以二價離子選擇係數的實測分布取代單值，允許的鈣鈉活度比擴張多少？（編者延伸）
- 讓不同粒子有不同水岩比，還能由同一套酸鹼條件解釋硫與鐵形態嗎？（編者延伸）

## 重算範圍

已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。

多元素形態與表面吸附解釋支持鹼性還原環境，鈉氯共存本身不足以推定岩鹽。 流體條件受平衡模型及保存史限制。

## 可以推到哪裡

表 1 沒有提供可唯一解出鹽度的自由水體積。

## 自己算一次

若全部換成二價離子且容量不變，總離子數如何？

降至 207 mmol/kg，總交換電荷仍為 414 meq/kg。

## 數值核對

逐項重算表 1 的層間離子庫存，並回代電荷平衡。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-029/check.py

## 來源與查閱範圍

Takahiro Kawai, Keisuke Fukushi, Tomohiro Ohno, Hiroki Suga 等. Reconstructing the aqueous environment of the Ryugu parent body through the speciation of multiple elements (2026)。Nature Communications 原始研究。核對表 1 層間當量比、交換容量與多元素形態限制。
https://doi.org/10.1038/s41467-026-78348-5

東京大學. The sodium and chlorine on Ryugu exist in an adsorbed state, not as salt. (2026)。校方研究說明。東京大學理學系研究科的 Kawai 等研究隼鳥二號帶回的龍宮樣本。
https://www.s.u-tokyo.ac.jp/en/press/11258/

Takahiro Kawai, Keisuke Fukushi, Tomohiro Ohno, Hiroki Suga 等. 開放全文 · 從龍宮黏土的交換電荷反推母體流體 (2026)。同篇公開版本。與主文同一研究，供定位公式與圖表。核對表 1 層間當量比、交換容量與多元素形態限制。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13675196/

T. Nakamura 等. Formation and evolution of carbonaceous asteroid Ryugu: Direct evidence from returned samples (2022)。延伸論文。對照龍宮母體水岩反應的礦物背景，年份採線上版。
https://doi.org/10.1126/science.abn8671

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-029
