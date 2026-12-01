# 同一段年代的冰芯，氧同位素仍有冬夏週期，為什麼不能照常拿硫酸根重建空氣污染？
類別: 參考資料
來源: https://doi.org/10.1038/s41561-023-01366-1
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G06-003
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G06-003/check_firn.py
關鍵字: G06-003、伯恩大學與保羅謝勒研究所（PSI）等合作機構、粒雪、冰芯、硫酸根、融水淋洗、氧同位素
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

融水會沿粒雪孔隙帶走可溶離子。水分子的氧同位素仍能保留季節訊號時，硫酸根的庫存就可能已經改變。

## 研究與證據

第一作者 C. J. Huber 與通訊作者 M. Schwikowski 同列伯恩大學與 PSI。Huber 主筆、做實驗與分析，Schwikowski 設計研究並參與野外、分析與寫作。PSI 環境化學實驗室分析所有樣本。GC18 於威尼斯切割，GC20 在 PSI 冷室切割，雙方研究者共同鑽取冰芯。

在科爾巴西耶冰川，2016 年以前的 GC20 深層離子峰較平滑，硫酸根耗減最強。作者以年層、密度、同位素與再凍結冰層等證據解釋為融水淋洗。

## 小郭逐步推理

1. 先按沉積年代對齊 2018、2020 年取出的相鄰冰芯。選相同深度，會把不同年代的雪放在一起比較。

2. 取共同的 2011.00–2018.00 年代界面。2018 年芯在此區間的硫酸根庫存為 0.2188 mg/cm²，2020 年芯為 0.0874 mg/cm²，比值約 0.399。比較的是每單位面積保存的總質量。

3. 同層段銨根庫存比約 0.830。這種物種排序與各離子在晶粒及晶界中的分布、接觸融水後的移動性相容。應對每一種環境指標分別檢驗保存程度。

## 可以推到哪裡

兩支芯取自相鄰地點。這組對照支持融水淋洗，但精確區分原有空間差、離子下移與側向逕流，仍需要重複鑽孔或直接測量。

## 自己算一次

如果一層中的硫酸根峰移到同一比較區間的下一層，沒有溶質進出兩端，濃度峰與區間庫存會各自怎樣改變？

峰位和各層濃度可改變；把全部層的濃度按水當量加權後求和，區間庫存應保存。若連庫存也有差異，就要檢查邊界通量、起始空間差或定年誤差。

## 數值核對

381 筆作者剖面資料中，兩芯共同年代層的硫酸根庫存比為 0.39945，並重現擴展圖 3 的四個樣本數。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G06-003/check_firn.py

## 來源與查閱範圍

C. J. Huber, A. Eichler, E. Mattea, S. Brütsch, T. M. Jenk, J. Gabrieli, C. Barbante, M. Schwikowski. High-altitude glacier archives lost due to climate change-related melting (2024)。Nature Geoscience 研究短報。核對所採冰芯、共同年代及主要結論。
https://doi.org/10.1038/s41561-023-01366-1

C. J. Huber, A. Eichler, E. Mattea, S. Brütsch, T. M. Jenk, J. Gabrieli, C. Barbante, M. Schwikowski. High-altitude glacier archives lost due to climate change-related melting — published full text (2024)。作者期刊全文及擴展圖表，CC BY 4.0。逐段核對作者隸屬、方法、圖 2、擴展圖 3、取芯位置與融水機制的判讀邊界。
https://pmc.ncbi.nlm.nih.gov/articles/PMC10861377/

C. J. Huber, A. Eichler, E. Mattea, S. Brütsch, T. M. Jenk, J. Gabrieli, C. Barbante, M. Schwikowski. Grand Combin and Colle Gnifetti Ice Cores, European Alps, 2003–2021 Major Ion Concentration, d18O, and Temperature Data (2023)。NOAA/WDS Paleoclimatology 資料集。下載 GC18 與 GC20 兩份作者資料，核對欄位、深度單位、平滑方式、累積起始值與 381 筆紀錄。
https://doi.org/10.25921/03em-gx11

A. Eichler, M. Schwikowski, H. W. Gäggeler. Meltwater-induced relocation of chemical species in Alpine firn (2001)。Tellus B 原始觀測研究。核對研究區段的選擇性淋洗次序及銨根與硫酸根的差異。
https://doi.org/10.3402/tellusb.v53i2.16575

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G06-003
