# CeRhSn 光譜如何檢驗散逸是否由溫度設定唯一時間尺度？
類別: 參考資料
來源: https://doi.org/10.1038/s41535-025-00797-w
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-036
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-036/check.py
關鍵字: G09-036、大阪大學、重費米子、近藤晶格、普朗克時間、光學電導、量子臨界
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

先扣除輕載子和帶間躍遷，再用熱能縮放頻率。作者稿中 a 軸的光譜乘以接近一次方的溫度後能疊合，c 軸缺少同樣的規律。

## 研究與證據

Shin-ichi Kimura 在大阪大學與廣島大學等合作，分別量測 CeRhSn 面內與面外偏振的光學響應。

作者稿在約 80 K 以下、電場沿 a 軸時看到動態尺度行為，圖 4 的最佳 α 約 1.02。

## 小郭逐步推理

1. 溫度翻倍時熱時間減半。

2. 要比同一尺度，光子能量也須翻倍。

3. 若 α=1.02，此時重載子電導應降到約 49.3%。

## 可以推到哪裡

尺度吻合仍容許不同微觀機制，不能單憑光譜估計糾纏熵。

## 自己算一次

20 K 時讀 4 meV，40 K 應讀哪個能量才有相同 x？

8 meV，因為 x 等於光子能量除以 kBT。

## 數值核對

核對熱時間與作者稿指數給出的固定尺度振幅比

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-036/check.py

## 來源與查閱範圍

Shin-ichi Kimura, Muhammad Frassetia Lubis, Hiroshi Watanabe, Yasuyuki Shimura, Toshiro Takabatake. Anisotropic non-Fermi liquid and dynamical Planckian scaling of a quasi-kagome Kondo lattice system (2025)。npj Quantum Materials 原始研究。核對作者稿圖 3、4 及尺度指數的擬合方式。指數與溫度範圍採所讀作者稿。
https://doi.org/10.1038/s41535-025-00797-w

Shin-ichi Kimura, Muhammad Frassetia Lubis, Hiroshi Watanabe, Yasuyuki Shimura, Toshiro Takabatake. Anisotropic Non-Fermi Liquid and Dynamical Planckian Scaling of a Quasi-Kagome Kondo Lattice System (2024)。同篇作者稿。核對重載子光譜的背景扣除、a 軸最佳指數與 c 軸對照。
https://arxiv.org/abs/2402.18176

S. A. Hartnoll, A. P. Mackenzie. Colloquium: Planckian dissipation in metals (2022)。延伸論文。比對普朗克散逸時間的定義及不同實驗中散射率的物理意義。
https://doi.org/10.1103/RevModPhys.94.041002

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-036
