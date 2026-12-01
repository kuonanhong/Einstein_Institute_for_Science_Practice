# 四十個獨立檢定都放進 5% 的 BH 程序，為什麼錯誤發現率會達 5.83%？
類別: 參考資料
來源: https://doi.org/10.1093/jrsssb/qkag116
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G06-007
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G06-007/check_compound_bh.py
關鍵字: G06-007、芝加哥大學與劍橋大學統計實驗室、錯誤發現率、複合 p 值、BH 程序、多重檢定、FDR
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

這批複合 p 值只保證真虛無的小值個數在整組平均受控，容許某一個真虛無每次都得到很小的 p 值。即使其他檢定與它獨立，BH 的隨機門檻仍會將它納入。

## 研究與證據

芝加哥大學統計系 Rina Foygel Barber 與劍橋大學統計實驗室 Richard J. Samworth 共同提出並證明有限樣本界，並以 Upworthy 標題實驗說明檢定力的差異。

在命題二的獨立構造中，名目 α=0.05 時，精確錯誤發現率為 7/120，即 5.8333%，為名目的 7/6 倍。

## 小郭逐步推理

1. 先問 p 值如何校準。如果 40 個檢定只保證每個門檻 t 下的真虛無小值期望總數不超過 40t，那麼在 t=1/40 時，一個固定報出 1/40 的真虛無就可用掉全部額度。

2. 作者設計兩個等機率結果。當另外一個真虛無也取得小值，BH 拒絕 30 項、錯 2 項。它取大值時，BH 只拒絕 20 項、錯 1 項。

3. 錯誤發現率是每次錯誤比例的期望。平均 2/30 與 1/20 得到 7/120，約 5.83%。相同的獨立性配合逐項有效的 p 值時，傳統 BH 保證仍然成立。

## 可以推到哪裡

5.83% 來自可明確枚舉的獨立反例。在任一特定資料集上，單憑名目水準與發現數無法知道有多少項為假發現。

## 自己算一次

把兩次的錯誤個數相加，再除以兩次發現數的總和，會得到什麼？為何與論文不同？

3/50=6%。它按每次發現數加權；論文的 FDR 按兩個狀態各 1/2 的發生機率加權，所以是 7/120。

## 數值核對

Python 有理數枚舉重得 7α/6。名目 5% 時為 7/120；另在全域虛無構造重得 81/1600。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G06-007/check_compound_bh.py

## 來源與查閱範圍

Rina Foygel Barber, Richard J. Samworth. False discovery rate control with compound p-values (2026)。Journal of the Royal Statistical Society Series B，已刊。查讀定理一、命題二、全域虛無情形、第 4 節表一與第 5.2 節。
https://doi.org/10.1093/jrsssb/qkag116

Rina Foygel Barber, Richard J. Samworth. False discovery rate control with compound p-values (2026)。arXiv v2 作者稿，含附錄。核對附錄 B.1、B.2 的離散分布、獨立性、兩種門檻以及錯誤發現率。
https://arxiv.org/html/2507.21465v2

Rina Foygel Barber, Richard J. Samworth. FDR_compound — Upworthy_data_BH.ipynb (2026)。作者公開實驗筆記本。查閱按文章與標題去重、篩選含數字與無數字標題、置換及 BH 統計量等程式。此次實作另寫程式重算數學反例。
https://github.com/rinafb/FDR_compound/blob/9608bcfbfdf20e61d53def8f989bdf1fb2e81fdf/Upworthy_data_BH.ipynb

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G06-007
