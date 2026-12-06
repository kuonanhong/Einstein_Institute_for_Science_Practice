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

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-018) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-018.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-018.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-018.vtt)

- 0:00 研究問題
- 0:23 研究證據
- 0:40 逐步推導
- 2:10 數值核對
- 2:32 證據限制
- 2:36 延伸研究
- 2:43 自我測驗
- 2:55 解答與來源

## 研究與證據

Reuland 等的史丹佛團隊設計亞利桑那單盲試驗，分開計量排放與團隊判讀。

試驗含 481 次排放和 265 次空白。

## 小郭逐步推理

1. GHGSat 有 107 筆，其中 60 筆可判。

2. 可判且確有排放的 51 筆中命中 47 筆，空白 9 筆中誤報 1 筆。

3. 若兩條件率不變而可判樣本中僅 1% 真有排放，警報中約 7.7% 為真。

## 公式與成立條件

1. 固定比較單位

   N=47+8+4+1+42+5=107

   圖二 GHGSat 列有四種判讀結果、42 次雲遮與 5 次未排拍或無影像。

   條件　只算此隊此衛星。

2. 量出覆蓋

   C=(47+8+4+1)/107=56.07%

   可判讀六十筆，含對照。

   條件　其餘篩選欄為零。

3. 條件靈敏度

   TPR=47/(47+4)=92.16%

   只看可判讀且真的排放者。

   條件　以計量真值分類。

4. 條件誤報率

   FPR=1/(8+1)=11.11%

   空白分母僅九筆，少一次誤報就會歸零。

   條件　排除缺測。

5. 換到低盛行率場景

   PPV=πTPR/[πTPR+(1−π)FPR]

   若可判樣本僅 1% 有排放，陽性預測值約 7.7%。

   條件　教學外推，假設兩條件率可搬移。

## 未解與延伸問題

- 用共同過境事件配對後，專用衛星的優勢還有多少？（編者延伸）
- 依季節與雲量加權，全年被觀察到的排放質量有多少？（編者延伸）

## 重算範圍

已從圖二工作表重算 GHGSat，另算假設盛行率 1% 的情境。未重跑影像反演。

GHGSat 列可判 60/107，命中 47/51。 兩比率的分母不同，缺測中的真值須另接事件表。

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

Stanford University. Satellites detect methane emissions in large-scale test (2026)。機構研究介紹。核對盲測場域與參與團隊。
https://news.stanford.edu/stories/2026/10/satellites-methane-emissions-test

Reuland, Frances 等. Large-Scale Controlled Methane Releases for Satellite-Based Detection and Emission Quantification of Point-Sources (2026)。作者公開資料紀錄。查已揭盲的釋放事件與條件，供逐事件分析。
https://doi.org/10.25740/qh001qt3946

Frances E. Reuland, Taylor Adams 等. Source Data Fig. 2 — team and satellite outcomes (2026)。期刊原圖資料。實讀首張工作表 GHGSat 列，保留未取得影像與雲遮欄。
https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-11115-0/MediaObjects/41586_2026_11115_MOESM5_ESM.xlsx

Frances E. Reuland, Taylor Adams 等. Supplementary information — satellite blind test (2026)。期刊補充材料。查儀器組別與試驗定義。
https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41586-026-11115-0/MediaObjects/41586_2026_11115_MOESM1_ESM.pdf

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-018
