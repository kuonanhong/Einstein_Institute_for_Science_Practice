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

## 研究與證據

大阪大學理學研究科川室太希等結合 XRISM 與 NuSTAR 研究 NGC 4395。

表 1 從 M2 加入 M4a 盤線後，資訊準則下降約 23.19。

## 小郭逐步推理

1. 逐箱建立概似

2. 按自由度恢復懲罰

3. 比較同維度分支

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

Taiki Kawamuro, Satoshi Yamada, Hirofumi Noda, Yoshiyuki Inoue 等. arXiv 2606.21180 · 黑洞鐵線紅翼需要哪一種光譜模型 (2026)。同篇作者稿。與主文同一研究，供定位公式與圖表。核對作者稿表 1 時間平均譜的父模型、自由度、C 值及資訊準則，另讀時間分段解釋。
https://arxiv.org/pdf/2606.21180

W. Cash. Parameter estimation in astronomy through application of the likelihood ratio (1979)。延伸論文。連結稀疏光子計數的 Poisson 概似。
https://doi.org/10.1086/156922

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-035
