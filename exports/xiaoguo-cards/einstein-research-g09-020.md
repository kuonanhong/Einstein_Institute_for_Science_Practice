# 超導奈米弦的共振頻率突然跳動，能讀出單一渦旋的釘扎能嗎？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-026-75676-4
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-020
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-020/check.py
關鍵字: G09-020、慕尼黑工業大學（TUM）、諧振子、雜訊頻譜、第二類超導、磁通渦旋釘扎
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

頻率平方先告訴我們有效剛度變了多少。要把剛度換成勢阱深度，還需要釘扎作用長度、模態幾何和參與渦旋數。這些假設決定了能量估計的含義。

## 研究與證據

Thomas Luschmann、Lukas Niekamp、Rudolf Gross 和 Hans Huebl 等列 TUM 物理系。

團隊在約 85 mK、面內磁場間隔 0.25 mT 下量到離散頻移。不同熱循環的事件場值會變化。

## 小郭逐步推理

1. 在相同有效質量下，共振頻率平方與剛度成正比。應先從掃場曲線分離平滑硬化，再量離散跳變。

2. 跳變的場值會隨熱循環改變。若一次有兩個渦旋參與，就不能把整個剛度變化歸給單一釘扎點。

3. 以單事件模型估得 0.09 至 0.44 eV。簡化為諧振勢阱時，寬度的估計會以平方進入井深，這是關鍵的不確定性。

## 可以推到哪裡

每次跳變可能涉及一個或少數渦旋。用同一勢阱長度外推不同事件會引入共同尺度誤差。

## 自己算一次

在相同曲率下，若採用的勢阱寬度增加 20%，推算井深如何變化？

井深乘 1.2²=1.44，增加 44%。寬度的不確定性必須一同傳遞。

## 數值核對

把論文的模型井深區間除以 85 mK 的熱能。 程式輸出 0.09 eV = 12287.14 kBT  0.44 eV = 60070.45 kBT。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-020/check.py

## 來源與查閱範圍

Thomas Luschmann, Tahereh Sadat Parvini, Lukas Niekamp, Achim Marx 等. Resolving Abrikosov vortex entry in superconducting nanostring resonators via displacement-noise spectroscopy in cavity optomechanics (2026)。Nature Communications 原始研究。查讀期刊全文的研究設計、圖 2–4與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。
https://doi.org/10.1038/s41467-026-75676-4

Thomas Luschmann, Tahereh Sadat Parvini, Lukas Niekamp, Achim Marx 等. 作者與機構署名 · Resolving Abrikosov vortex entry in superconducting nanostring resonators via displacement-noise spectroscopy in cavity optomechanics (2026)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Thomas Luschmann、Lukas Niekamp、Rudolf Gross 和 Hans Huebl 等列 TUM 物理系。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13380624/

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-020
