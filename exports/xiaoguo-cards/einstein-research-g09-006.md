# 精細度接近六千萬的毫米波腔，能量衰減到 1/e 之前往返幾次？
類別: 參考資料
來源: https://doi.org/10.1103/4b8v-qdcj
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-006
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-006/check.py
關鍵字: G09-006、史丹佛大學、SLAC 與 Jefferson Lab、毫米波、共振腔、精細度、衰盪光譜、模態混合
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

往返次數約等於精細度除以 2π。史丹佛團隊圖四的指定模態約為 953 萬圈。

## 研究與證據

期刊列 Tony Zhang、Monika Schleier-Smith 等的史丹佛物理系及 SLAC 隸屬，亦列應用物理系與 Jefferson Lab 合作者。

期刊摘要報告 1 K 時精細度 5.8(1)×10⁷，橫向光學數值孔徑 0.56。

## 小郭逐步推理

1. 功率線寬是能量衰減率除以 2π。

2. 55.1 Hz 對應約 2.89 毫秒。

3. 再乘每秒往返次數，就得到精細度除以 2π。

## 可以推到哪裡

這是單模能量衰減尺度，個別光子的離腔時間有分布。

## 自己算一次

將場振幅衰減到 1/e，需要幾倍的能量時間常數？

兩倍，因為能量正比於振幅絕對值平方。

## 數值核對

核算作者稿圖四的能量壽命 2.89 ms、品質因子約 1.71×10⁹ 與約 953 萬次往返。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-006/check.py

## 來源與查閱範圍

Tony Zhang, Michelle Wu, Sam R. Cohen, Lin Xin, Debadri Das, Kevin K.S. Multani, Nolan Peard, Anne-Marie Valente-Feliciano, Paul B. Welander, Amir H. Safavi-Naeini, Emilio A. Nanni, Monika Schleier-Smith. Optically accessible high-finesse millimeter-wave resonator for cavity quantum electrodynamics with atom arrays (2025)。Physical Review Applied 24, L041001。核對作者隸屬、1 K 精細度與數值孔徑。
https://doi.org/10.1103/4b8v-qdcj

Tony Zhang 等. Optically accessible high-finesse millimeter-wave resonator for cavity quantum electrodynamics with atom arrays (2025)。作者稿 v1。核對圖四的指定模態、溫度、線寬及精細度。
https://arxiv.org/html/2506.05804v1

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-006
