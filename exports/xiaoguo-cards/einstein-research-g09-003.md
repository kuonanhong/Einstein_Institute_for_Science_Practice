# 「31 個區域到 2040 年升溫兩度」等於有 91% 機率嗎？
類別: 參考資料
來源: https://doi.org/10.1088/1748-9326/ad91ca
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-003
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-003/check.py
關鍵字: G09-003、史丹佛大學、科羅拉多州立大學與蘇黎世聯邦理工學院、區域暖化、CMIP6、遷移學習、SSP3-7.0、首次越界
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

31/34 描述有多少區域的預測中央年份落在期限內。要估機率，還需每區年份的分布與相依性。

## 研究與證據

Barnes、Diffenbaugh、Seneviratne 合作研究，作者程式庫及校方訪談均列 Diffenbaugh 所屬的史丹佛團隊。

以 2023 觀測異常為輸入，可做遷移學習的區域之 1.5 °C 中央估計都在 2040 年或以前。

## 小郭逐步推理

1. 先用區域暖化序列定義越界年。

2. 研究用 2023 年異常場評估距門檻的時間。

3. 到 2040 年相隔 17 年，34 區中有 31 區的兩度中央估計在期限內。

## 可以推到哪裡

排放情境、基準期與可用區域都會改變解讀。

## 自己算一次

能由 31/34 推算受影響土地面積嗎？

還要知道各區面積及遮罩。直接相除給每區相同權重。

## 數值核對

核對摘要的 31/34=91.18% 及 17 年跨度，另用合成序列示範時間平滑如何改變越界年。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-003/check.py

## 來源與查閱範圍

Elizabeth A Barnes, Noah S Diffenbaugh, Sonia I Seneviratne. Combining climate models and observations to predict the time remaining until regional warming thresholds are reached (2025)。Environmental Research Letters（2024-12-10 線上，2025 年卷期）。核對摘要中 2023 起點、31/34 與方法中的 CMIP6 情境。
https://doi.org/10.1088/1748-9326/ad91ca

Stanford Report. AI predicts Earth’s peak warming (2024)。校方訪談。讀文中第二篇區域研究，與全球單年峰值研究分開。
https://news.stanford.edu/stories/2024/12/ai-predicts-earths-peak-warming

Elizabeth A. Barnes. paper_regional_thresholds_erl2024 (2024)。作者程式庫，年份依下列固定典藏。查讀研究團隊、資料處理、訓練入口及環境說明。
https://github.com/eabarnes1010/paper_regional_thresholds_erl2024

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-003
