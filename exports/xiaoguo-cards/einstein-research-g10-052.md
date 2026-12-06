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

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-052) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-052.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-052.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-052.vtt)

- 0:00 研究問題
- 0:23 研究證據
- 1:12 逐步推導
- 3:13 數值核對
- 4:13 證據限制
- 4:42 延伸研究
- 4:50 自我測驗
- 5:04 解答與來源

## 研究與證據

原文作者列有 Laboratory of Hydraulics, Hydrology and Glaciology (VAW), ETH Zurich, Zurich, Switzerland。此處按共同署名歸類。

作者在控制氣候、厚度、坡度與海拔等因素後，估計接湖和入海冰川的流速較高。單位面積質量變化另用不同模型。

## 小郭逐步推理

1. 把陸地末端設為參照，分離固定差異與群組偏移。 log₁₀v=α+Xβ+u+b類別+ε。

2. 指數反轉得到條件幾何平均比。 R=10ᵇ，百分比=100(R−1)。

3. 重算得到接湖快約 10.2%、入海快約 43.9%。改以接湖為基準，入海快約 30.6%。

4. 以 19 區、183,742 筆完整觀測獨立重擬，接湖與入海相對陸地的對數係數為 0.036881、0.163310，對應快 8.86%、45.65%。原文係數為 0.042、0.158。

## 公式與成立條件

1. 建立條件比較

   log₁₀v=α+Xβ+u+b類別+ε

   把陸地末端設為參照，分離固定差異與群組偏移。

   條件　簡寫模型，殘差條件均值為零

2. 相減消去背景

   ΔE[log₁₀v]=b類別

   比較相同控制條件與隨機效應下的預測。

   條件　對比點有資料支持

3. 回到倍率

   R=10ᵇ，百分比=100(R−1)

   指數反轉得到條件幾何平均比。

   條件　底數是十

4. 改換參照

   R海對湖=10^(b海−b湖)

   對數對比的差對應原尺度的商。

   條件　取自同一模型

5. 計算對比誤差

   Var(b海−b湖)=V海+V湖−2Cov(海,湖)

   共享陸地參照使兩估計相關，僅憑兩個點估計不能建立區間。

   條件　V 指估計量變異數

6. 按區域消去隨機截距

   V_g/σ²=I+r11ᵀ，r=τ²/σ²

   同區觀測共享變異數 τ²。區塊逆矩陣為 I−r11ᵀ/(1+n_g r)，只需每區的欄總和與交叉乘積。

   條件　各區截距獨立，區內條件殘差等變異。

7. 對變異數比做一維搜尋

   Q(r)=Σ log(1+n_g r)+log det(XᵀW X)+(n−p)log[RSS_W/(n−p)]

   W 是去除 σ² 後的逆協方差。固定 r 先解加權最小平方法，再最小化省略常數的負二倍限制對數概似。

   條件　設計矩陣 X 滿秩，有 p 欄。區域截距和殘差採高斯模型。

## 未解與延伸問題

- 同一冰川由陸地轉接湖前後的速度變化，與跨冰川條件差異是否一致？（編者延伸）
- 若按地區留一驗證及按面積加權，海對湖的排序是否穩定？（編者延伸）

## 重算範圍

圖 4a 的流速係數未完全重現。公開 CSV 缺少作者用於排除少於三個像素的 glacier.vel.count 與 glacier.thick.count。其他篩選後有流速的冰川為 188,569 條，原文為 181,603 條。樣本不同，尚無法將差距全部歸因於這兩欄。

重算得到接湖快約 10.2%、入海快約 43.9%。改以接湖為基準，入海快約 30.6%。 此處直接換算原文取整係數。下列另列從公開資料重擬的結果。

圖 1 的 216,502 條冰川中，陸地、接湖、入海、冰架末端各有 209,563、3,548、3,222、169 條。四組數量和面積占比均符合正文精度。非陸地末端只佔約 3.2% 的條數，合計約佔 53.8% 面積。 以各組淨質量變化除以全球總和，入海和冰架分別是 22.7477% 與 3.8467%。直接取一位小數為 22.7%、3.8%。依作者程式先算到兩位，再以一般四捨五入取一位，得到正文 22.8%、3.9%。這能解釋差異，無法證實最後排版時的取整操作。

以 19 區、183,742 筆完整觀測獨立重擬，接湖與入海相對陸地的對數係數為 0.036881、0.163310，對應快 8.86%、45.65%。原文係數為 0.042、0.158。 圖 4a 的流速係數未完全重現。公開 CSV 缺少作者用於排除少於三個像素的 glacier.vel.count 與 glacier.thick.count。其他篩選後有流速的冰川為 188,569 條，原文為 181,603 條。樣本不同，尚無法將差距全部歸因於這兩欄。

重擬的入海對接湖倍率為 1.338，近似 95% 區間為 1.267 至 1.413。 這是重擬資料的固定效應 Wald 區間，未納入篩選方式與資料修訂的不確定性。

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

Mallalieu J, Carrivick JL, Huss M 等. 蘇黎世聯邦理工學院｜原文署名與機構 (2026)。PubMed 作者單位。原文作者列有 Laboratory of Hydraulics, Hydrology and Glaciology (VAW), ETH Zurich, Zurich, Switzerland。此處按共同署名歸類。
https://pubmed.ncbi.nlm.nih.gov/42919840/

W. W. Immerzeel, A. F. Lutz, M. Andrade 等. Importance and vulnerability of the world’s water towers (2019)。Nature。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1038/s41586-019-1822-y

Sarah C. Fell, Jonathan L. Carrivick, Lee E. Brown. The Multitrophic Effects of Climate Change and Glacier Retreat in Mountain Rivers (2017)。BioScience。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1093/biosci/bix107

J. Mallalieu 等. 全球冰川末端、動力與氣候資料，RGI 6.0 (2026)。研究材料。已下載 Zenodo 定版，核對檔案 MD5 並查閱內容。
https://doi.org/10.5281/zenodo.22712528

J. Mallalieu 等. Mallalieu 等的原始 R 分析 v1.0.1 (2026)。研究材料。已下載 Zenodo 定版，核對檔案 MD5 並查閱內容。
https://doi.org/10.5281/zenodo.22738485

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-052
