# 總數偏高就應得到正訊號嗎？
類別: 參考資料
來源: https://doi.org/10.1103/4dyc-z8zf
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-020
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-020/check.py
關鍵字: G10-020、史丹佛大學、暗物質、LZ、液氙、輪廓概似
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

若新增事件的訊號對背景密度比很低，概似仍會偏好零。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-020) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-020.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-020.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-020.vtt)

- 0:00 研究問題
- 0:21 研究證據
- 0:38 逐步推導
- 2:11 數值核對
- 2:39 證據限制
- 2:42 延伸研究
- 2:48 自我測驗
- 2:59 解答與來源

## 研究與證據

LZ 合作團隊含史丹佛 KIPAC 與 SLAC，期刊作者名單列多機構共同成果。

新資料表一最佳擬合總期望為 1203，觀察 1220。

## 小郭逐步推理

1. 新資料有 1220 筆，擬合前背景預期 1210±91。

2. 差十筆相對背景不確定性很小，事件位置仍有額外資訊。

3. 同樣一筆事件，落在訊號密度高而背景密度低的區域才更能提高訊號概似。

## 公式與成立條件

1. 只看總數

   N=1220，b₀=1210±91

   表一的預期值對應 3.3 噸年新資料。

   條件　使用擬合前預期。

2. 估算偏離

   z≈(N−b₀)/√(b₀+91²)≈0.103

   把計數與獨立背景預估的變異相加，十筆差距很小。

   條件　高計數常態近似，僅作量級診斷。

3. 保留形狀

   λ(x)=sf(x)+bg(x)

   把各小格獨立計數的概似相乘，再令格寬趨零，得到延伸概似。

   條件　事件獨立，各密度積分為一。

4. 檢查邊界斜率

   ∂ℓ/∂s(0)=−1+Σ f(xᵢ)/(bg(xᵢ))

   若斜率非正，固定背景下的凹函數在 s≥0 的最大值就在零。

   條件　樣本處 g>0。

5. 剖除干擾參數

   qσ=−2 ln[L(σ,θ̂σ)/L(σ̂,θ̂)]

   逐質量把截面 σ 映成訊號數，再重新最佳化背景 θ。

   條件　正式區間還需校準抽樣分布並施加檢驗力限制。

## 未解與延伸問題

- 把六組合併成一組後，中位預期上限損失多少？（編者延伸）
- 背景尾端的形狀擾動會使哪些質量的區間覆蓋率偏低？（編者延伸）

## 重算範圍

已核算表一總量差距及近似標準化殘差。未重建合作團隊的信賴區間。

作者稿合併 4.2 噸年，自旋無關上限最低約 2.1×10⁻⁴⁸ cm²，出現在 36 GeV/c²。 90% 信賴上限依暗暈與散射假設，無法由表一直接算出。

## 可以推到哪裡

計數近似不能替代正式上限。

## 自己算一次

把 f 設成 g 會怎樣？

形狀判別力消失，資料只約束總強度。

## 數值核對

已核算表一總量差距及近似標準化殘差。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-020/check.py

## 來源與查閱範圍

J. Aalbers, D. S. Akerib 等. Dark Matter Search Results from 4.2 Tonne-Years of Exposure of the LUX-ZEPLIN (LZ) Experiment (2025)。Physical Review Letters 期刊論文。讀合併曝光的質量依賴上限。
https://doi.org/10.1103/4dyc-z8zf

SLAC. LZ experiment sets new record in search for dark matter (2024)。機構研究介紹。核對 SLAC 參與及首次公布時間，數字依論文。
https://www6.slac.stanford.edu/news/2024-08-28-lz-experiment-sets-new-record-search-dark-matter

J. Aalbers, D. S. Akerib 等. Dark Matter Search Results from 4.2 Tonne-Years of Exposure of the LUX-ZEPLIN (LZ) Experiment (2024)。合作團隊作者稿。核對表一 WS2024 背景與圖五合併限制。
https://arxiv.org/abs/2410.17036

J. Aalbers 等. First Dark Matter Search Results from the LUX-ZEPLIN (LZ) Experiment (2023)。PRL 早期曝光。確認合併樣本含早期資料，避免當成獨立實驗。
https://doi.org/10.1103/PhysRevLett.131.041002

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-020
