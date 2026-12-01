# CUORE 在指定能區量到 3,504 個事件，為什麼仍只能說衰變半衰期超過 3.5×10²⁵ 年？
類別: 參考資料
來源: https://doi.org/10.1126/science.adp6474
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G06-002
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G06-002/check_posterior.py
關鍵字: G06-002、義大利國家核物理研究所（INFN）／CUORE 合作團隊、CUORE、碲-130、無微中子雙貝塔衰變、半衰期、貝氏可信界限
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

3,504 是整個擬合能區內的總數。要把事件歸因於無微中子雙貝塔衰變，還要看到 2527.5 keV 附近有超過本底模型的峰。資料容許的訊號率給出半衰期下限。

## 研究與證據

CUORE 設於 INFN 大薩索國家實驗室。合著者 Carlo Bucci 任職該實驗室，並列為這次公開資料的作者之一。物理結果由跨國 CUORE 合作團隊發表。

合作組在約 2 噸年 TeO₂ 曝露下給出碲-130 無微中子雙貝塔衰變半衰期 T₁/₂>3.5×10²⁵ 年的 90% 貝氏可信下限。

## 小郭逐步推理

1. 一般輻射本底和鈷-60 的雙光子和峰也落在該能區。能量位置不同，同一事件對假設訊號峰的支持程度就不同。

2. 作者把各晶體、各時段的響應及效率帶入統計模型。在公開的衰變率後驗中，把從零起算的機率加到 90%，得到約 1.995×10⁻²⁶／年。

3. 半衰期是 ln(2) 除以衰變率。這個上限反轉為約 3.475×10²⁵ 年的下限。它是依本次資料、先驗與模型取得的單側可信界限。

## 可以推到哪裡

圖表核算使用作者的後驗。用 3,504 除以曝露量會混入本底，也無法取代逐事件分析。由半衰期推算微中子質量，還要指定衰變機制及核矩陣元素。

## 自己算一次

若在相同可信度下，下一次得到的衰變率上界恰好減半，半衰期下界怎麼變？

下界加倍。用本次未取整下界作起點會從約 3.47×10²⁵ 年變成 6.95×10²⁵ 年；這個算例只指定率的變化，未假設單靠加倍觀測時間即可做到。

## 數值核對

由已發布 44 個能量箱重算 3,504 件，再從 5,000 格後驗求得 90% 率分位 1.994887×10⁻²⁶／年與半衰期下限 3.474618×10²⁵ 年。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G06-002/check_posterior.py

## 來源與查閱範圍

D. Q. Adams, CUORE Collaboration. Constraints on lepton number violation with the 2 tonne · year CUORE dataset (2025)。Science 390, 1029–1032。核對期刊版本與作者最終稿的 90% 半衰期界限。
https://doi.org/10.1126/science.adp6474

CUORE Collaboration. Constraints on Lepton Number Violation with the 2 tonne·yr CUORE Dataset (2025)。作者最終稿 v2，2025-10-17，含補充資料。查閱圖 4、圖 S4、式 S6–S7、事件篩選與背景模型；取最終版本的 3.5×10²⁵ 年。
https://arxiv.org/html/2404.04453v2

Pranava Teja Surukuchi, Carlo Bucci, Krystal Alfonso, Alice Campani. Constraints on Lepton Number Violation with the 2 tonne·yr CUORE data set (2025)。Zenodo 固定版本，CC BY 4.0。下載原始 ZIP 核對 MD5，由 fig4_ROIfit.C 及 figS4_postDistr2.C 的 TH1D 箱值重算兩項結果。
https://doi.org/10.5281/zenodo.15742646

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G06-002
