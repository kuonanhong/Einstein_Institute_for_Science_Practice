# 論文報告接湖快約一成、入海快約四成，兩個百分比可直接相減來比較嗎？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-026-78654-y
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-052
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-052/check.py
關鍵字: G10-052、蘇黎世聯邦理工學院、冰川、混合效應、對數反轉
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

兩者都以陸地末端為基準。要比較入海與接湖，先在對數尺度相減再取十次方，或將兩個速度比相除。

## 研究與證據

原文作者列有 Laboratory of Hydraulics, Hydrology and Glaciology (VAW), ETH Zurich, Zurich, Switzerland。此處按共同署名歸類。

作者在控制氣候、厚度、坡度與海拔等因素後，估計接湖和入海冰川的流速較高。單位面積質量變化另用不同模型。

## 小郭逐步推理

1. 把陸地末端設為參照，分離固定差異與群組偏移。 log₁₀v=α+Xβ+u+b類別+ε。

2. 指數反轉得到條件幾何平均比。 R=10ᵇ，百分比=100(R−1)。

3. 重算得到接湖快約 10.2%、入海快約 43.9%。改以接湖為基準，入海快約 30.6%。

4. 以 19 區、183,742 筆完整觀測獨立重擬，接湖與入海相對陸地的對數係數為 0.036881、0.163310，對應快 8.86%、45.65%。原文係數為 0.042、0.158。

## 可以推到哪裡

圖 4a 的流速係數未完全重現。公開 CSV 缺少作者用於排除少於三個像素的 glacier.vel.count 與 glacier.thick.count。其他篩選後有流速的冰川為 188,569 條，原文為 181,603 條。樣本不同，尚無法將差距全部歸因於這兩欄。

## 自己算一次

能把質量變化係數 −0.162 也代入十次方嗎？

應保留原模型的水當量長度每年單位。只有對數反應變數才使用對應的指數反轉。

## 數值核對

重算得到接湖快約 10.2%、入海快約 43.9%。改以接湖為基準，入海快約 30.6%。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-052/check.py

## 來源與查閱範圍

Mallalieu J, Carrivick JL, Huss M 等. Global-scale variability of glacier velocity and mass loss across terminus environments (2026)。Nature Communications。原始研究，出版版本與正文圖表對讀。
https://doi.org/10.1038/s41467-026-78654-y

Mallalieu J, Carrivick JL, Huss M 等. Global-scale variability of glacier velocity and mass loss across terminus environments（公開全文） (2026)。PubMed Central。圖 4a 與補表 4 的流速係數，對照圖 4b 與補表 5 的質量變化單位。兩個結果變數的尺度不同。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13694695/

W. W. Immerzeel, A. F. Lutz, M. Andrade 等. Importance and vulnerability of the world’s water towers (2019)。Nature。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1038/s41586-019-1822-y

J. Mallalieu 等. 全球冰川末端、動力與氣候資料，RGI 6.0 (2026)。研究材料。已下載 Zenodo 定版，核對檔案 MD5 並查閱內容。
https://doi.org/10.5281/zenodo.22712528

J. Mallalieu 等. Mallalieu 等的原始 R 分析 v1.0.1 (2026)。研究材料。已下載 Zenodo 定版，核對檔案 MD5 並查閱內容。
https://doi.org/10.5281/zenodo.22738485

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-052
