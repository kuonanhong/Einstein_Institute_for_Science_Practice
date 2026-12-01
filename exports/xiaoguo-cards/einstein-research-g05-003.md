# 原子一直在流動，實驗為什麼仍能量出只有 1.2 Hz 寬的譜線？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-026-76017-1
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G05-003
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G05-003/check_rabi.py
關鍵字: G05-003、日本理化學研究所（RIKEN）先進光子研究中心／東京大學、光晶格鐘、Rabi 光譜、有限交互時間、頻率計量
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

速度穩定時，原子經過固定長度的區段，就相當於受到一次時長固定的激發。對這個系統，決定解析度的時間是每顆原子待在激發區的 0.75 秒。

## 研究與證據

五位作者皆列 RIKEN 先進光子研究中心時空工學研究團隊的隸屬。Koki Nishida、Ryoto Takeuchi、Shoichi Okaba 與 Hidetoshi Katori 亦列東京大學；Shigenori Tsuji 另列 JEOL。研究用移動光晶格輸送超冷 ⁸⁸Sr 原子，在一段固定空間啟用時鐘躍遷。

持續輸送原子時，圖 5 的時鐘譜半高全寬為 1.2 Hz。十二毫米的區段與 16 mm/s 的速度對應 0.750 s，矩形窗弱驅動預測 1.181191 Hz。

## 小郭逐步推理

1. 原子以 16 mm/s 流過長 12 mm 的磁場區。即使原子接連進入，每一顆都有相似的交互時間；沿運動方向看螢光，還能把空間條紋讀成 Rabi 振盪。

2. 在弱驅動、近似矩形的激發窗下，躍遷振幅是時間窗的傅立葉轉換，激發機率呈 sinc² 峰形。較長的交互時間使相近頻率累積更大的相位差，縮窄主峰。

3. 同一條窄線仍會整體平移。作者扣除運動都卜勒後，還需考慮磁場和輻射等項，已刊五項的中心位移和是 −9.6 Hz。

## 可以推到哪裡

結果是持續供應原子的開環光譜。本篇沒有直接測得整台閉環光鐘的長期準確度或穩定度。

## 自己算一次

沿用弱驅動、矩形激發窗模型，固定輸送速度而將探測區長度加倍，理想半高全寬如何變化？

交互時間由 0.75 s 加倍到 1.50 s。在弱驅動極限，半高全寬約為 0.886/τ，因此由約 1.18 Hz 減半到 0.59 Hz。

## 數值核對

由空間尺度與速度重算 0.750 s 及 1.181191 Hz 的 Fourier 寬度，並核對表 1 的非都卜勒頻移總和。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G05-003/check_rabi.py

## 來源與查閱範圍

Koki Nishida, Ryoto Takeuchi, Shigenori Tsuji, Shoichi Okaba, Hidetoshi Katori. Spatially defined Rabi spectroscopy for uninterrupted optical clock interrogation (2026)。Nature Communications 17, 7662。查核實驗對象、幾何尺寸與出版狀態。
https://doi.org/10.1038/s41467-026-76017-1

Koki Nishida 等. Spatially defined Rabi spectroscopy for uninterrupted optical clock interrogation — full text (2026)。正式原文全文鏡像。核讀圖 2、3、5、表 1，特別是磁混合、輸送修正、中心偏差與未納入之效應。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13448705/

Koki Nishida, Ryoto Takeuchi, Shigenori Tsuji, Shoichi Okaba, Hidetoshi Katori. Data for “Spatially defined Rabi spectroscopy for uninterrupted optical clock interrogation” (2026)。東京大學資料典藏。核對資料 DOI 與論文資料聲明，可定位作者影像、處理後資料和分析程式。此卡核算使用刊載參數。
https://doi.org/10.82337/1000014

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G05-003
