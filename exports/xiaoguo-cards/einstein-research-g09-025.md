# 為何週期 8.7 年的恆星 S301 能幫助測量銀河中心黑洞的自旋？
類別: 參考資料
來源: https://doi.org/10.1038/s41586-026-10894-w
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-025
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-025/check.py
關鍵字: G09-025、慕尼黑大學（LMU）、克卜勒軌道、後牛頓展開、天體測量、銀河中心黑洞自旋
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

S301 軌道極扁長，近心點附近速度約為光速的 8%。黑洞自旋拖曳參考系，會改變軌道平面方向。多期天體位置配合徑向速度，可把這個小效應和較大的質量進動分開。

## 研究與證據

GRAVITY 合作團隊作者 A. Burkert 與 J. Stadler 等列 LMU 物理學院大學天文臺。研究結合歐洲南方天文臺的干涉觀測。

團隊辨識出暗星 S301，週期約 8.7 年。兩個軌道朝向的擬合偏心率約為 0.9832 和 0.9821。

## 小郭逐步推理

1. 從週期和約 430 萬太陽質量估得半長軸約 688 天文單位。取其中一個偏心率 0.9832，近心距只剩半長軸的 1.68%。

2. 這個分支的近心距約為 136 個史瓦西半徑。把它代入軌道能量守恆，可得約每秒 2.56 萬公里的近心峰速。

3. 球對稱質量會讓近心方向在軌道面內進動。自旋還會改變節點方向，因此長期追蹤軌道平面提供另一項觀測約束。

## 可以推到哪裡

幾何分支及銀河中心參考系誤差需保留在聯合推斷中。這些數字描述軌道與量測潛力，黑洞自旋值仍待多期觀測約束。

## 自己算一次

固定半長軸，把半通徑 p 減半，兩種主階進動如何改變？

面內史瓦西進動乘 2，固定自旋的節點進動乘 2^(3/2) 約 2.83。

## 數值核對

取原文其中一個分支的取整參數，用克卜勒近似重算近心距、峰速及單位自旋下的主階節點進動。 程式輸出 rp 136.13 Rs, speed 25586 km/s, node 0.0574 deg/orbit for unit spin。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-025/check.py

## 來源與查閱範圍

GRAVITY Collaboration, K. Abd El Dayem, R. Abuter, N. Aimar, P. Amaro-Seoane 等. Discovery of a star sensitive to the spin of Sagittarius A* (2026)。Nature 原始研究。查讀期刊全文的研究設計、圖 1–3 與延伸資料表 2與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。
https://doi.org/10.1038/s41586-026-10894-w

GRAVITY Collaboration, K. Abd El Dayem, R. Abuter, N. Aimar, P. Amaro-Seoane 等. 作者與機構署名 · Discovery of a star sensitive to the spin of Sagittarius A* (2026)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。GRAVITY 合作團隊作者 A. Burkert 與 J. Stadler 等列 LMU 物理學院大學天文臺。研究結合歐洲南方天文臺的干涉觀測。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13558046/

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-025
