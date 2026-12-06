# 循環度達 471，是否意味能保證連續散射 471 次而不翻轉？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-026-74590-z
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-053
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-053/check.py
關鍵字: G10-053、劍橋大學、量子點、循環躍遷、拉曼控制
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

循環度描述平均尺度。每次都有微小翻轉機率，連續存活率會相乘。光子收集效率又決定實際能讀到多少訊號。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-053) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-053.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-053.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-053.vtt)

- 0:00 研究問題
- 0:25 研究證據
- 0:55 逐步推導
- 2:22 數值核對
- 2:44 證據限制
- 2:58 延伸研究
- 3:06 自我測驗
- 3:21 解答與來源

## 研究與證據

原文作者列有 Cavendish Laboratory, University of Cambridge, Cambridge, United Kingdom。此處按共同署名歸類。

劍橋等團隊以不對稱拉曼耦合操控自旋並補償差分 Stark 位移。GaAs 與 InGaAs 的循環度分別約 471(50)、291(28)。

## 小郭逐步推理

1. 以總散射率為分母，得到單次分支機率。 p=γ翻/(γ守+γ翻)。

2. 用尾端總和計算平均，若只計成功保持的次數則少一。 C=E[N]=Σₙ≥₀(1−p)ⁿ=1/p。

3. GaAs 與 InGaAs 的百次未翻轉機率約 0.809 和 0.709，單次分支誤差約 0.023 和 0.033 個百分點。

## 公式與成立條件

1. 正規化速率

   p=γ翻/(γ守+γ翻)

   以總散射率為分母，得到單次分支機率。

   條件　兩通道競爭

2. 計算首次翻轉

   P(N=n)=(1−p)ⁿ⁻¹p

   前 n−1 次保持自旋，第 n 次翻轉。

   條件　獨立同分布

3. 反推分支比

   C=E[N]=Σₙ≥₀(1−p)ⁿ=1/p

   用尾端總和計算平均，若只計成功保持的次數則少一。

   條件　p>0

4. 傳播讀值誤差

   σp≈σC/C²

   對倒數做一階展開，可與文中百分比誤差核對。

   條件　相對不確定度小

5. 累積讀出風險

   Sₙ=(1−1/C)ⁿ

   將 n 次保持機率相乘，在 n 接近 C 時約為 exp(−1)。

   條件　尚未翻轉且沒有重新初始化

## 未解與延伸問題

- 若收集效率與暗計數已知，哪個停止規則可最小化單次判態錯誤？（編者延伸）
- 若 p 隨核自旋環境緩慢漂移，存活曲線會如何偏離單一幾何分布？（編者延伸）

## 重算範圍

已執行範圍限於程式中列出的數值或教學算例。

GaAs 與 InGaAs 的百次未翻轉機率約 0.809 和 0.709，單次分支誤差約 0.023 和 0.033 個百分點。 學院依列出的條件獨立計算。百次存活率是固定分支模型的預測。

## 可以推到哪裡

計算假定每次散射有相同分支比，忽略暗計數、再泵浦與頻譜漂移。π 脈衝對比、讀出保真度及循環度是三個不同量。

## 自己算一次

散射一百個光子與偵測一百個光子能直接等同嗎？

只有收集及探測效率均為一且無背景時才可等同。通常需要對未偵測的散射做邊際化。

## 數值核對

GaAs 與 InGaAs 的百次未翻轉機率約 0.809 和 0.709，單次分支誤差約 0.023 和 0.033 個百分點。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-053/check.py

## 來源與查閱範圍

Koong ZX, Haeusler U, Kaspari JM 等. Coherent control of quantum-dot spins with cyclic optical transitions (2026)。Nature Communications。原始研究，出版版本與正文圖表對讀。
https://doi.org/10.1038/s41467-026-74590-z

Koong ZX, Haeusler U, Kaspari JM 等. Coherent control of quantum-dot spins with cyclic optical transitions（公開全文） (2026)。PubMed Central。圖 1 的散射分支與循環度、圖 2 的共振位移、圖 3 的相干控制。先分清兩種材料的對應順序。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13444142/

Koong ZX, Haeusler U, Kaspari JM 等. 劍橋大學｜原文署名與機構 (2026)。PubMed 作者單位。原文作者列有 Cavendish Laboratory, University of Cambridge, Cambridge, United Kingdom。此處按共同署名歸類。
https://pubmed.ncbi.nlm.nih.gov/42343074/

H. J. Kimble. The quantum internet (2008)。Nature。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1038/nature07127

Stephan Ritter, Christian Nölleke, Carolin Hahn 等. An elementary quantum network of single atoms in optical cavities (2012)。Nature。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1038/nature11023

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-053
