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

## 研究與證據

原文作者列有 Center for Quantum Information, Institute for Interdisciplinary Information Sciences, Tsinghua University, Beijing, China。此處按共同署名歸類。

作者以混合多工產生最多 44 個時間模式，12 km 光纖的成功率為每秒 4.28 次，記憶相干時間為 366 ± 11 ms。 12 km 條件下報告糾纏保真度約 89.8 ± 1.1%。它與每秒成功次數有不同分母，不能用其中一項代替另一項。

## 小郭逐步推理

1. 12 km 條件下報告糾纏保真度約 89.8 ± 1.1%。它與每秒成功次數有不同分母，不能用其中一項代替另一項。

2. 等待超過 n 輪意味每輪都失敗。 P(W>nδ)=(1−p)ⁿ。

3. 積分存活曲線即可得到平均時間。 E[W]=∫P(W>t)dt=1/r。

4. 平均等待約 234 ms，模型給出 366 ms 內成功約 79.1%，平均剩餘相干約 0.610。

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

D. Main, P. Drmota, D. P. Nadlinger 等. Distributed quantum computing across an optical network link (2025)。Nature。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1038/s41586-024-08404-x

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-045
