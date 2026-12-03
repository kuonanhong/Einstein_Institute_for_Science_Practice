# 花蓮外海五次測量的震前後平均高度只差 0.63 公分，怎麼推得海床在地震時抬升約 53 公分？
類別: 參考資料
來源: https://doi.org/10.1785/0220250365
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G08-002
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G08-002/check_ory2.py
關鍵字: G08-002、中央研究院、國立臺灣大學與日本東北大學、花蓮地震、海底測地、GNSS-A、地震位移、共軛斷層、逆問題
消化日期: 2026-12-03
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

0.63 公分比較的是不同時刻的平均。沿各次航測的時間與誤差棒擬合，海床在這段觀測期的垂直趨勢向下。將震前與震後兩條趨勢線移到同一天比較，重算得到向上 52.66 公分，原文為 52.9 ± 13.5 公分。

## 研究與證據

中央研究院地球科學研究所是通訊作者許雅儒以及 Hsin Tung、Yunung Nina Lin、Hsin-Hua Huang、Horng-Yue Chen 的論文署名單位。臺大與日本東北大學的合作者同列原文首頁。

由圖 6 五測期的圓點和誤差棒重算，東向 +9.054、北向 −12.284、向上 +52.663 cm。論文報東向 +9.1 ± 12.1、北向 −12.3 ± 11.4、向上 +52.9 ± 13.5 cm。

## 小郭逐步推理

1. ORY2 位於 2024 年花蓮地震震央以東約 40 公里，資料只有震前三次、震後兩次航測。若只算兩組平均，不同測期累積的移動也會被計入。

2. 讓兩段直線共用斜率、各有截距。即使每個測期一樣重要，垂直截距差已達 50.66 公分。再依圖中的誤差棒給較精確的測期更高權重，得到 52.66 公分。

3. 這個測點讓只預測抬升 15.21 公分的單一東傾模型留下較大殘差。但共軛與單一西傾模型只差 0.11 公分，辨別兩者還須看陸上的位移、衛星雷達視線與餘震位置。

## 可以推到哪裡

結果依賴震前後共用線性趨勢的假設。觀測空窗中的震後形變可能混入階躍，模型也使用了這個海底站作為輸入。

## 自己算一次

同一個海底測站，兩種模型預測的抬升為 33.84 與 33.95 公分。只靠觀測值 52.9 ± 13.5 公分，能穩健選出其中一種嗎？

兩模型的預測差只有 0.11 公分，遠小於 13.5 公分的觀測不確定度。可將下一座測站設在兩種模型預測差距最大的海域，再用保留的觀測檢驗。

## 數值核對

重擬合原圖五次測期，三分量階躍分別為東 +9.054、北 −12.284、上 +52.663 cm。程式另核對共軛斷層的總震矩。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G08-002/check_ory2.py

## 來源與查閱範圍

Ya-Ju Hsu, Yu Wang, Hsin Tung, Yunung Nina Lin, Chi-Hsien Tang, Hsin-Hua Huang, Horng-Yue Chen, J. Bruce H. Shyu. Complex Rupture of the 2024 Mw 7.3 Hualien Earthquake from Onshore and Seafloor Geodesy and Its Tectonic Implications (2026)。Seismological Research Letters 原始論文，2026 年 7 月 2 日線上發表。閱讀論文全文，核對首頁署名、第 6–9 頁的海底測期、圖 6、權重設定、模型殘差與震矩。
https://doi.org/10.1785/0220250365

Ya-Ju Hsu, Hsin Tung, Chi-Hsien Tang, Horng-Yue Chen, Ryoya Ikuta, Motoyuki Kido. Seafloor deformation in Taiwan revealed by GNSS-acoustic measurements (2026)。EGU 2026 作者會議摘要 EGU26-2883。查核相同團隊在會議報告的 ORY2 位置、三分量位移與不確定度，與期刊原文相符。
https://meetingorganizer.copernicus.org/EGU26/EGU26-2883.html

Horng-Yue Chen, Ya-Ju Hsu, Ryoya Ikuta, Hsin Tung, Chi-Hsien Tang, Chin-Shang Ku, Hsuan-Han Su, Pei-Ru Jian, Masataka Ando, Toshiaki Tsujii. Strain Partitioning in the Southern Ryukyu Margin Revealed by Seafloor Geodetic and Seismological Observations (2022)。Geophysical Research Letters 49，e2022GL098218。作者 2026 年論文所引 GNSS-A 前作，核對船上衛星定位結合海底基樁聲學測距的方法。
https://doi.org/10.1029/2022GL098218

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G08-002
