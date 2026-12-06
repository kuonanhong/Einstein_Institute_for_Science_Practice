# 能把 0.1 W 套到所有頻帶嗎？
類別: 參考資料
來源: https://doi.org/10.3847/2515-5172/ae3083
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-026
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-026/check.py
關鍵字: G10-026、加州大學柏克萊分校、星際彗星、3I/ATLAS、射電天文、非偵測上限
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

接收雜訊和效率都影響門檻，應逐頻帶列出可達功率。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-026) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-026.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-026.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-026.vtt)

- 0:00 研究問題
- 0:23 研究證據
- 0:42 逐步推導
- 2:18 數值核對
- 2:36 證據限制
- 2:41 延伸研究
- 2:49 自我測驗
- 3:01 解答與來源

## 研究與證據

柏克萊 Breakthrough Listen 團隊公開 Green Bank 觀測報告及各頻段資料。

天區交替篩選後有九個事件，作者檢視後均歸於射頻干擾。

## 小郭逐步推理

1. 以每次 300 秒和兩個偏振估計熱雜訊。

2. 把未解析窄線的頻道平均乘回頻寬，再用 1.8 天文單位換算功率。

3. 即使效率為一，原文接收雜訊範圍仍對應約 0.100 至 0.149 W。

## 公式與成立條件

1. 求頻道雜訊

   σ=S系/√(nτΔν)

   獨立時間和偏振樣本的平均降低熱雜訊。

   條件　白雜訊近似。

2. 轉成線積分

   F線=qσΔν/β

   未解析線被整個頻道平均，須乘回頻道寬。

   條件　β 包含頻率漂移損失。

3. 消去假設線寬

   S線=F線/δν線，P=4πd²S線δν線×10⁻²⁶

   只要線未解析，換成積分功率後假設線寬相消。

   條件　1 Jy=10⁻²⁶ W m⁻² Hz⁻¹。

4. 代入原文

   q=16，n=2，τ=300 s，Δν=2.8 Hz

   每次指向單獨計時，不能把鄰近天區的時間也算進目標積分。

   條件　依作者式一。

5. 檢查頻帶落差

   d=1.8 au，S系=10–15 Jy ⇒ P≈0.100–0.149 W

   摘要的 0.1 W 對應較靈敏端，若 β 小於一，門檻按 1/β 增加。

   條件　以 β=1 作理想核算。

## 未解與延伸問題

- 逐頻帶估計實際雜訊後，有多少有效頻寬達到摘要所列量級？（編者延伸）
- 若把間歇性納入時窗模型，單次訪問對重複短暫天文訊號的涵蓋率是多少？（編者延伸）

## 重算範圍

已按式一與二核算理想效率下的功率範圍。未重跑公開頻譜搜尋。

報告以約 0.1 W 表達連續窄線的等效功率限制。 間歇、寬頻或衰減嚴重的訊號需另算。

## 可以推到哪裡

沒有候選只限制本次觀測可見的訊號。

## 自己算一次

其他條件不變，積分時間變四倍呢？

熱雜訊主導時功率門檻減半。

## 數值核對

已按式一與二核算理想效率下的功率範圍。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-026/check.py

## 來源與查閱範圍

Ben Jacobson-Bell, Steve Croft 等. Breakthrough Listen Observations of 3I/ATLAS with the Green Bank Telescope at 1–12 GHz (2025)。Research Notes of the AAS 期刊論文。讀 2025 年十二月十八日觀測的非偵測結論。
https://doi.org/10.3847/2515-5172/ae3083

UC Berkeley. Breakthrough Listen observations of interstellar object 3I/ATLAS (2025)。機構研究介紹。核對望遠鏡、頻帶和公開掃描編號。
https://seti.berkeley.edu/atlas/

Ben Jacobson-Bell, Steve Croft 等. Breakthrough Listen Observations of 3I/ATLAS with the Green Bank Telescope at 1–12 GHz (2025)。柏克萊典藏作者稿。查式一、二與圖一，分開候選數和靈敏度。
https://seti.berkeley.edu/atlas/Breakthrough_Listen_Observations_of_3I_Atlas_with_the_GBT.pdf

Breakthrough Listen. Green Bank Telescope observations of 3I/ATLAS (2025)。公開觀測檔案目錄。對照計畫頁挑選 L、S、C、X 各頻段的六次掃描。
https://bldata.berkeley.edu/ATLAS/GB_ATLAS/

Ben Jacobson-Bell, Steve Croft 等. Breakthrough Listen Observations of 3I/ATLAS with the Green Bank Telescope at 1–12 GHz (2025)。作者稿索引。供核對稿次，與典藏報告屬同一研究。
https://arxiv.org/abs/2512.19763

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-026
