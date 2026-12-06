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

## 研究與證據

東京大學理學系研究科的 Kawai 等研究隼鳥二號帶回的龍宮樣本。

表 1 給出的 Na、K、Mg、Ca 當量分率為 0.64、0.04、0.07、0.25，容量為 414 meq/kg。

## 小郭逐步推理

1. 當量先乘容量

2. 再除價數

3. 最後用交換平衡連回流體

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

Takahiro Kawai, Keisuke Fukushi, Tomohiro Ohno, Hiroki Suga 等. 開放全文 · 從龍宮黏土的交換電荷反推母體流體 (2026)。同篇公開版本。與主文同一研究，供定位公式與圖表。核對表 1 層間當量比、交換容量與多元素形態限制。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13675196/

T. Nakamura 等. Formation and evolution of carbonaceous asteroid Ryugu: Direct evidence from returned samples (2022)。延伸論文。對照龍宮母體水岩反應的礦物背景，年份採線上版。
https://doi.org/10.1126/science.abn8671

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-029
