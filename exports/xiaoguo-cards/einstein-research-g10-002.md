# 北太平洋持續強降水變多，怎麼判斷冬季噴流的改變有多少來自事件頻率？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-026-74980-3
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-002
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-002/check.py
關鍵字: G10-002、巴黎理工學院聯盟（IP Paris）／École polytechnique、氣候再分析、事件合成、渦動動量輸送、北太平洋冬季噴流
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

先用同一門檻和事件定義比較次數，再把事件期間的風場異常與其餘日子分開平均。這樣可以估計噴流季平均改變中，有多少來自事件更常出現，有多少來自事件本身的環流更強。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-002) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-002.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-002.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-002.vtt)

- 0:00 研究問題
- 0:25 研究證據
- 1:09 逐步推導
- 2:53 數值核對
- 3:41 證據限制
- 3:56 延伸研究
- 4:05 自我測驗
- 4:24 解答與來源

## 研究與證據

Gwendal Rivière 署名 LMD/IPSL，該聯合單位列 École polytechnique、IP Paris、CNRS、ENS–PSL 及 Sorbonne Université。

圖 3 列出北太平洋兩期共 74 次事件，1979–2001 年有 20 次，2002–2024 年有 54 次。按所列計數直接相除為 2.70 倍，正文一處描述約 2.5 倍。

## 小郭逐步推理

1. 圖 3 的兩組計數相加是 74，相除是 2.70。保留原先的整數，便能查清文中不同倍數描述採用的分母。

2. 若事件較短或相互重疊，計數比會和日數比例不同。先把事件映成不重複的日曆遮罩。

3. 用舊期的條件平均風速和新期的事件日比例組合，得到只改頻率的反事實基準，再與實際新期相比。

## 公式與成立條件

1. 先固定事件母體

   z(t)=[P_L(t)−μ]/σ，z>1.5

   保留週期大於十天的變化，找出符合門檻且高於前後兩日對照值的中心日，避免直接把連續強降水日數當次數。

   條件　標準化基準、濾波端點及峰值規則須在兩期一致。

2. 分清計數比和發生率比

   RR=(54/E₂)/(20/E₁)=2.70 E₁/E₂

   E 是有效觀測冬季數。若兩段暴露相等，後期計數增加 170%。

   條件　等暴露是算例條件，圖 3 的 74 為事件總數。

3. 量化最簡單的計數不確定性

   SE[ln RR]≈√(1/54+1/20)

   取對數後的兩個 Poisson 計數由一階誤差傳播得到相加的倒數變異。

   條件　這個示意近似假設獨立事件及固定暴露。季內群聚需整冬重抽樣。

4. 把冬季風場按事件分解

   Ū=f U_H+(1−f)U_N

   把每一天歸入唯一類別。長事件影響天數多於短事件，所以 f 需由日資料計算。

   條件　重疊視窗先取聯集，每日等權。

5. 精確拆開兩期的平均差

   ΔŪ=Δf(U_H,1−U_N,1)+f₂ΔU_H+(1−f₂)ΔU_N

   先用舊期強度換入新期頻率，再更新兩種條件平均，可逐格繪製頻率與強度貢獻。

   條件　此為本院延伸分解，若改變替換順序，交互作用的歸屬也會改變。

## 未解與延伸問題

- 若把 ENSO 強度及 MJO 相位分布標準化，兩期事件率比還剩多少？（編者延伸）
- 改變事件視窗長度後，北大西洋風場增強仍能由上游渦動能通量預示嗎？（編者延伸）

## 重算範圍

依圖 3 計數重算倍數。區間另假設兩期等暴露及獨立 Poisson 計數，供敏感度教學。 其餘研究流程尚待執行。

事件合成顯示北太平洋噴流向極側先增強，北大西洋噴流隨後加速。作者將此與熱帶太平洋降水及渦動活動相連。 同一冬季的事件可能相關，逐事件獨立抽樣容易低估誤差。

## 可以推到哪裡

這是圖示計數比。重算每冬發生率須核對資料邊界、完整冬季數與事件分群。同一冬季的事件可能相關，逐事件獨立抽樣容易低估誤差。

## 自己算一次

事件數增加 170%，冬季被事件占據的日數也一定增加 170% 嗎？

還要知道每次持續幾天、彼此是否重疊，以及兩期有多少有效觀測日。

## 數值核對

依圖 3 計數重算倍數。區間另假設兩期等暴露及獨立 Poisson 計數，供敏感度教學。 程式輸出 事件數比 2.70，增加 170%，獨立 Poisson 示意區間 1.62–4.51。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-002/check.py

## 來源與查閱範圍

Gwendal Rivière, Sébastien Fromang, Sebastian Schemm. Tropical origins of the recent trends in Northern Hemisphere wintertime jet streams (2026)。Nature Communications 原始研究。查讀期刊全文的研究設計、圖 2–5 與持續降水事件選取方法與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。
https://doi.org/10.1038/s41467-026-74980-3

Gwendal Rivière, Sébastien Fromang, Sebastian Schemm. 作者與機構署名 · Tropical origins of the recent trends in Northern Hemisphere wintertime jet streams (2026)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Gwendal Rivière 署名 LMD/IPSL，該聯合單位列 École polytechnique、IP Paris、CNRS、ENS–PSL 及 Sorbonne Université。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13458359/

Russell Blackport, John C. Fyfe. Climate models fail to capture strengthening wintertime North Atlantic jet and impacts on Europe (2022)。Science Advances · 延伸文獻。由主文參考資料第 22 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1126/sciadv.abn3112

Masahiro Watanabe, Sarah M. Kang, Matthew Collins, Yen-Ting Hwang 等. Possible shift in controls of the tropical Pacific surface warming pattern (2024)。Nature · 延伸文獻。由主文參考資料第 29 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1038/s41586-024-07452-7

. Copernicus 氣候資料庫的 ERA5 再分析入口。論文所列公開入口。依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。
https://cds.climate.copernicus.eu/

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-002
