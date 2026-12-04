# 若哈伯望遠鏡把鄰星的光算進造父變星，這個偏差要多大才足以解釋兩種 H₀ 估計？
類別: 參考資料
來源: https://doi.org/10.3847/2041-8213/ad1ddd
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-052
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-052/check.py
關鍵字: G09-052、約翰霍普金斯大學與太空望遠鏡科學研究所、造父變星、距離梯隊、SH0ES、哈伯張力
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

額外光會讓星變亮，使推算距離變短。但距離梯隊比較宿主和錨點，兩邊共有的零點會抵消。真正需要量的是兩邊受擁擠影響的差額。

## 研究與證據

Riess 等作者列約翰霍普金斯大學與太空望遠鏡科學研究所。NASA 公開對照兩部望遠鏡分離擁擠星場的影像。

Riess 等比較幾何錨點 NGC 4258 與五個超新星宿主的千餘顆造父變星，兩套距離模數的平均差約 −0.01±0.03 星等。

## 小郭逐步推理

1. 總通量增加，星等數值減小。 δm=−2.5 log₁₀(1+f)。

2. 對兩次 μ=5 log₁₀(D/10 pc) 相減再取反函數。 D₂/D₁=10^(Δμ/5)。

3. 0.03 星等對應約 1.39% 的距離變動。示例所需修正約 0.173 星等。

## 可以推到哪裡

作者針對特定隨距離增加的擁擠假說進行檢定。簡單星等比值無法重建其完整顯著度，也無法排除所有距離梯隊系統誤差。

## 自己算一次

距離模數增加 0.03 星等，距離增加百分之多少？

10^(0.03/5)−1 約為 1.39%，固定速度下 H₀ 會往相反方向變動。

## 數值核對

0.03 星等對應約 1.39% 的距離變動。示例所需修正約 0.173 星等。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-052/check.py

## 來源與查閱範圍

Adam G. Riess, Gagandeep S. Anand, Wenlong Yuan 等. JWST Observations Reject Unrecognized Crowding of Cepheid Photometry as an Explanation for the Hubble Tension at 8σ Confidence (2024)。The Astrophysical Journal Letters。正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。
https://doi.org/10.3847/2041-8213/ad1ddd

Adam G. Riess, Gagandeep S. Anand, Wenlong Yuan 等. JWST Observations Reject Unrecognized Crowding of Cepheid Photometry as an Explanation for the Hubble Tension at 8σ Confidence（作者稿） (2024)。arXiv 2401.04773v1，年份採首版。讀摘要、距離模數差分式與測光敏感度比較。另對照 Planck 基準模型結果。
https://arxiv.org/pdf/2401.04773v1

Planck Collaboration. Planck 2018 results. VI. Cosmological parameters (2020)。Astronomy & Astrophysics。核對篇名與書目，供比較相關方法及測量背景。
https://doi.org/10.1051/0004-6361/201833910

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-052
