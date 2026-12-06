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

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-040) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-040.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-040.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-040.vtt)

- 0:00 研究問題
- 0:20 研究證據
- 0:36 逐步推導
- 2:32 數值核對
- 2:58 證據限制
- 3:05 延伸研究
- 3:14 自我測驗
- 3:28 解答與來源

## 研究與證據

大阪大學量子情報・量子生命研究中心水上渉與東京大學、慶應義塾大學研究者共同提出演算法。

定理 1 對每一分量給均方誤差上界 ε²，計入態製備與逆操作查詢。

## 小郭逐步推理

1. 確認態的支撐

2. 算區塊內平方和

3. 再看查詢模型

## 公式與成立條件

1. 限制支撐

   Πηψ=ψ ⇒ ⟨O⟩=⟨ΠηOΠη⟩

   期望值只依賴支撐上的矩陣元。

   條件　精確扇區，這一步只談期望值

2. 計算維度

   dη=C(N,η)

   從 N 個二元模式挑 η 個佔據，完整空間則有 2ᴺ 態。

   條件　無其他對稱限制

3. 選擇投影

   nⱼ²=nⱼ

   二元佔據算子本徵值為零或一，且保持粒子數。

   條件　教學特例

4. 計算平方和

   Σⱼnⱼ²=η Iη

   每個基底向量恰有 η 個一，故扇區範數等於 η。

   條件　遍歷所有模式一次

5. 分離成本因子

   √(S_full/Sη)=√(N/η)

   完整空間最大總佔據為 N。對照定理時仍需保留對數項、精度與操作模型。

   條件　η 正，僅比較這一因子

6. 檢視同時保證

   Pr(maxⱼ∣誤差ⱼ∣≥t)≤M ε²/t²

   對平方誤差用 Markov，再用聯集界。逐項均方控制不自動等於高機率同時控制。

   條件　M 項且 t 正，不需獨立

## 未解與延伸問題

- 在有少量粒子數洩漏的態上，扇區替代造成的偏差何時超過 ε？（編者延伸）
- 把逆製備、容錯與讀出成本列入後，何種觀測量集合仍勝過直接分組量測？（編者延伸）

## 重算範圍

已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。

方法可利用已知對稱扇區調整成本分析，作者也研究費米子部分斷層。 下列可交換投影示例只驗算範數因子，並未實作作者演算法或展示量子優勢。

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

大阪大學. 対称性による量子測定アルゴリズムの加速を発見 - ResOU (2026)。校方研究說明。大阪大學量子情報・量子生命研究中心水上渉與東京大學、慶應義塾大學研究者共同提出演算法。
https://resou.osaka-u.ac.jp/ja/research/2026/20260227_5

Yuki Koizumi, Kaito Wada, Wataru Mizukami, Nobuyuki Yoshioka. arXiv 2505.00697 · 固定粒子數如何縮小多觀測量估計的成本界 (2025)。同篇作者稿。與主文同一研究，供定位公式與圖表。核對作者稿式 3 至 5、定理 1 的逐項均方誤差、態製備查詢模型及對稱扇區假設。
https://arxiv.org/pdf/2505.00697

W. J. Huggins 等. Nearly Optimal Quantum Algorithm for Estimating Multiple Expectation Values (2022)。延伸論文。對照多期望值量子梯度估計的查詢成本。
https://doi.org/10.1103/PhysRevLett.129.240501

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-040
