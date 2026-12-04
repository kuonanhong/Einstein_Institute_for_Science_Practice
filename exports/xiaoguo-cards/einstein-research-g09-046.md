# 早期的三條候選線可以給出很小的紅移誤差，為何後續 JADES 仍把 GN-z11 的紅移改為 10.603？
類別: 參考資料
來源: https://doi.org/10.1038/s41550-020-01275-y
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-046
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-046/check.py
關鍵字: G09-046、北京大學、日本與美國合作團隊、GN-z11、紅移、譜線辨識、Keck
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

峰中心的誤差是在指定線種後估算的。若峰來自噪音或線種配錯，條件誤差便無法代表全部可能性。韋伯更寬波段的多線結果可直接檢查早期指認。

## 研究與證據

Jiang 等作者列北京大學科維理研究所與天文系。研究使用 Keck 的 MOSFIRE 光譜。

Jiang 等以 19,922、22,797、22,823 Å 三個峰提出 z=10.957±0.001，個別顯著度為 3.3、2.6、5.3σ。後續 Bunker 等用 JADES 得到 10.603，閱讀時採此更新的系統紅移。

## 小郭逐步推理

1. 所有靜止系譜線共享同一伸長因子。 λobs=(1+z)λ₀。

2. 將加權殘差平方和對伸長因子微分並設為零。 1+ẑ=Σ(wᵢλ₀ᵢλobs,ᵢ)/Σ(wᵢλ₀ᵢ²)。

3. 按早期紅移換回三個靜止波長，再按 JADES 紅移預測 1908.73 Å 線的位置約 22147 Å。

## 可以推到哪裡

早期峰值可用來重建當時推論。判斷每個峰的成因還需要二維光譜、天空背景與獨立曝光。

## 自己算一次

若原先採用的靜止波長增加 1%，觀測波長固定，1+z 如何改變？

新伸長因子是原值除以 1.01，約下降 0.99%。

## 數值核對

按早期紅移換回三個靜止波長，再按 JADES 紅移預測 1908.73 Å 線的位置約 22147 Å。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-046/check.py

## 來源與查閱範圍

Linhua Jiang, Nobunari Kashikawa, Shu Wang 等. Evidence for GN-z11 as a luminous galaxy at redshift 10.957 (2020)。Nature Astronomy。正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。
https://doi.org/10.1038/s41550-020-01275-y

Linhua Jiang, Nobunari Kashikawa, Shu Wang 等. Evidence for GN-z11 as a luminous galaxy at redshift 10.957（作者稿） (2020)。arXiv 2012.06936，年份採首版。讀早期文獻圖 1、候選線波長與辨識，並對讀 Bunker 等摘要和多線結果（本輯 G09-050）。
https://arxiv.org/pdf/2012.06936

Andrew J. Bunker, Aayush Saxena, Alex J. Cameron 等. JADES NIRSpec Spectroscopy of GN-z11: Lyman-α emission and possible enhanced nitrogen abundance in a z = 10.60 luminous galaxy (2023)。Astronomy & Astrophysics。對讀兩篇 GN-z11 的波長、線種指認與系統紅移。
https://doi.org/10.1051/0004-6361/202346159

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-046
