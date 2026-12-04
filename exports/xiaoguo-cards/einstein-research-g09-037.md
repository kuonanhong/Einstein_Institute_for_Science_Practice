# 十路原子光子實驗中，單路點擊機率低於 0.5%，如何回推出波導耦合效率？
類別: 參考資料
來源: https://doi.org/10.1364/OPTICA.588749
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-037
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-037/check.py
關鍵字: G09-037、大阪大學、中性原子、光子介面、波導、串擾、條件機率
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

實驗看到的是整條光路通過後的點擊。用作者給的典型校準，波導之外的成功率合計約 38.6%，所以波導耦合約為觀測點擊率的 2.59 倍。

## 研究與證據

大阪大學 Takashi Yamamoto 團隊與日本情報通信研究機構、濱松光子合作，將中性原子陣列的放光分配至積體波導。

研究在 32 路波導中展示 10 路耦合，期刊摘要報原子態與光子偏振相關可見度 0.87。

## 小郭逐步推理

1. 先用短偵測窗和背景率估計偶然點擊。

2. 把準備、激發、轉接和偵測效率相乘。

3. 將十路點擊率各除以 0.38592，可得約 0.29% 到 1.22%。十路逐項取到百分比小數一位，都與作者表 I 一致。

## 可以推到哪裡

十路點擊展示光學介面。計算遠端糾纏率還需傳輸損耗、符合條件及態驗證。

## 自己算一次

把同一背景率下的時間窗由 100 ns 加至 200 ns，稀有背景點擊會如何變化？

近似加倍，因為 rΔt 很小。訊號是否也加倍要看光子的抵達時間分布。

## 數值核對

依作者稿表 I 逐路回算十個耦合率，另估背景及假設獨立時的並行點擊機率

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-037/check.py

## 來源與查閱範圍

Yuya Maeda, Toshiki Kobayashi, Takuma Ueno, Kentaro Shibata, Shinichi Takenaka, Kazuki Ito, Yuma Fujiwara, Shigehito Miki, Hirotaka Terai, Tsuyoshi Kodama, Hideki Shimoi, Rikizo Ikuta, Makoto Yamashita, Shuta Nakajima, Takashi Yamamoto. Waveguide-array-based multiplexed photonic interface for an atom array (2026)。Optica 原始研究。核對期刊摘要及作者稿表 I、圖 3 附近的條件偵測機率、效率因子和串擾對照。
https://doi.org/10.1364/OPTICA.588749

Yuya Maeda, Toshiki Kobayashi, Takuma Ueno, Kentaro Shibata, Shinichi Takenaka, Kazuki Ito, Yuma Fujiwara, Shigehito Miki, Hirotaka Terai, Tsuyoshi Kodama, Hideki Shimoi, Rikizo Ikuta, Makoto Yamashita, Shuta Nakajima, Takashi Yamamoto. Waveguide-array-based multiplexed photonic interface for atom array (2025)。同篇作者稿。依表 I 附近數值回推波導耦合與背景，保留作者稿的版本。
https://arxiv.org/abs/2512.21533

NICT. A Multiplexed Quantum Photonic Interface for Neutral-Atom Quantum Computers (2026)。機構說明。核對合作分工、實際展示通道數與未來擴展目標。
https://v4-www1.nict.go.jp/en/press/2026/09/09-1.html

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-037
