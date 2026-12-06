# 同一個二硫化鉬角落，為什麼換一個效率分母，最佳激發波段就反轉？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-025-62284-x
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-013
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-013/check.py
關鍵字: G10-013、慕尼黑大學（LMU）、半導體光譜、光電化學、光子通量、二硫化鉬局部效率
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

外量子效率按入射光子計算，內量子效率只計被吸收的光子。C 共振吸收較多，能讓每個入射光子的平均產出較高。改按已吸收光子比較，A 共振的轉換效率反而較高。

## 研究與證據

Olivier Henrotte、Seryio Saris 等署名 LMU 物理學院慕尼黑奈米研究所。

單層 MoS₂ 的角落、邊緣及基面呈現不同光催化活性。作者在激發位置與反應讀出分離約 80 μm 時仍觀察到響應。

## 小郭逐步推理

1. 把入射光子想成兩次抽樣。先看有幾個被材料吸收，再看吸收後有幾個產生可量測的反應電子。

2. C 在第一步的優勢足以抵銷第二步的劣勢，因此按入射數計算時領先。

3. 若目標是研究界面轉移，先校正吸收。若目標是固定功率下的總產出，再放回波長與吸收。

## 可以推到哪裡

這段距離涉及電荷輸運與量測幾何，不能直接當成單一激子的擴散長度。這是特定位置與校正條件下的數字，整片材料平均須按照明與吸收重新加權。

## 自己算一次

只知道內量子效率較高，是否就能選出固定入射功率下產出最多的波長？

還需要吸收分率及單光子能量。固定功率下的電子產出與 λ α IQE 成正比。

## 數值核對

由公開角落效率逆推吸收分率並核算兩種效率比。未獨立量出吸收或重建空間地圖。 程式輸出 推回 A、C 吸收率 12.50%、36.84%，外效率 C/A=1.615，內效率 A/C=1.825。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-013/check.py

## 來源與查閱範圍

Olivier Henrotte, Seryio Saris, Franz Gröbmeyer, Christoph G Gruber 等. Spatially resolved photocatalytic active sites and quantum efficiency in a 2D semiconductor (2025)。Nature Communications 原始研究。查讀期刊全文的研究設計、圖 2–4 的空間圖、光譜與量子效率與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。
https://doi.org/10.1038/s41467-025-62284-x

Olivier Henrotte, Seryio Saris, Franz Gröbmeyer, Christoph G Gruber 等. 作者與機構署名 · Spatially resolved photocatalytic active sites and quantum efficiency in a 2D semiconductor (2025)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Olivier Henrotte、Seryio Saris 等署名 LMU 物理學院慕尼黑奈米研究所。
https://pmc.ncbi.nlm.nih.gov/articles/PMC12297338/

Teng-Xiang Huang, Bin Dong, Seth L. Filbrun, Aisha Ahmad Okmi 等. Single-molecule photocatalytic dynamics at individual defects in two-dimensional layered materials (2021)。Science Advances · 延伸文獻。由主文參考資料第 27 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1126/sciadv.abj4452

Diana Y. Qiu, Felipe H. da Jornada, Steven G. Louie. Optical Spectrum of MoS 2 : Many-Body Effects and Diversity of Exciton States (2013)。Physical Review Letters · 延伸文獻。由主文參考資料第 42 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1103/PhysRevLett.111.216805

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-013
