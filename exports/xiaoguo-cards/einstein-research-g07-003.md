# 「全球冰川流失加快 36%」的分母究竟是什麼？怎樣用觀測帳本驗算？
類別: 參考資料
來源: https://doi.org/10.1038/s41586-024-08545-z
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G07-003
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G07-003/glacier_budget.py
關鍵字: G07-003、蘇黎世大學與 GlaMBIE 國際研究團隊、冰川質量平衡、海平面、水當量、衛星測高、重力衛星
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

分母是 2000–2011 年平均每年的流失量 230.72 Gt。2012–2023 年平均為 314.48 Gt，多出約 83.76 Gt/年，相當於前期速率的 36.30%。

## 研究與證據

設於蘇黎世大學的世界冰川監測服務（WGMS）統籌本研究。該校地理系 Michael Zemp 主導研究，Inés Dussaillant、Samuel U. Nussbaumer 等參與資料整合，全球觀測由多國團隊提供。

從 24 個已整合年值重算，總改變為 −6542.4706 Gt，年均 −272.6029 Gt。總量換算 18.0482 mm，與論文表 1 的 18.05 mm 一致。

## 小郭逐步推理

1. 冰樁反覆量同一地點，適合捕捉好年壞年的波動。廣域地形差分可約束整區多年趨勢。先區分兩者的代表尺度，再把質量估計放在相同的時間與空間邊界。

2. 逐年對齊後把 24 筆全球公曆年資料相加，得冰川少了 6542.47 Gt。分成前後兩半比較的是每年流失的快慢；若要知道存冰百分比，還要另找初始庫存。

3. 把總流失量除以每毫米海平面的 362.5 Gt，得到 18.05 mm。這是全球累積水量的另一種單位，一個沿岸站點的潮位還包含當地的海洋與地殼運動。

## 可以推到哪裡

適用於本文定義的全球冰川與 2000–2023 年。兩大冰蓋本體另有觀測序列；前後期均值也無法決定未來每年的流失率。

## 自己算一次

若早期年均損失是 100 Gt，晚期是 140 Gt，且兩期各十二年，速率增幅和這 24 年的累積損失各是多少？

速率增幅為 (140−100)/100 = 40%。累積流失量為 12×100 + 12×140 = 2880 Gt。得到存冰的減少百分比，還需要初始冰量。

## 數值核對

24 個年值重現年均 −273 Gt、速率增加 36%、海平面 18.05 mm 與主文累積誤差 387 Gt。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G07-003/glacier_budget.py

## 來源與查閱範圍

The GlaMBIE Team. Community estimate of global glacier mass changes from 2000 to 2023 (2025)。Nature 原始研究，639 卷 382–388 頁。核對 233 份估計、19 區、兩期損失率、表 1 的全球海平面量及方法。
https://doi.org/10.1038/s41586-024-08545-z

The GlaMBIE Team, World Glacier Monitoring Service. Glacier Mass Balance Intercomparison Exercise (GlaMBIE) Dataset 1.0.0 (2024)。WGMS 版本化輸入與整合結果。下載 2024-07-16 版本，讀取全球公曆年資料、欄位及附引用的開放存取條款。
https://wgms.ch/data_glambie/

Livia Jakob, Sophie Dubber, Tristan Goss, Alex Horton, Inés Dussaillant, Samuel Nussbaumer, Noel Gourmelen, Michael Zemp. Glacier Mass Balance Intercomparison Exercise (GlaMBIE) code v1.0.118 (2024)。團隊封存的整合軟體版本。核對論文引用的程式版本、程式庫及作者所屬單位。
https://zenodo.org/records/14186227

University of Zurich. Melting Glaciers Increase Loss of Freshwater Resources and Rise Global Sea Levels (2025)。蘇黎世大學研究團隊說明。核對 WGMS 統籌、Michael Zemp 領導及兩個十二年期的定義。
https://news.uzh.ch/en/articles/media/2025/Glacier-loss.html

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G07-003
