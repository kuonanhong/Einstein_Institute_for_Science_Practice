# 五維裡，四種排列都有 40 顆球碰到中心，外球也都有 240 對相切。怎麼證明它們長得不一樣？
類別: 參考資料
來源: https://doi.org/10.1007/s00454-026-00841-x
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G08-004
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G08-004/check_kissing.py
關鍵字: G08-004、麻省理工學院數學系與微軟新英格蘭研究院、五維接吻數、球面碼、對蹠點、球堆積、正交對稱群、Gram 矩陣
消化日期: 2026-12-03
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

數中心兩側成一直線的外球對。四種排列各有 20、12、10、6 對。旋轉或鏡射都讓這樣的球對繼續相對，因此這四個數字已足夠把四種構形區分開。

## 研究與證據

期刊列兩位作者 Henry Cohn、Isaac Rajagopal 均隸屬 MIT 數學系，Cohn 亦列 Microsoft Research New England。作者在 MIT 典藏公開座標與驗證程式。

四組各 40 點，對每組的 780 個無序點對驗證所有角距。各組都恰有 240 對外球相切，對蹠對數卻為 20、12、10、6。全部九種內積的重數與期刊表一相符。

## 小郭逐步推理

1. 把中央球心設為原點，外球球心的方向記為單位向量。兩個方向內積等於 1/2 時，兩顆外球剛好相切。內積等於 −1 時，它們位於中心正對的兩側。這兩個條件數的是不同關係。

2. 從四份作者座標各枚舉 40×39/2=780 對。內積為 1/2 的都恰有 240 對，內積為 −1 的卻依序是 20、12、10、6 對。

3. 新構形 R₅ 把斜切面一側換成另一側的鏡像。新層本身的形狀完整保留；它和保留層之間的相對位置改變了。檢查全部 780 個角距，才知道改完的球仍不會互相穿入。

## 可以推到哪裡

已驗證的是四種構形都可行且兩兩不全等。40 是可達的球數；這組有限座標並未排除 41 顆，也未窮盡所有 40 顆的排列。

## 自己算一次

若 R₅ 有 12 顆外球在正對面也有一顆，在內積分布的 −1 欄應填多少？若兩個構形該欄相同，又能推出什麼？

填 6。每一對各含兩顆球。這一欄相同只表示通過一項必要條件，仍可比較其他角距重數或驗證可否由同一個正交映射逐點對應。

## 數值核對

逐一比對四組作者座標，每組掃描 780 對。相切的外球均為 240 對，對蹠對依序為 20、12、10、6 對，正交對稱群階為 3840、384、240、48。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G08-004/check_kissing.py

## 來源與查閱範圍

Henry Cohn, Isaac Rajagopal. Variations on Five-Dimensional Sphere Packings (2026)。Discrete & Computational Geometry 76, 1660–1678。查讀作者隸屬、第 2 節的構形、反射式、定理 2.1、表一及第 3 節猜想。
https://doi.org/10.1007/s00454-026-00841-x

Henry Cohn, Isaac Rajagopal. Data for “Variations on five-dimensional sphere packings” (2024)。MIT Open Scholarship 資料典藏。核對典藏作者、發行日、固定識別碼及說明文件的座標與程式清單。
https://hdl.handle.net/1721.1/157699

Henry Cohn, Isaac Rajagopal. Variations on five-dimensional sphere packings (2026)。arXiv v3 作者稿。對讀表 2.1 的九欄完整重數與第 2 節分層構造，對照第 3 節延伸條件。
https://arxiv.org/html/2412.00937v3

Henry Cohn, Isaac Rajagopal. verify.jl — author verification of the kissing configurations (2024)。MIT 典藏所附作者 Julia 程式。查讀有理數解析、範數與內積界、兩兩重數。本站使用獨立撰寫的 Python 交叉計算。
https://dspace.mit.edu/bitstreams/f16936c7-70cb-46cf-8767-647495a01c15/download

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G08-004
