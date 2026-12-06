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

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-021) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-021.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-021.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-021.vtt)

- 0:00 研究問題
- 0:19 研究證據
- 0:36 逐步推導
- 2:09 數值核對
- 2:36 證據限制
- 2:40 延伸研究
- 2:47 自我測驗
- 2:59 解答與來源

## 研究與證據

Cui 等署名史丹佛機械工程與 SLAC–Stanford Battery Center 等單位。

作者在受壓樣本觀察枝晶轉向，極端循環後在晶界交點和孔隙看到孤立沉積。

## 小郭逐步推理

1. 雙軸面內壓力較難直接閉合平行電極的裂面。

2. 枝晶若沿這些面展開，數量多也可能未貫穿厚度。

3. 比較樣本應同時記錄累積通量、起點與三維連通性。

## 公式與成立條件

1. 建立方向座標

   σ=diag(−p,−p,0)

   把厚度設為 z，兩個橫向主應力相同。

   條件　教學理想化，省略堆疊壓力。

2. 投影閉合力

   σₙ=−p(1−n_z²)

   垂直裂面承受完整閉合力，水平裂面在此模型下不受面內壓力閉合。

   條件　n 是單位向量。

3. 估張開驅動

   KⅠ≈Y max(0,P+σₙ)√(πa)

   內壓 P 與法向牽引相加。等長裂縫 a 在不同方向可跨過不同成長門檻。

   條件　同幾何因子 Y，忽略剪切。

4. 對齊電量尺度

   Δt=3600q/j

   圖 S21 末階半循環 q=1 mAh/cm²、j=100 mA/cm²，理想通電 36 秒。

   條件　恆流，扣除休止。

5. 重算初段累積量

   Q=3×100×2×0.05=30 mAh/cm²

   三段各百個完整循環，來回都計入絕對通量。

   條件　只算 S21a 最初三段，淨轉移另計。

## 未解與延伸問題

- 控制累積電量後，連通率和起點密度何者對應力最敏感？（編者延伸）
- 三維連通分析會把多少看似孤立的沉積重新判為表面延伸？（編者延伸）

## 重算範圍

已按補充圖 S21 核算理想通電時間與初段電量。未重新分割顯微影像。

圖 S16 展示 130 MPa 樣本傾斜枝晶，S21 記錄 330 MPa 樣本分階循環。 兩圖條件不完全相同，不能單憑兩點擬合臨界壓力。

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

SLAC. Giving solid-state batteries a squeeze keeps them from short-circuiting (2026)。機構研究介紹。核對史丹佛合作與受壓方向。
https://www6.slac.stanford.edu/news/2026-08-28-giving-solid-state-batteries-squeeze-keeps-them-short-circuiting

Cui, Teng 等. Dendrite initiation and deflection in biaxially stressed solid electrolytes (2026)。作者公開資料紀錄。查作者封存的圖表資料及可用檔案。
https://doi.org/10.5281/zenodo.20373114

Teng Cui, Sunny Wang 等. Supplementary information — biaxially stressed solid electrolytes (2026)。期刊補充材料。實讀圖 S16 的傾斜截面和 S21 的階梯循環圖說。
https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-10734-x/MediaObjects/41586_2026_10734_MOESM1_ESM.pdf

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-021
