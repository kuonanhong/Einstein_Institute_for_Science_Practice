# 如何辨認 SrRuO₃ 的三重面內霍爾訊號，並估計樣品輕微傾斜的影響？
類別: 參考資料
來源: https://doi.org/10.1002/adma.202502624
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-032
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-032/check.py
關鍵字: G09-032、東京大學、反常霍爾效應、釕酸鍶、三重對稱、傅立葉分析
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

三重晶體對稱要求轉 120° 復原，磁化反向要求轉 180° 變號，兩條限制合起來恰好允許轉 60° 變號。樣品傾斜常產生一次諧波，可另估振幅。

## 研究與證據

東京大學 Ryotaro Arita 團隊與東京科學大學合作，研究 (111) 取向釕酸鍶薄膜的面內自旋與面外軌道磁化耦合。

作者對 4.1 nm 的樣品 A 量測，面內磁場掃描到零時仍保有橫向訊號。

## 小郭逐步推理

1. 反向掃描相減再除二，先去掉偶背景。

2. 三次諧波每圈有三次完整振盪。

3. 同時估計一次和三次係數，避免把傾斜混入晶體項。

## 可以推到哪裡

零場磁滯會令曲線接近方波，應保留高次項並記錄掃描歷史。

## 自己算一次

只有磁化反轉取奇部，能否去掉傾斜產生的 cos φ？

不能。cos φ 本身也在轉 180° 時變號，仍須比較不同角諧波。

## 數值核對

以合成角掃描驗證奇偶分解與一、三次係數

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-032/check.py

## 來源與查閱範圍

Shinichi Nishihaya, Yuta Matsuki, Haruto Kaminakamura, Hiroki Sugeno, Ming‐Chun Jiang, Yoshiya Murakami, Ryotaro Arita, Hiroaki Ishizuka, Masaki Uchida. Spontaneous In‐Plane Anomalous Hall Response Observed in a Ferromagnetic Oxide (2025)。Advanced Materials 原始研究。核對公開正文圖 2、圖 3、方位角反對稱化及零場剩磁訊號。
https://doi.org/10.1002/adma.202502624

Shinichi Nishihaya, Yuta Matsuki, Haruto Kaminakamura, Hiroki Sugeno, Ming‐Chun Jiang, Yoshiya Murakami, Ryotaro Arita, Hiroaki Ishizuka, Masaki Uchida. Spontaneous In-Plane Anomalous Hall Response Observed in a Ferromagnetic Oxide (2025)。同篇公開版本。查看第 2.2 節的場角掃描、傾斜誤差與高場、零場曲線的差別。
https://pmc.ncbi.nlm.nih.gov/articles/PMC12651109/

東京科學大學. Ultrathin films of ferromagnetic oxide reveal a hidden Hall effect mechanism (2025)。機構說明。比對兩校分工及自旋、軌道磁化方向的物理解釋。
https://www.isct.ac.jp/en/news/z52u0seow4yj

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-032
