# 夜裡朝天散熱也能發電，為何把熱電元件做得更導熱未必有利？
類別: 參考資料
來源: https://doi.org/10.1016/j.xcrp.2024.102362
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-004
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-004/check.py
關鍵字: G09-004、史丹佛大學電機研究團隊、夜間發電、輻射冷卻、熱電轉換、熱阻匹配
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

暖端熱流增大同時會抬高冷端溫度。電壓依靠溫差，冷面可能因此失去優勢。

## 研究與證據

Shanhui Fan 的史丹佛研究室將此文列為 2025 年第 752 號成果。前期熱電研究亦列 Ginzton Laboratory。

研究報告夜間持續功率密度達 350 mW/m²。

## 小郭逐步推理

1. 天空提供向外散熱通道。

2. 固定溫差下，負載等於內阻時外部得到最大功率。

3. 研究報告每平方公尺 0.350 瓦，較高的約 1 瓦另有高於環境的熱源。

## 可以推到哪裡

整夜能量還需積分天候與溫度隨時間的變化。

## 自己算一次

內阻、負載和 Seebeck 係數固定，溫差從 4 K 降到 2 K，功率剩多少？

電流減半，功率剩四分之一。

## 數值核對

用無因次負載掃描核對匹配點。若維持 350 mW/m² 十小時，條件能量為 3.50 Wh/m²。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-004/check.py

## 來源與查閱範圍

Sid Assawaworrarit, Ming Zhou, Lingling Fan, Shanhui Fan. Nighttime electric power generation at a density of 350 mW/m² via radiative cooling (2025)。Cell Reports Physical Science 6, 102362。讀出版摘要的兩種熱源與實測功率。
https://doi.org/10.1016/j.xcrp.2024.102362

Zunaid Omair 等. Radiative-cooling-based nighttime electricity generation with power density exceeding 100 mW/m² (2022)。iScience。查讀早期熱電實驗、熱流與面積設計。
https://doi.org/10.1016/j.isci.2022.104858

Lingling Fan, Wei Li, Weiliang Jin, Meir Orenstein, Shanhui Fan. Maximal nighttime electrical power generation via optimal radiative cooling (2020)。Optics Express。對照光譜與熱電耦合的理論最適化。
https://doi.org/10.1364/OE.397714

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-004
