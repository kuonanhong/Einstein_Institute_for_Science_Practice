# 兩顆不同量子點完成傳態時，為什麼要把保真度和每秒成功次數一起讀？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-025-65911-9
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-008
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-008/check.py
關鍵字: G10-008、慕尼黑工業大學（TUM）、偏振量子位元、雙光子干涉、條件機率、量子傳態
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

縮短符合時間窗能留下較難區分來源的光子對，卻會丟掉許多事件。兩個貝爾結果分支的品質、出現比例與接受率共同決定網路實際能傳多少有用狀態。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-008) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-008.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-008.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-008.vtt)

- 0:00 研究問題
- 0:27 研究證據
- 1:04 逐步推導
- 2:51 數值核對
- 3:47 證據限制
- 4:09 延伸研究
- 4:18 自我測驗
- 4:32 解答與來源

## 研究與證據

Lukas Hanschke 署名 TUM 計算、資訊與科技學院。混合網路實驗由跨校團隊在羅馬進行。

研究連結不同量子點，通道包含約 270 m 自由空間及光纖。糾纏對相對 Φ⁺ 的保真度約 0.94±0.01，雙光子干涉可見度約 0.57±0.02。

## 小郭逐步推理

1. 糾纏對準備得好，仍可能因兩個入射光子的時間或頻譜可辨而損失傳態品質。

2. 用窄時間窗挑選重疊較好的事件後，先問還保留幾成，再問每一支剩下的狀態有多準。

3. 若兩個網路都宣稱超過 2/3，要求它們同時列出成功率、輸入抽樣及棄權規則。

## 公式與成立條件

1. 由密度矩陣得到品質

   F=Tr(ρ目標ρ輸出)=(1+r·s)/2

   將 ρ=(I+r·σ)/2 代入並用 Tr(σᵢσⱼ)=2δᵢⱼ。三個正交軸的偏振統計即可估計內積。

   條件　目標為純態，已套用正確的分支旋轉。

2. 導出經典參照

   ⟨F⟩=∫₀¹[x²+(1−x)²]dx=2/3

   沿固定軸量測並重送該本徵態。均勻球面使投影機率 x 均勻，兩個結果的機率乘重疊度後相加。此策略達到單份未知純量子位元的經典最優值。

   條件　推導展示可達性。界線採均勻輸入、單份與公平取樣，有限測試集須另查。

3. 量出分支差距

   Δ±=(F±−2/3)/0.01

   依 Ψ⁻、Ψ⁺ 次序約為 15.33 和 10.33 個報告誤差單位。兩者可能共享校準偏差。

   條件　以已取整的誤差作尺度，無法直接讀成精確尾端機率。

4. 合併已接受事件

   F接受=pF₋+(1−p)F₊

   對分支使用全期望公式。若等權則為 0.795，實際合併需知道各分支事件數及各輸入權重。

   條件　兩個分支比較相同輸入分布，且已修正到同一目標。

5. 把時間選擇放回速率

   R接受=ε窗 R篩前，R篩前≈0.1/0.11 Hz

   同一批候選事件若只改時間窗，反推原速率約 0.91 Hz。逐窗畫出速率與品質的曲線比只選最高保真度更有意義。

   條件　11% 和 0.1 Hz 採相同分母、積分時段及符合定義。

## 未解與延伸問題

- 若固定每秒接受次數，頻率鎖定與時間篩選何者更能改善最差輸入態？（編者延伸）
- 不同輸入偏振的接受機率若不一致，允許相同棄權率的經典基準如何改變？（編者延伸）

## 重算範圍

換算公開保真度相對經典參照的差距及條件式篩前速率。等權平均僅為示例，未重建密度矩陣。 其餘研究流程尚待執行。

在全光纖基準實驗採 30 ps 符合窗時，Ψ⁻ 和 Ψ⁺ 分支保真度約 0.82±0.01 及 0.77±0.01，保留約 11% 事件，速率約 0.1 Hz。 分支數值以接受事件為條件，混合通道結果另見圖 4。比較經典界線時須匹配輸入抽樣與成功事件選擇。

## 可以推到哪裡

兩項量分別檢查資源態與光子不可區分性，無法直接相乘得到傳態保真度。分支數值以接受事件為條件，混合通道結果另見圖 4。比較經典界線時須匹配輸入抽樣與成功事件選擇。

## 自己算一次

兩支保真度是否能直接平均成實測整體品質？

只有在指定等權或樣本恰好均分，且輸入分布相同時才可以。一般要報告分支權重。

## 數值核對

換算公開保真度相對經典參照的差距及條件式篩前速率。等權平均僅為示例，未重建密度矩陣。 程式輸出 兩分支差距為 15.33、10.33 個報告誤差單位，等權示例 0.795，篩選前約 0.91 Hz。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-008/check.py

## 來源與查閱範圍

Alessandro Laneve, Giuseppe Ronco, Mattia Beccaceci, Paolo Barigelli 等. Quantum teleportation with dissimilar quantum dots over a hybrid quantum network (2025)。Nature Communications 原始研究。查讀期刊全文的研究設計、圖 2–4 的糾纏、干涉與條件傳態結果與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。
https://doi.org/10.1038/s41467-025-65911-9

Alessandro Laneve, Giuseppe Ronco, Mattia Beccaceci, Paolo Barigelli 等. 作者與機構署名 · Quantum teleportation with dissimilar quantum dots over a hybrid quantum network (2025)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Lukas Hanschke 署名 TUM 計算、資訊與科技學院。混合網路實驗由跨校團隊在羅馬進行。
https://pmc.ncbi.nlm.nih.gov/articles/PMC12624018/

R. M. Stevenson, J. Nilsson, A. J. Bennett, J. Skiba-Szymanska 等. Quantum teleportation of laser-generated photons with an entangled-light-emitting diode (2013)。Nature Communications · 延伸文獻。由主文參考資料第 30 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1038/ncomms3859

Marcus Reindl, Daniel Huber, Christian Schimpf, Saimon F. Covre da Silva 等. All-photonic quantum teleportation using on-demand solid-state quantum emitters (2018)。Science Advances · 延伸文獻。由主文參考資料第 32 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1126/sciadv.aau1255

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-008
