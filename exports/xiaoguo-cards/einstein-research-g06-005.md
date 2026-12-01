# 為什麼鈉團簇的條紋更清楚，反而可能更難判斷它是否發生量子干涉？
類別: 參考資料
來源: https://www.nature.com/articles/s41586-025-09917-9
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G06-005
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G06-005/check_fringes.py
關鍵字: G06-005、維也納大學量子奈米物理團隊／杜伊斯堡－埃森大學、物質波、Talbot–Lau 干涉、鈉團簇、莫爾條紋、可見度
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

古典光柵會把軌跡聚成條紋，量子物質波也會形成同週期條紋。要分辨兩者，需要找出同一組實驗條件下預測不同的量，例如對比如何隨中間光柵功率改變。

## 研究與證據

第一作者 Sebastian Pedalino 與實驗團隊隸屬維也納大學物理學院。共同作者 Klaus Hornberger 隸屬杜伊斯堡－埃森大學，參與理論分析。

從 15.252 mW 組的 123 筆位置與計數獨立擬合，55、56 號得到 0.097535±0.006983、0.078017±0.007359，取到圖 2a 的報告精度分別為 0.10±0.01、0.08±0.01。54 號為 0.073199±0.008138。

## 小郭逐步推理

1. 光柵週期 d 已知時，將每個位置的計數寫成平均值加上一個正弦與一個餘弦。兩係數合成的振幅除以平均值，就是條紋可見度。

2. 維也納團隊同一功率的三次公開掃描，得到約 7.3%、9.8%、7.8% 的對比。這證明空間計數受到週期調制，還要比較整條功率曲線才能解讀成因。

3. 在固定幾何與速度下，團簇越重，德布羅意波長越短，傳播所累積的繞射相位便改變。團隊在更大質量仍見到強條紋，此時量子與古典的對比預測已經接近。

## 可以推到哪裡

圖 2 的模型比較同時約束質量分布、速度、極化率與游離截面。單一掃描不足以重建作者整體的量子判別或宏觀度。

## 自己算一次

光柵週期、質量均不變，若粒子速度減半，德布羅意波長、Talbot 長度與 L/L_T 各如何變化？

λ_dB=h/(mv) 加倍，L_T=d²/λ_dB 減半。裝置間距 L 固定，L/L_T 加倍。這改變量子預測的位置，古典預測也須依新的速度重算。

## 數值核對

已從三次各 41 筆原始計數重算 V=0.073199、0.097535、0.078017。後兩筆取圖 2a 精度得到 0.10±0.01 與 0.08±0.01。需 NumPy 及同目錄四個 .dat 檔。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G06-005/check_fringes.py

## 來源與查閱範圍

Sebastian Pedalino, Bruno E. Ramírez-Galindo, Richard Ferstl, Klaus Hornberger, Markus Arndt, Stefan Gerlich. Probing quantum mechanics with nanoparticle matter-wave interferometry (2026)。Nature 649, 866–870，已出版。核對圖 2–3、式 (1)–(4)、實驗條件與掃描擬合方法。
https://www.nature.com/articles/s41586-025-09917-9

Sebastian Pedalino 等. Probing quantum mechanics with nanoparticle matter-wave interferometry – Dataset and code (2025)。作者公開資料與程式 v1，CC BY 4.0。已下載核實整包 MD5、功率表三列與作者擬合程式，重算選定掃描與質譜。
https://zenodo.org/records/17502163

Sebastian Pedalino 等. de Broglie and moiré metrology: From atoms to massive metal clusters (2026)。AVS Quantum Science 8, 013201。同組後續研究的作者摘要與出版紀錄；核對古典莫爾對比恢復及半週期相位翻轉。
https://ucrisportal.univie.ac.at/en/publications/de-broglie-and-moir%C3%A9-metrology-from-atoms-to-massive-metal-cluste/

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G06-005
