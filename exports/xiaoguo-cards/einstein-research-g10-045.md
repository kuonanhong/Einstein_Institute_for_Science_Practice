# 平均連線時間短於記憶相干時間，能保證每次都及時完成嗎？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-025-67311-5
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-045
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-045/check.py
關鍵字: G10-045、清華大學（北京）、離子光子、時間多工、等待時間
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

等待時間有長尾，相干也會逐漸衰減。應分別估算指定時間前成功的比例，以及成功時仍保留的平均相干振幅。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-045) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-045.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-045.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-045.vtt)

- 0:00 研究問題
- 0:24 研究證據
- 1:08 逐步推導
- 2:28 數值核對
- 2:54 證據限制
- 3:06 延伸研究
- 3:13 自我測驗
- 3:27 解答與來源

## 研究與證據

原文作者列有 Center for Quantum Information, Institute for Interdisciplinary Information Sciences, Tsinghua University, Beijing, China。此處按共同署名歸類。

作者以混合多工產生最多 44 個時間模式，12 km 光纖的成功率為每秒 4.28 次，記憶相干時間為 366 ± 11 ms。 12 km 條件下報告糾纏保真度約 89.8 ± 1.1%。它與每秒成功次數有不同分母，不能用其中一項代替另一項。

## 小郭逐步推理

1. 12 km 條件下報告糾纏保真度約 89.8 ± 1.1%。它與每秒成功次數有不同分母，不能用其中一項代替另一項。

2. 等待超過 n 輪意味每輪都失敗。 P(W>nδ)=(1−p)ⁿ。

3. 積分存活曲線即可得到平均時間。 E[W]=∫P(W>t)dt=1/r。

4. 平均等待約 234 ms，模型給出 366 ms 內成功約 79.1%，平均剩餘相干約 0.610。

## 公式與成立條件

1. 離散起點

   P(W>nδ)=(1−p)ⁿ

   等待超過 n 輪意味每輪都失敗。

   條件　輪長 δ 固定，成功率 p 獨立

2. 連續極限

   P(W>t)→exp(−rt)

   令 p=rδ 並縮短輪長。

   條件　稀有且平穩

3. 計算等待

   E[W]=∫P(W>t)dt=1/r

   積分存活曲線即可得到平均時間。

   條件　積分從零到無限

4. 計算時間窗

   P(W≤T)=1−exp(−rT)

   把 T 當作比較用的時間窗。

   條件　計時從空閒節點開始

5. 平均相干

   E[exp(−W/T)]=rT/(1+rT)

   用等待密度 r exp(−rt) 加權並積分。

   條件　單指數振幅衰減

## 未解與延伸問題

- 多工增加單輪成功率卻拉長輪長時，哪個模式數最大化平均相干？（編者延伸）
- 若兩端都需獨立成功，第一端等待第二端的時間分布如何受重置策略影響？（編者延伸）

## 重算範圍

已執行範圍限於程式中列出的數值或教學算例。

平均等待約 234 ms，模型給出 366 ms 內成功約 79.1%，平均剩餘相干約 0.610。 學院依列出的條件獨立計算。相干振幅不能直接讀成糾纏保真度。

## 可以推到哪裡

固定速率與指數退相干是另外設定的模型。實際批次嘗試、死時間和條件保真度需獨立量測。

## 自己算一次

為何不能直接把平均等待時間代入衰減式？

指數是凸函數。先平均等待再取指數會低估此模型中的平均剩餘相干。

## 數值核對

平均等待約 234 ms，模型給出 366 ms 內成功約 79.1%，平均剩餘相干約 0.610。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-045/check.py

## 來源與查閱範圍

Cui ZB, Wang ZQ, Lai PC 等. Metropolitan-scale ion-photon entanglement via a quantum network node with hybrid multiplexing enhancements (2025)。Nature Communications。原始研究，出版版本與正文圖表對讀。
https://doi.org/10.1038/s41467-025-67311-5

Cui ZB, Wang ZQ, Lai PC 等. Metropolitan-scale ion-photon entanglement via a quantum network node with hybrid multiplexing enhancements（公開全文） (2025)。PubMed Central。圖 3 短距離多工、圖 4 記憶相干、圖 6 長光纖。勿把短距離計數率代入長距離結果。
https://pmc.ncbi.nlm.nih.gov/articles/PMC12820163/

Cui ZB, Wang ZQ, Lai PC 等. 清華大學（北京）｜原文署名與機構 (2025)。PubMed 作者單位。原文作者列有 Center for Quantum Information, Institute for Interdisciplinary Information Sciences, Tsinghua University, Beijing, China。此處按共同署名歸類。
https://pubmed.ncbi.nlm.nih.gov/41353254/

D. Main, P. Drmota, D. P. Nadlinger 等. Distributed quantum computing across an optical network link (2025)。Nature。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1038/s41586-024-08404-x

L.-M. Duan, M. D. Lukin, J. I. Cirac 等. Long-distance quantum communication with atomic ensembles and linear optics (2001)。Nature。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1038/35106500

原論文所列研究團隊. 離子光子多工原始資料。研究材料。依文章的資料或程式可用性聲明定位，未執行該外部資料包。
https://zenodo.org/records/17590282

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-045
