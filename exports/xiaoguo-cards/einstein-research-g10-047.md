# 明明有兩個能級，為何自相關頻譜可能沒有對應的峰？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-026-74936-7
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-047
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-047/check.py
關鍵字: G10-047、北京大學、量子計算光譜、自相關、頻譜洩漏
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

可見性由初態權重和算符矩陣元共同決定。有限觀測窗還會把單一頻率分散到多個頻格。

## 研究與證據

原文作者列有 State Key Laboratory for Mesoscopic Physics, School of Physics, Peking University, Beijing, China。此處按共同署名歸類。

作者在可程式化矽光子晶片量取廣義自相關，涵蓋自旋、非厄米和週期驅動例。圖 3 自旋基準使用 120 個時間點。 圖 3 每點約使用一千次光子符合計數。增加每點計數能降低抽樣波動，增加總觀測時長則改變頻率解析度，兩者消耗的資源不同。

## 小郭逐步推理

1. 圖 3 每點約使用一千次光子符合計數。增加每點計數能降低抽樣波動，增加總觀測時長則改變頻率解析度，兩者消耗的資源不同。

2. 把量測問題改成時間延遲的函數。 C(t)=Tr[ρ M(t)M]。

3. 每個躍遷對鄰近頻格貢獻幾何級數，δ 為每步相位差。 D(δ)=Σⱼ exp(ijδ)/N。

4. 偏半格時最近格振幅約 0.637，偏整格時趨近零。

## 可以推到哪裡

以下只推封閉、定態混合的相關譜。耗散使譜線展寬，受驅動系統還有準能量分支。

## 自己算一次

補零一倍能把兩條靠近的物理譜線分開嗎？

補零只加密取樣頻譜的網格。原時間窗和第一零點位置保持不變。

## 數值核對

偏半格時最近格振幅約 0.637，偏整格時趨近零。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-047/check.py

## 來源與查閱範圍

Zhai C, Sun J, Huang J 等. Generalised quantum computational spectroscopy on a quantum chip (2026)。Nature Communications。原始研究，出版版本與正文圖表對讀。
https://doi.org/10.1038/s41467-026-74936-7

Zhai C, Sun J, Huang J 等. Generalised quantum computational spectroscopy on a quantum chip（公開全文） (2026)。PubMed Central。圖 1 的受控演化、圖 3 兩自旋基準、圖 4 開放與週期系統。對照有限時間平均留下的非對角項。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13486694/

Alfred Zong, Bailey R. Nebgen, Sheng-Chih Lin 等. Emerging ultrafast techniques for studying quantum materials (2023)。Nature Reviews Materials。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1038/s41578-022-00530-0

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-047
