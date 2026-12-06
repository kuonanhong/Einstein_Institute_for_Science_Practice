# 已知態只有兩個粒子時，為何不能直接用完整空間維度比宣稱量子加速？
類別: 參考資料
來源: https://doi.org/10.1103/4c6g-zx6c
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-040
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-040/check.py
關鍵字: G10-040、大阪大學、量子梯度估計、對稱性、費米子、查詢複雜度
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

八模式兩粒子的維度由 256 降至 28，但佔據投影平方和的平方根只由 √8 降至 √2。兩種數字描述不同成本。

## 研究與證據

大阪大學量子情報・量子生命研究中心水上渉與東京大學、慶應義塾大學研究者共同提出演算法。

定理 1 對每一分量給均方誤差上界 ε²，計入態製備與逆操作查詢。

## 小郭逐步推理

1. 確認態的支撐

2. 算區塊內平方和

3. 再看查詢模型

## 可以推到哪裡

可交換例子也能直接量測，不能憑範數比宣布硬體加速。

## 自己算一次

固定四粒子、十六模式時，單看平方根因子改善幾倍？

√(16/4)=2，完整查詢界仍要看其他因子。

## 數值核對

用自訂八模式兩粒子例子逐態枚舉，驗算定理 1 的範數因子。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-040/check.py

## 來源與查閱範圍

Yuki Koizumi, Kaito Wada, Wataru Mizukami, Nobuyuki Yoshioka. Faster Quantum Algorithm for Multiple Observables Estimation (2026)。Physical Review Letters 原始研究。核對作者稿式 3 至 5、定理 1 的逐項均方誤差、態製備查詢模型及對稱扇區假設。
https://doi.org/10.1103/4c6g-zx6c

Yuki Koizumi, Kaito Wada, Wataru Mizukami, Nobuyuki Yoshioka. arXiv 2505.00697 · 固定粒子數如何縮小多觀測量估計的成本界 (2025)。同篇作者稿。與主文同一研究，供定位公式與圖表。核對作者稿式 3 至 5、定理 1 的逐項均方誤差、態製備查詢模型及對稱扇區假設。
https://arxiv.org/pdf/2505.00697

W. J. Huggins 等. Nearly Optimal Quantum Algorithm for Estimating Multiple Expectation Values (2022)。延伸論文。對照多期望值量子梯度估計的查詢成本。
https://doi.org/10.1103/PhysRevLett.129.240501

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-040
