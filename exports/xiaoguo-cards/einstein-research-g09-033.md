# Mn₃Sn 的磁序在電流脈衝之後翻轉，怎麼判斷過程是否需要加熱到有序溫度以上？
類別: 參考資料
來源: https://doi.org/10.1038/s41563-025-02402-8
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-033
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-033/check.py
關鍵字: G09-033、東京大學、反鐵磁、Mn₃Sn、磁光克爾效應、焦耳熱、時間解析
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

要追蹤磁序在脈衝中是否消失，並獨立檢查峰溫能否到達有序溫度。東京團隊在不同驅動條件下看到兩條路徑。

## 研究與證據

東京大學 Ryo Shimano 團隊以時間解析磁光影像觀察多晶 Mn₃Sn 中的磁八極序切換。

團隊用磁光克爾成像追蹤多晶薄膜，施加的最短電流脈衝為 140 ps。

## 小郭逐步推理

1. 同一終態可由不同歷程產生。

2. 總焦耳能量一樣時，較長的脈衝仍有更多時間散熱。

3. 將磁光影像與熱鬆弛時間、儀器響應一起比較，才能估計切換時序。

## 可以推到哪裡

140 ps 指研究使用的短脈衝，材料內在極限仍待更快量測。

## 自己算一次

若脈衝寬度遠小於熱時間常數，峰溫升接近多少？

因 1−exp(−x) 約等於 x，峰溫升接近注入能量 E 除以熱容 C。

## 數值核對

以兩個假設脈寬檢查等能量脈衝的峰溫差

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-033/check.py

## 來源與查閱範圍

Kazuma Ogawa, Hanshen Tsai, Naotaka Yoshikawa, Takumi Matsuo, Yutaro Tsushima, Mihiro Asakura, Hanyi Peng, Takuya Matsuda, Tomoya Higo, Satoru Nakatsuji, Ryo Shimano. Ultrafast time-resolved observation of non-thermal current-induced switching in an antiferromagnetic Weyl semimetal (2025)。Nature Materials（2025 線上，2026 卷期） 原始研究。核對 Nature Materials 摘要、圖說、140 ps 驅動脈衝與兩種機制的判準。
https://doi.org/10.1038/s41563-025-02402-8

日本科學技術振興機構. 電流による反強磁性体の超高速磁化スイッチングを時間分解イメージング測定で可視化 (2025)。機構說明。比對時間解析量測與研究團隊對非熱切換的說明。
https://www.jst.go.jp/pr/announce/20251204-2/index.html

H. Tsai 等. Electrical manipulation of a topological antiferromagnetic state (2020)。延伸論文。對照先前電流操控 Mn₃Sn 磁序的研究，追問終態與時間歷程提供的不同資訊。
https://doi.org/10.1038/s41586-020-2211-2

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-033
