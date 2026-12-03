# 韋伯量到 TRAPPIST-1 b 日面約 500 K，能據此判定它完全沒有大氣嗎？
類別: 參考資料
來源: https://doi.org/10.1038/s41586-023-05951-7
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G08-001
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G08-001/check_eclipse.py
關鍵字: G08-001、美國 NASA 艾姆斯研究中心與 JWST 觀測團隊、TRAPPIST-1 b、次食、韋伯太空望遠鏡、JWST、系外行星大氣、亮溫、相位曲線
消化日期: 2026-12-03
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

次食量出受光面在特定波段有多亮。約 500 K 與熱量留在日面的暗色岩面相容，但兩個波段也曾容許帶高空氣膠的大氣解釋。後續相位曲線顯示夜面很暗，更能限制把熱有效帶到夜面的模式。

## 研究與證據

首位作者 Thomas P. Greene 署名美國 NASA 艾姆斯研究中心，領銜 JWST GTO 1177 的 15 μm 觀測。後續兩波段研究由 Elsa Ducrot 等人執行，相位曲線由 Michaël Gillon 等人分析。

2023 年五次 15 μm 次食合計採用 861±99 ppm，對應約 2.229 μJy 的日面通量與 503 K 亮溫。獨立重算通量為 2.2291 μJy，以指定幾何常數反演得 501.31 K。

## 小郭逐步推理

1. 行星走到恆星後方，行星的光消失。NASA 艾姆斯團隊用同五次次食做兩種擬合，得到 899 與 823 ppm。取平均 861 ppm，再乘恆星通量 2.589 mJy，得到 2.229 μJy 的行星日面通量。

2. 配合角面積反演普朗克定律，得到約 501 K 的 15 μm 亮溫。用公開的 1,425 筆 12.8 μm 光度重算另一個波段，得到 452.40 ppm，與原文 452 ppm 接近。單一溫度不能決定兩個波段的發射率或氣體光學厚度。

3. 沿軌道觀測時能分別看日面與夜面。2026 年研究得到日面 490±17 K，夜面亮度沒有顯著偵測，最亮位置也沒有顯著偏移。會高效均溫的厚大氣因此較難與資料相容。

## 可以推到哪裡

所有溫度與限制都要註明波段。夜面訊號未達顯著不能當作零溫或真空。對比其他岩面與薄大氣時，仍需地表發射率與大氣傳熱模型。

## 自己算一次

同五次次食的兩種擬合差了 76 ppm。若較大的隨機誤差是 91 ppm，依 Greene 團隊的做法，這次採用的總誤差約多少？

方法間半差是 38 ppm。與 91 ppm 以平方和開根號合成，得到 98.62 ppm，四捨五入為 99 ppm。兩種擬合共用觀測，不能當成又觀測了五次。

## 數值核對

重得 861±99 ppm 與 2.2291 μJy。對 3,238 筆去趨勢光度重擬合，12.8 與 15 μm 深度分別為 452.40、860.67 ppm，較十次觀測的聯合解高 0.40、85.67 ppm。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G08-001/check_eclipse.py

## 來源與查閱範圍

Thomas P. Greene, Taylor J. Bell, Elsa Ducrot, Achrène Dyrek, Pierre-Olivier Lagage, Jonathan J. Fortney. Thermal emission from the Earth-sized exoplanet TRAPPIST-1 b using JWST (2023)。Nature 618, 39–42。對讀 NASA 保存的接受稿與期刊書目，核對五次觀測、兩套聯合擬合、誤差預算、恆星通量及亮溫換算。
https://doi.org/10.1038/s41586-023-05951-7

Elsa Ducrot, Pierre-Olivier Lagage, Michiel Min 等. Combined analysis of the 12.8 and 15 μm JWST/MIRI eclipse observations of TRAPPIST-1 b (2025)。Nature Astronomy 9, 358–369（2024 年 12 月線上發表）。核對圖 1、不同資料處理與十次觀測的共同擬合、兩種表面與大氣解釋。
https://doi.org/10.1038/s41550-024-02428-z

Elsa Ducrot. Products of “Combined analysis of the 12.8 and 15 μm JWST/MIRI eclipse observations of TRAPPIST-1 b” (2024)。Zenodo 13385020，CC BY 4.0。下載圖 1a、1b 的未分箱光變，逐檔比對 Zenodo MD5，保留作者的 phase、relative_flux 與 err_relative_flux。
https://zenodo.org/records/13385020

Michaël Gillon, Elsa Ducrot, Taylor J. Bell 等. No thick atmosphere around TRAPPIST-1 b and c from JWST thermal phase curves (2026)。Nature Astronomy 10, 674–694。核對 15 μm 的日面亮溫、夜面訊號與峰值相位，並讀取大氣模式對熱輸運與氣膠高度的依賴。
https://doi.org/10.1038/s41550-026-02806-9

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G08-001
