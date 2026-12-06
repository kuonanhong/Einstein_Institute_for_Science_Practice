# 兩束微中子都接近第一次振盪極大，為何合併仍能增加資訊？
類別: 參考資料
來源: https://doi.org/10.1038/s41586-025-09599-3
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-028
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-028/check.py
關鍵字: G10-028、東京大學、微中子、T2K、NOvA、質量排序
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

兩束流的真空相位相近，物質項相對強度卻相差約三倍。共同擬合因此能削弱部分相位與排序的混淆。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-028) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-028.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-028.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-028.vtt)

- 0:00 研究問題
- 0:24 研究證據
- 0:40 逐步推導
- 2:13 數值核對
- 2:39 證據限制
- 2:47 延伸研究
- 2:57 自我測驗
- 3:10 解答與來源

## 研究與證據

東京大學宇宙線研究所參與 T2K 與超級神岡，聯合結果同時使用美國 NOvA。

聯合分析在正常與反轉排序下分別給出約 +2.43×10⁻³ 與 −2.48×10⁻³ eV² 的 Δm²₃₂。

## 小郭逐步推理

1. 先看 L/E

2. 再看電子密度乘能量

3. 分排序報告 CP 區間

## 公式與成立條件

1. 寫出傳播子

   S=U diag(exp(−i mⱼ²L/2E)) U†

   相同的整體相位不影響機率，只剩質量平方差。

   條件　超相對論真空傳播

2. 抽出大氣尺度

   Pμμ≈1−4s(1−s)sin²Δ₃₂

   令 s=∣Uμ3∣² 並合併兩個較近本徵值，可直接尋找消失谷。

   條件　捨棄太陽尺度，僅作定位

3. 定位第一次極值

   E*=2×1.267 ∣Δm²₃₂∣L/π

   用各排序條件峰值代入，先檢查束流覆蓋，再談出現通道。

   條件　單能且忽略物質修正

4. 補入前向散射

   2EH=U M² U†+diag(a,0,0)

   反粒子同時使 U 共軛和 a 變號。固定 L/E 仍可改變 a/Δm²。

   條件　電子密度近似常數，使用自然單位

5. 聯合消去干擾量

   ℒ=∏ₑᵦ Pois(nₑᵦ;μₑᵦ(δ,排序,η)) × C(η)

   對共同干擾量只加一次約束，分排序掃描 δ 才能區分物質與 CP 效應。

   條件　在指定參數後各箱獨立，示意概似

## 未解與延伸問題

- 讓核反應截面的共享參數從完全相關連續變到獨立，哪一組能量箱最改變相位區間？（編者延伸）
- 若用真實地殼密度剖面取代均勻密度，兩個排序橢圓的最小間距能改變多少？（編者延伸）

## 重算範圍

已完成的部分為上列數值核算。下列步驟是從研究資料進一步複核的設計。

資料沒有強烈選定排序，反轉排序下對 CP 守恆的排斥較強。 結論依排序與三味假設，不能當作無條件發現。

## 可以推到哪裡

單能極值只定位振盪尺度，缺少譜形與截面就不能重建相位後驗。

## 自己算一次

若 L 和 E 同時加倍，哪些項會改變？

真空相位不變，固定密度的 a 加倍，完整出現機率可改變。

## 數值核對

用兩種排序的中心值與兩條基線核算第一次真空極值能量。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-028/check.py

## 來源與查閱範圍

T2K Collaboration, NOvA Collaboration. Joint neutrino oscillation analysis from the T2K and NOvA experiments (2025)。Nature 原始研究。核對摘要的兩個質量排序條件解、實驗基線及圖 1 雙事件平面。
https://doi.org/10.1038/s41586-025-09599-3

東京大學. T2K 與 NOvA 首次聯合分析（東京大學宇宙線研究所） (2025)。校方研究說明。東京大學宇宙線研究所參與 T2K 與超級神岡，聯合結果同時使用美國 NOvA。
https://www.icrr.u-tokyo.ac.jp/en/news/17245/

T2K Collaboration, NOvA Collaboration. arXiv 2510.19888 · 兩條長基線如何拆解微中子的物質效應與 CP 相位 (2025)。同篇作者稿。與主文同一研究，供定位公式與圖表。核對摘要的兩個質量排序條件解、實驗基線及圖 1 雙事件平面。
https://arxiv.org/pdf/2510.19888

T2K Collaboration. Constraint on the matter–antimatter symmetry-violating phase in neutrino oscillations (2020)。延伸論文。比較單一實驗限制 CP 相位時的排序依賴。
https://doi.org/10.1038/s41586-020-2177-0

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-028
