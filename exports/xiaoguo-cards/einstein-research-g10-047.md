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

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-047) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-047.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-047.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-047.vtt)

- 0:00 研究問題
- 0:22 研究證據
- 1:01 逐步推導
- 2:31 數值核對
- 2:50 證據限制
- 3:00 延伸研究
- 3:07 自我測驗
- 3:21 解答與來源

## 研究與證據

原文作者列有 State Key Laboratory for Mesoscopic Physics, School of Physics, Peking University, Beijing, China。此處按共同署名歸類。

作者在可程式化矽光子晶片量取廣義自相關，涵蓋自旋、非厄米和週期驅動例。圖 3 自旋基準使用 120 個時間點。 圖 3 每點約使用一千次光子符合計數。增加每點計數能降低抽樣波動，增加總觀測時長則改變頻率解析度，兩者消耗的資源不同。

## 小郭逐步推理

1. 圖 3 每點約使用一千次光子符合計數。增加每點計數能降低抽樣波動，增加總觀測時長則改變頻率解析度，兩者消耗的資源不同。

2. 把量測問題改成時間延遲的函數。 C(t)=Tr[ρ M(t)M]。

3. 每個躍遷對鄰近頻格貢獻幾何級數，δ 為每步相位差。 D(δ)=Σⱼ exp(ijδ)/N。

4. 偏半格時最近格振幅約 0.637，偏整格時趨近零。

## 公式與成立條件

1. 寫相關函數

   C(t)=Tr[ρ M(t)M]

   把量測問題改成時間延遲的函數。

   條件　ℏ=1 且 ρ 與 H 對易

2. 插入完備基底

   C(t)=Σₐᵦ pₐ abs(Mₐᵦ)² exp[i(Eₐ−Eᵦ)t]

   躍遷權重為零時即使有能隙也不顯峰。

   條件　使用共同本徵基底

3. 有限窗求和

   D(δ)=Σⱼ exp(ijδ)/N

   每個躍遷對鄰近頻格貢獻幾何級數，δ 為每步相位差。

   條件　矩形窗、等距取樣

4. 找第一個零點

   abs(D)=abs(sin(Nδ/2)/(N sin(δ/2)))

   第一零點在 2π/N，換回角頻率須再除以 Δt。

   條件　零相位取連續極限

5. 檢查混疊

   ω≡ω+2πm/Δt

   所有整數 m 都給出相同取樣，延長時間與縮短步距解決不同問題。

   條件　只使用等距序列

## 未解與延伸問題

- 如何聯合設計多個 M，使每條待測躍遷至少在一組資料可見？（編者延伸）
- 若兩模式的衰減時間短於觀測窗，何時增加時間點已無法改善分辨率？（編者延伸）

## 重算範圍

已執行範圍限於程式中列出的數值或教學算例。

偏半格時最近格振幅約 0.637，偏整格時趨近零。 學院依列出的條件獨立計算。合成訊號沒有晶片噪聲。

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

Zhai C, Sun J, Huang J 等. 北京大學｜原文署名與機構 (2026)。PubMed 作者單位。原文作者列有 State Key Laboratory for Mesoscopic Physics, School of Physics, Peking University, Beijing, China。此處按共同署名歸類。
https://pubmed.ncbi.nlm.nih.gov/42443169/

Alfred Zong, Bailey R. Nebgen, Sheng-Chih Lin 等. Emerging ultrafast techniques for studying quantum materials (2023)。Nature Reviews Materials。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1038/s41578-022-00530-0

F. J. García de Abajo. Optical excitations in electron microscopy (2010)。Reviews of Modern Physics。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1103/revmodphys.82.209

原論文所列研究團隊. 含噪量子電路模擬程式。研究材料。依文章的資料或程式可用性聲明定位，未執行該外部資料包。
https://github.com/Celesoar/MindQuantum-for-UQCS

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-047
