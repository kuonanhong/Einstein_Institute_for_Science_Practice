# 92% 的靈敏度能保證九成警報都是真的嗎？
類別: 參考資料
來源: https://doi.org/10.1038/s41586-026-11115-0
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-018
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-018/check.py
關鍵字: G10-018、史丹佛大學、甲烷、遙測、單盲試驗、選擇偏差
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

警報可信度還依賴排放盛行率與空白誤報率。

## 研究與證據

Reuland 等的史丹佛團隊設計亞利桑那單盲試驗，分開計量排放與團隊判讀。

試驗含 481 次排放和 265 次空白。

## 小郭逐步推理

1. GHGSat 有 107 筆，其中 60 筆可判。

2. 可判且確有排放的 51 筆中命中 47 筆，空白 9 筆中誤報 1 筆。

3. 若兩條件率不變而可判樣本中僅 1% 真有排放，警報中約 7.7% 為真。

## 可以推到哪裡

雲遮可能同時改變可判率和樣本分布。

## 自己算一次

哪個欄位不能直接併到 FN？

雲遮，因其中可能含空白且沒有判讀。

## 數值核對

已從圖二工作表重算 GHGSat，另算假設盛行率 1% 的情境。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-018/check.py

## 來源與查閱範圍

Frances E. Reuland, Taylor Adams 等. Evaluating space-based methane detection through a one-year blind test (2026)。Nature 期刊論文。讀摘要的樣本設計與定位條件，逐格數據取圖二附表。
https://doi.org/10.1038/s41586-026-11115-0

Frances E. Reuland, Taylor Adams 等. Source Data Fig. 2 — team and satellite outcomes (2026)。期刊原圖資料。實讀首張工作表 GHGSat 列，保留未取得影像與雲遮欄。
https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-11115-0/MediaObjects/41586_2026_11115_MOESM5_ESM.xlsx

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-018
