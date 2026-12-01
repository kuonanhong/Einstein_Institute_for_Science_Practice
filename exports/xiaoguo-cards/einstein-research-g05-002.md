# STAR 看到 18% 的自旋關聯，能據此說 18% 的粒子對彼此糾纏嗎？
類別: 參考資料
來源: https://doi.org/10.1038/s41586-025-09920-0
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G05-002
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G05-002/check_spin.py
關鍵字: G05-002、美國布魯克黑文國家實驗室／STAR 合作組、自旋關聯、奇異強子、QCD、事件混合
消化日期: 2026-12-01
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

這個 18% 是角分布擬合出的相對極化 P。它表示一對粒子的測量結果有關聯；單靠這個數無法識別哪些粒子對處於糾纏態。

## 研究與證據

量測在布魯克黑文國家實驗室 RHIC 的 STAR 偵測器進行，論文由國際 STAR 合作組共同署名。BNL 的機構報導另說明該所團隊參與量測與詮釋。

在 √s=200 GeV 的質子碰撞中，作者對 |Δy|<0.5、|Δφ|<π/3 的短程 ΛΛ̄ 對報告 P=0.181±0.035（統計）±0.022（系統），約 4.4σ。

## 小郭逐步推理

1. Λ 和反 Λ 衰變留下的質子與反質子，各自提供一個方向。計算它們在兩個母粒子靜止系的開角，可以統計很多粒子對的一種平均關聯。

2. 兩個衰變參數異號。把短程樣本的 P=0.181 代入，可得開角餘弦的係數 −0.102，因此校正後直方圖應向右下降。不同符號出現在測量鏈的不同位置。

3. 想像每次都選兩個同方向自旋，但那個共同方向在不同試驗中完全隨機。每顆粒子的平均極化是零，兩者依然相關；這個乘積態混合已足以說明其中的邏輯。

## 可以推到哪裡

實驗測得末態超子對。推論夸克的初始狀態還涉及強子化、自旋轉移及其他重子衰變對樣本的貢獻。

## 自己算一次

若每個單粒子樣本平均都無極化，能否預測雙粒子的開角分布必為平坦？

不能。單粒子平均只限制密度矩陣的邊際，雙粒子的相關張量仍可能具有非零跡。

## 數值核對

以兩個公布誤差重算短程 P 的高斯顯著度為 4.37832σ，並核對衰變角度分布的斜率符號。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G05-002/check_spin.py

## 來源與查閱範圍

The STAR Collaboration. Measuring spin correlation between quarks during QCD confinement (2025)。2025 年初稿，2026 年修訂 v2。下載作者稿，核對式 (1)、圖 2、近程 P 的統計與系統誤差、事件混合及饋入處理。
https://arxiv.org/abs/2506.05499

The STAR Collaboration. Measuring spin correlation between quarks during QCD confinement (2026)。Nature 650, 65–71。核對摘要、配對分類、數據可用性與實驗歸屬。
https://doi.org/10.1038/s41586-025-09920-0

The STAR Collaboration. Figure 2 a) of Measuring spin correlation between quarks during QCD confinement (2026)。HEPData v1，短程配對圖表。確認資料作者、圖名、固定版本與永久識別碼；本站程式採用論文發表的擬合結果。
https://doi.org/10.17182/hepdata.159491.v1/t1

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G05-002
