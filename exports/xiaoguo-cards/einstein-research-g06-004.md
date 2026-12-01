# 全球海平面平均每年上升約 3.3 毫米，為什麼同一研究又說上升速率已經翻倍？
類別: 參考資料
來源: https://doi.org/10.1038/s43247-024-01761-5
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G06-004
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G06-004/check_sealevel.py
關鍵字: G06-004、科羅拉多大學波德分校 CCAR 與 JPL 等合作機構、全球海平面、衛星測高、加速度、GIA、時間序列
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

3.3 毫米／年是整段紀錄中點附近的速率。高度曲線向上彎時，末端的切線比起點更陡，所以起點約 2.1、終點約 4.5 毫米／年可以同時成立。

## 研究與證據

A. Bellas-Manley 隸屬科羅拉多大學波德分校的 Colorado Center for Astrodynamics Research，負責外推與不確定度分析。第一作者 B. D. Hamlington 隸屬 JPL／Caltech，提出研究構想並進行初始分析。

作者估得 1993 年初及 2023 年底的全球海平面上升速率分別為 2.1±1.0 與 4.5±1.0 mm/年，為軌跡端點導數，區間為 90%。

## 小郭逐步推理

1. 把年分從 2008.5 起算，將高度寫成 h=c+bτ+½aτ²。一次求導得速率 b+aτ，再求導才是加速度 a。若忘記二次項前的 ½，會把加速度算錯一倍。

2. 用 NASA 於 2024 年存檔的 1,141 個同期有效衛星週期重算，b=3.26330 mm/年，a=0.07665 mm/年²。前後各離中點 15.5 年，起訖導數為 2.07520 與 4.45140 mm/年。

3. 若將同一加速度延伸到 2050 年，必須積分整段速率。本站在 2020–2050 年得到 158.84 mm，原文表 1 為 169 mm；兩者差 10.16 mm，這項外推仍待釐清。

## 可以推到哪裡

翻倍指全球平均高度趨勢的端點速率。短期海洋變動、資料修訂、未來加速度變化和當地地層升降都會影響其他時間尺度或沿海地點的估計。

## 自己算一次

若某段海面曲線額外加上一個 0.24τ 毫米的線性校正，同一模型的中點速率與加速度分別會怎樣變？

中點速率增加 0.24 mm/年，加速度維持原值，因為線性校正的一階導數為常數、二階導數為零。

## 數值核對

1,141 個衛星週期重算起訖速率 2.07520 與 4.45140 mm/年，加速度 0.07665 mm/年²。外推 158.84 mm，保留與原表的 −10.16 mm 差額。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G06-004/check_sealevel.py

## 來源與查閱範圍

B. D. Hamlington, A. Bellas-Manley, J. K. Willis, S. Fournier, N. Vinogradova, R. S. Nerem, C. G. Piecuch, P. R. Thompson, R. Kopp. The rate of global sea level rise doubled during the past three decades (2024)。Communications Earth & Environment 期刊論文。核對 1993–2023 資料範圍、全球速率與未來軌跡的條件。
https://doi.org/10.1038/s43247-024-01761-5

B. D. Hamlington, A. Bellas-Manley, J. K. Willis, S. Fournier, N. Vinogradova, R. S. Nerem, C. G. Piecuch, P. R. Thompson, R. Kopp. The rate of global sea level rise doubled during the past three decades — author-hosted published version (2024)。共同作者託管的出版全文。核對 CCAR 隸屬、貢獻說明、圖 1、圖 2、表 1、時間中點、90% 區間及模擬方法。
https://ashleybellas.github.io/publications/Hamlington_etal_2024.pdf

NASA Goddard Space Flight Center, PO.DAAC. Global Mean Sea Level Trend from Integrated Multi-Mission Ocean Altimeters, Version 5.1 (2021)。NASA 測高整合資料產品 v5.1。憑論文所列 DOI 與實際下載原檔內的出處、版本及適用期間確認產品身分。
https://doi.org/10.5067/GMSLM-TJ151

NASA Goddard Space Flight Center. GMSL_TPJAOS_5.1.txt, archived NASA GSFC cycle means through August 2024 (2024)。NASA SVS 存檔中含欄位定義的 ASCII 資料。逐列讀取第 3、12、13 欄。用 2024 年初以前的有效列重算導數、截尾結果及兩種 GIA 處理。
https://svs.gsfc.nasa.gov/webapps/sealevelgraphs/Updated/data/GMSL_TPJAOS_5.1.txt

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G06-004
