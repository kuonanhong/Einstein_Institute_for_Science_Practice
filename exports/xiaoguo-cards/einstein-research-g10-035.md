# 資料明顯偏好增加寬線，是否也同樣精確地選出了發射盤外半徑？
類別: 參考資料
來源: https://doi.org/10.3847/2041-8213/ae796e
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-035
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-035/check.py
關鍵字: G10-035、大阪大學、XRISM、NGC4395、鐵線、模型選擇
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

資料對增加寬成分的支持遠大於對兩個指定外半徑的區分。先看每一列和誰比較，才能讀懂表中負差值。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-035) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-035.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-035.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-035.vtt)

- 0:00 研究問題
- 0:21 研究證據
- 0:35 逐步推導
- 2:14 數值核對
- 2:45 證據限制
- 2:52 延伸研究
- 3:01 自我測驗
- 3:15 解答與來源

## 研究與證據

大阪大學理學研究科川室太希等結合 XRISM 與 NuSTAR 研究 NGC 4395。

表 1 從 M2 加入 M4a 盤線後，資訊準則下降約 23.19。

## 小郭逐步推理

1. 逐箱建立概似

2. 按自由度恢復懲罰

3. 比較同維度分支

## 公式與成立條件

1. 計數概似

   C=2Σ[μ−y+y ln(y/μ)]

   從 Poisson 飽和模型扣除共同常數，零計數的對數項取極限零。

   條件　μ 正且能箱條件獨立

2. 數參數

   k=n−ν

   取 M0 三參數配 1942 自由度，推得 n=1945，再按各列反推 k。

   條件　採可重建表值的參數計數慣例

3. 加有限樣本項

   IC−C=2k+2k(k+1)/(1945−k−1)

   M4a 有九參數，修正約 0.093，能解釋表中小數。

   條件　同一資料集，n 大於 k+1

4. 沿父節點比較

   ΔIC₄ₐ=2014.38−2037.57

   M4a 與 M3 都從 M2 分出，不能把相鄰列依序相減。

   條件　使用印刷精度

5. 比較同維度盤線

   IC₄ᵦ−IC₄ₐ=1997.07−1996.29

   懲罰完全消去。相對支持指標 exp(−0.78/2) 約 0.68，兩者仍接近。

   條件　僅比較這兩個候選，指標非後驗機率

## 未解與延伸問題

- 若讓盤傾角與連續譜斜率跨時間段部分共享，紅翼變化是否仍需要可變內半徑？（編者延伸）
- 以無寬線的 Poisson 合成譜重做模型搜尋，最佳改善量的尾端分布如何？（編者延伸）

## 重算範圍

已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。

固定外半徑為 200 與 1000 重力半徑的 M4a、M4b 只差約 0.78。作者另分析內盤隨時間改變。 平均譜核算無法重建分段發射史。

## 可以推到哪裡

資訊準則排序不能替代半徑可信區間或時間變化檢定。

## 自己算一次

為何 M4a 和 M4b 可直接比 C？

兩者使用相同資料及相同自由參數數，懲罰項抵銷。

## 數值核對

由表 1 十列 C 與自由度重算資訊準則，逐列比對刊列值。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-035/check.py

## 來源與查閱範圍

Taiki Kawamuro, Satoshi Yamada, Hirofumi Noda, Yoshiyuki Inoue 等. XRISM Time-resolved Fe Kα Spectroscopy of NGC 4395: Time-variable Inner-disk Emission (2026)。The Astrophysical Journal Letters 原始研究。核對作者稿表 1 時間平均譜的父模型、自由度、C 值及資訊準則，另讀時間分段解釋。
https://doi.org/10.3847/2041-8213/ae796e

大阪大學. ＼銀河の“最深部”の動きをX線で追う！／ ブラックホール時空に振り回される物質たち - ResOU (2026)。校方研究說明。大阪大學理學研究科川室太希等結合 XRISM 與 NuSTAR 研究 NGC 4395。
https://resou.osaka-u.ac.jp/ja/research/2026/20260709_1

Taiki Kawamuro, Satoshi Yamada, Hirofumi Noda, Yoshiyuki Inoue 等. arXiv 2606.21180 · 黑洞鐵線紅翼需要哪一種光譜模型 (2026)。同篇作者稿。與主文同一研究，供定位公式與圖表。核對作者稿表 1 時間平均譜的父模型、自由度、C 值及資訊準則，另讀時間分段解釋。
https://arxiv.org/pdf/2606.21180

W. Cash. Parameter estimation in astronomy through application of the likelihood ratio (1979)。延伸論文。連結稀疏光子計數的 Poisson 概似。
https://doi.org/10.1086/156922

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-035
