# 某一密度以上的海水變少，能否單從輸送下降推得整層海水流速減慢？
類別: 參考資料
來源: https://doi.org/10.1038/s41561-024-01555-6
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G05-004
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G05-004/check_overturning.py
關鍵字: G05-004、伍茲霍爾海洋研究所（WHOI）與 OSNAP 合作團隊、OSNAP、深西部邊界流、密度座標、翻轉環流
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

還要計算截面積。體積輸送等於面積乘上面積加權的法向速度，水團變淡可使原有海水離開密度區間。

## 研究與證據

G. Koman 列 WHOI 與麻薩諸塞大學波士頓分校雙重隸屬，A. S. Bower、H. H. Furey 列 WHOI。作者在格陵蘭東南方的繫留陣列估計局部邊界流，並以跨洋觀測檢驗輸送量的定義。

作者以南向為正，估得局部六年平均輸送 8.5±0.8 Sv（平均值的標準誤），趨勢 −0.44±0.02 Sv/年。分層面積縮小與速度減弱分別貢獻報告降幅的 56% 與 44%。

## 小郭逐步推理

1. 固定流速、縮小面積的思想實驗已能讓輸送下降。把測站的速度逐格平均時，應按相應截面面積加權。

2. 取作者的兩個獨立變化量，面積保留 84.4%，速度保留 87.6%，相乘剩約 73.93%。這是可用原文立即查核的量級。

3. 若改成每月追蹤 Ψ 最大值，門檻也會移動。71 個月中峰值密度跨度達 0.44 kg/m³，應將門檻時間序列連同峰值一起保存。

## 可以推到哪裡

可檢驗的是六年觀測及明定密度區間的輸送。跨洋東段和格陵蘭東側局部斷面的地理範圍不同。

## 自己算一次

假設截面積縮小 10%，速度增加 5%，原輸送為 8 Sv，新輸送是多少？

8×0.90×1.05=7.56 Sv，淨減 0.44 Sv（5.5%）。

## 數值核對

使用 71 筆公開月資料重作圖 4 可變密度趨勢並比較固定密度支線。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G05-004/check_overturning.py

## 來源與查閱範圍

G. Koman, A. S. Bower, N. P. Holliday, H. H. Furey, Y. Fu, T. C. Biló. Observed decrease in Deep Western Boundary Current transport in subpolar North Atlantic (2024)。Nature Geoscience 期刊論文。核對區域、觀測期間、26% 與水團定義。
https://doi.org/10.1038/s41561-024-01555-6

G. Koman 等, WHOI Bower Lab. Observed decrease in Deep Western Boundary Current transport in subpolar North Atlantic — WHOI Bower Lab 全文 (2024)。作者研究室典藏。核對首頁隸屬、圖 2 與圖 4、固定密度、數值、趨勢與資料程式說明。
https://www2.whoi.edu/site/bower-lab/wp-content/uploads/sites/12/2024/10/Koman_et_al_Nature_2024.pdf

Yao Fu 等, OSNAP. Meridional Overturning Circulation Observed by the Overturning in the Subpolar North Atlantic Program (OSNAP) Array from August 2014 to June 2020 (2023)。Georgia Tech 資料版本，CC BY 4.0。讀取 2023 年版 Streamfunction NetCDF 的 TIME、LEVEL、T_EAST 欄位，逐筆轉出 71 筆衍生資料。
https://doi.org/10.35090/gatech/70342

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G05-004
