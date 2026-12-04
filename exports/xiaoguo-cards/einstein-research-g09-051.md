# 聲學角尺度的相對誤差只有約 0.03%，為什麼 H₀ 的相對誤差大得多？
類別: 參考資料
來源: https://doi.org/10.1051/0004-6361/201833910
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-051
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-051/check.py
關鍵字: G09-051、劍橋大學參與的 Planck 國際合作組、Planck、宇宙微波背景、聲學尺度、哈伯常數
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

天空中的角度固定的是一把標準尺與距離的比值。尺長受早期膨脹和聲速控制，距離又積分了後期膨脹史。不同參數組合可以給出幾乎相同的角度。

## 研究與證據

劍橋大學典藏收錄本篇，合作組署名包含劍橋大學研究人員。參數來自整個 Planck 合作組。

Planck 報告 100θ*=1.0411±0.0003。在基準平坦 ΛCDM 模型下，推得 H₀=67.4±0.5 km/s/Mpc 與 Ωm=0.315±0.007。

## 小郭逐步推理

1. 用紅移取代時間後，積分給出復合前累積的共動聲程。 rₛ(z*)=∫[z*,∞] cₛ(z)/H(z) dz。

2. 兩項長度採同一座標約定，尺度因子相消，得到弧度。 θ*=rₛ/Dᴹ。

3. 重算 ℓA 約 301.76。角尺度與 H₀ 的相對誤差分別約 0.0288% 和 0.742%。

## 可以推到哪裡

放寬曲率或改變復合前膨脹史會改變參數退化。聲學尺度本身不能決定所有宇宙學參數。

## 自己算一次

若 rₛ 縮短 4% 而 θ* 固定，Dᴹ 要怎麼變？

Dᴹ 也縮短 4%。若要進一步換成 H₀，須指定其餘膨脹參數。

## 數值核對

重算 ℓA 約 301.76。角尺度與 H₀ 的相對誤差分別約 0.0288% 和 0.742%。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-051/check.py

## 來源與查閱範圍

Planck Collaboration. Planck 2018 results. VI. Cosmological parameters (2020)。Astronomy & Astrophysics。正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。
https://doi.org/10.1051/0004-6361/201833910

Planck Collaboration. Planck 2018 results. VI. Cosmological parameters（作者稿） (2018)。arXiv 1807.06209v4，年份採首版。閱讀摘要、基準 ΛCDM 參數表與聲學尺度討論，核對 θ* 與晚期推論所用假設。
https://arxiv.org/pdf/1807.06209v4

Adam G. Riess, Wenlong Yuan, Lucas M. Macri 等. A Comprehensive Measurement of the Local Value of the Hubble Constant with 1 km s −1 Mpc −1 Uncertainty from the Hubble Space Telescope and the SH0ES Team (2022)。The Astrophysical Journal Letters。核對篇名與書目，供比較相關方法及測量背景。
https://doi.org/10.3847/2041-8213/ac5c5b

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-051
