# 衛星只拍到某一瞬間傾斜的水面，怎麼估算格陵蘭峽灣駐波原本有多高？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-025-59851-7
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G07-004
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G07-004/seiche_height.py
關鍵字: G07-004、牛津大學工程科學系、峽灣駐波、SWOT、瑞利波、逆問題、海面高度、時間取樣
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

先把過境時刻對準地震站接到同一波動的時刻，再用當下的相對地動把水面坡度換回峰值。圖 3 能驗算兩次單事件坡度；文中的 7.9 m 還用到跨事件校準及代表峽灣寬度。

## 研究與證據

Thomas Monahan、Tianning Tang、Stephen Roberts 與 Thomas A. A. Adcock 均列牛津大學工程科學系。Monahan 等人將 SWOT 水面剖面與遠端地震站時間序列連結，並公開分析筆記本。

圖 3 的九月直接估計為 1.83 ± 0.59 m/km，十月為 1.37 ± 0.13 m/km。衛星快照的坡向與經傳播校正的垂直地動大致相符。

## 小郭逐步推理

1. 封閉峽灣的基本橫向駐波使兩岸交替升降。取整片峽灣的平均可能得到幾乎靜止的結果，橫剖面的有號坡度卻能保留振動方向。

2. 9 月 17 日的觀測是 0.31 m/km，相對地動為 0.169；相除得 1.83 m/km。若快照落在接近平坦的一刻，相對地動也接近零，時差或量測誤差都會被放大。

3. 10 月 12 日同樣換算得 1.37 m/km。作者再利用兩次事件的相對地震量級，給出九月另一個坡度 2.74 m/km。乘上 2.88 km 得到跨岸高差 7.89 m，這一步依賴跨事件校準。

## 可以推到哪裡

衛星量到的是過境時的水面剖面。初始駐波高度是反演值；原文對兩事件強弱有相反敘述，需回到原波形核驗間接換算採用的倍率。

## 自己算一次

若兩張快照的坡度誤差同為 0.10 m/km，一張的相對地動是 0.5，另一張是 0.05，哪一張推得的最大坡度較精確？

只考慮坡度誤差時，兩次估計的不確定度分別是 0.20 與 2.0 m/km。相對地動 0.5 的快照較精確，時間及傳播模型的不確定度還要另計。

## 數值核對

由圖 3 觀測摘要核算兩次單事件最大坡度；另以發表的間接坡度及寬度核對 7.9 m。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G07-004/seiche_height.py

## 來源與查閱範圍

Thomas Monahan, Tianning Tang, Stephen Roberts, Thomas A. A. Adcock. Observations of the seiche that shook the world (2025)。Nature Communications 16，4777，CC BY 4.0。核對圖 3C–J 的正規化位移與剖面坡度，以及 PDF 第 1 頁前言、第 4 頁 Discussion 首段與第 5 頁圖 3 後關於相對地震振幅的敘述。
https://doi.org/10.1038/s41467-025-59851-7

Thomas Monahan. Observations of the seiche that shook the world (replication materials) (2025)。作者封存的 SWOT 與地震處理資料、程式筆記本 v1。查閱 seismic_attribution.ipynb 的圖 3 波形對時、相對訊號、剖面迴歸與資料篩選程式。
https://zenodo.org/records/15166491

Kristian Svennevig 等. A rockslide-generated tsunami in a Greenland fjord rang Earth for 9 days (2024)。Science 多團隊地球物理觀測與模擬。核對 2023 年九天窄頻訊號、初始崩塌及以橫向力重現地震訊號的前作。
https://doi.org/10.1126/science.adm9247

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G07-004
