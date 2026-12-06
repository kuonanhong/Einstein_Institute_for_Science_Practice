# 磁場振幅相同，低頻測得較少電荷，是否代表拓樸量子化消失？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-026-78306-1
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-042
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-042/check.py
關鍵字: G10-042、清華大學（北京）、量子反常霍爾、電荷泵浦、相位
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

縱向導電會讓累積電荷鬆弛。逐頻同時看同相和正交響應，才能分辨漏電與內禀斜率改變。

## 研究與證據

原文作者列有 State Key Laboratory of Low Dimensional Quantum Physics, Department of Physics, Tsinghua University, Beijing, People’s Republic of China。此處按共同署名歸類。

圖 4 的同相響應在 19.7777 Hz 約為量子值的七成，在 477.777 Hz 接近量子值。 在量子反常霍爾平台，以電容讀出面電荷並同步追蹤相位，可直接檢驗斜率 e²/h。若只量振幅，正交分量也會進入讀值。

## 小郭逐步推理

1. 在量子反常霍爾平台，以電容讀出面電荷並同步追蹤相位，可直接檢驗斜率 e²/h。若只量振幅，正交分量也會進入讀值。

2. 磁通變化產生環向電場。 2πr Eθ=−πr² dB/dt。

3. 電荷守恆要求扣掉流走的部分。 dQ/dt+Q/τ=dQ₀/dt。

4. 單極點外推得到 τ 約 12.3 ms，高頻同相約 0.9993。

## 可以推到哪裡

單一鬆弛時間是教學近似。接觸幾何和寄生電容也可能改變相位。

## 自己算一次

何時正交分量最大？

x=1，此時兩個分量均為一半，可用於獨立估計 τ。

## 數值核對

單極點外推得到 τ 約 12.3 ms，高頻同相約 0.9993。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-042/check.py

## 來源與查閱範圍

Li Y, Chen J, Wang R 等. Observation of quantized charge accumulation in a quantum anomalous Hall system (2026)。Nature Communications。原始研究，出版版本與正文圖表對讀。
https://doi.org/10.1038/s41467-026-78306-1

Li Y, Chen J, Wang R 等. Observation of quantized charge accumulation in a quantum anomalous Hall system（公開全文） (2026)。PubMed Central。圖 1 的感應電場、圖 3 耗散擬合、圖 4 低耗散頻掃。下列用集總漏電近似。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13816906/

Rui Yu, Wei Zhang, Hai-Jun Zhang 等. Quantized Anomalous Hall Effect in Magnetic Topological Insulators (2010)。Science。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1126/science.1187485

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-042
