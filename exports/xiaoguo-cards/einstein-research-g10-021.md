# 無短路如何與大量枝晶並存？
類別: 參考資料
來源: https://doi.org/10.1038/s41586-026-10734-x
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-021
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-021/check.py
關鍵字: G10-021、史丹佛大學、固態電池、石榴石、枝晶、斷裂力學
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

只要裂隙以橫向展開為主，就可能尚無跨兩電極的連通路徑。

## 研究與證據

Cui 等署名史丹佛機械工程與 SLAC–Stanford Battery Center 等單位。

作者在受壓樣本觀察枝晶轉向，極端循環後在晶界交點和孔隙看到孤立沉積。

## 小郭逐步推理

1. 雙軸面內壓力較難直接閉合平行電極的裂面。

2. 枝晶若沿這些面展開，數量多也可能未貫穿厚度。

3. 比較樣本應同時記錄累積通量、起點與三維連通性。

## 可以推到哪裡

二維切面會漏掉離面連接。

## 自己算一次

哪一種裂面受面內壓縮閉合最多？

法向位於面內、裂面垂直於電極面的那一類。

## 數值核對

已按補充圖 S21 核算理想通電時間與初段電量。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-021/check.py

## 來源與查閱範圍

Teng Cui, Sunny Wang 等. Dendrite initiation and deflection in biaxially stressed solid electrolytes (2026)。Nature 期刊論文。讀摘要的內部起點證據及材料範圍，數據依補充圖。
https://doi.org/10.1038/s41586-026-10734-x

Teng Cui, Sunny Wang 等. Supplementary information — biaxially stressed solid electrolytes (2026)。期刊補充材料。實讀圖 S16 的傾斜截面和 S21 的階梯循環圖說。
https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-10734-x/MediaObjects/41586_2026_10734_MOESM1_ESM.pdf

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-021
