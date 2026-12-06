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

## 研究與證據

柏克萊 Breakthrough Listen 團隊公開 Green Bank 觀測報告及各頻段資料。

天區交替篩選後有九個事件，作者檢視後均歸於射頻干擾。

## 小郭逐步推理

1. 以每次 300 秒和兩個偏振估計熱雜訊。

2. 把未解析窄線的頻道平均乘回頻寬，再用 1.8 天文單位換算功率。

3. 即使效率為一，原文接收雜訊範圍仍對應約 0.100 至 0.149 W。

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

Ben Jacobson-Bell, Steve Croft 等. Breakthrough Listen Observations of 3I/ATLAS with the Green Bank Telescope at 1–12 GHz (2025)。柏克萊典藏作者稿。查式一、二與圖一，分開候選數和靈敏度。
https://seti.berkeley.edu/atlas/Breakthrough_Listen_Observations_of_3I_Atlas_with_the_GBT.pdf

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-026
