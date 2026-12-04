# 一個規則旋轉的星系盤，如何同時容許局部自重使氣體碎裂？
類別: 參考資料
來源: https://doi.org/10.1038/s41550-025-02592-w
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-029
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-029/check.py
關鍵字: G09-029、東京大學、宇宙葡萄、引力透鏡、Toomre不穩定性、JWST、ALMA
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

規則旋轉描寫平均流場。局部擾動還要比較自重、旋轉與壓力。作者估計的 Q 約 0.2–0.3，在薄氣體盤模型下有可快速成長的模態。

## 研究與證據

東京大學天文學教育研究中心的 Kotaro Kohno 與 Kazuhiro Shimasaku 參與跨國合作，運用引力透鏡、JWST 與 ALMA 研究同一星系。

紅移 6.072 的 Cosmic Grapes 經重建有至少 15 個緻密恆星形成區，冷氣體仍呈有序旋轉。

## 小郭逐步推理

1. 透鏡放大使原本混在一起的發光區能夠分開。

2. ALMA 的平滑速度場提供整體旋轉的資訊，局部壓縮則由色散關係檢驗。

3. 令 Q 跨過一，最小平方頻率隨之換號。

## 可以推到哪裡

線性理論能預測不穩定波長，實際團塊數還取決於冷卻、回饋、合併與解析度。

## 自己算一次

若 Q 原為 0.25，只把有效速度彌散翻倍，其餘固定，盤會穩定嗎？

Q 變為 0.50，仍有增長帶。要到臨界值需要四倍的初始彌散。

## 數值核對

從作者稿的 Q 範圍計算薄盤線性增長率

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-029/check.py

## 來源與查閱範圍

Seiji Fujimoto 等. Primordial rotating disk composed of at least 15 dense star-forming clumps at cosmic dawn (2025)。Nature Astronomy 原始研究。核對期刊摘要、作者稿摘要與校方說明。以下 Q 範圍採作者稿的薄盤估計。
https://doi.org/10.1038/s41550-025-02592-w

Seiji Fujimoto 等. Primordial Rotating Disk Composed of ≥15 Dense Star-Forming Clumps at Cosmic Dawn (2024)。同篇作者稿。核對源平面的團塊數量、半光半徑與 Toomre 參數估計。
https://arxiv.org/abs/2402.18543

P. Goldreich, D. Lynden-Bell. I. Gravitational Stability of Uniformly Rotating Disks (1965)。延伸論文。對照旋轉自重盤穩定性。下列為忽略垂向厚度的局部流體極限。
https://doi.org/10.1093/mnras/130.2.97

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-029
