# 兩種逆境同時發生時損失更大，是否已足以稱為協同作用？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-026-75370-5
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-050
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-050/check.py
關鍵字: G10-050、北京大學、複合極端、森林多樣性、交互作用
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

需要先選擇單獨衝擊相加或相乘的零模型，再分開計算受擾當年和次年的偏差。兩種尺度可能給出不同判定。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-050) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-050.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-050.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-050.vtt)

- 0:00 研究問題
- 0:25 研究證據
- 1:11 逐步推導
- 2:36 數值核對
- 3:02 證據限制
- 3:15 延伸研究
- 3:22 自我測驗
- 3:39 解答與來源

## 研究與證據

原文作者列有 Institute of Ecology, College of Urban and Environmental Science and Key Laboratory for Earth Surface Processes of the Ministry of Education, Peking University, Beijing, China。此處按共同署名歸類。

研究發現較高樹種多樣性與較佳抵抗和恢復相關。圖 4 中熱旱協同的樣區比例在當年與後續階段分別約 72% 和 69%。 熱與過濕共同發生時，兩階段協同比例約為 53% 與 63%。因此以當年損失排序和以隔年殘留影響排序，兩種逆境的差距並不相同。

## 小郭逐步推理

1. 熱與過濕共同發生時，兩階段協同比例約為 53% 與 63%。因此以當年損失排序和以隔年殘留影響排序，兩種逆境的差距並不相同。

2. 把負的生長偏差換成正損失，避免判讀符號相反。 Lₓ=1−Yₓ/Y₀。

3. 讓第二次損失作用在剩餘生長量上。 I乘=L_HD−[1−(1−L_H)(1−L_D)]。

4. 熱旱與熱濕的協同比例分別變動 −3、+10 個百分點。算例在相加與相乘基準下分別為 −0.03、+0.03。

## 公式與成立條件

1. 統一方向

   Lₓ=1−Yₓ/Y₀

   把負的生長偏差換成正損失，避免判讀符號相反。

   條件　基準為正且可比較

2. 相加基準

   I加=L_HD−L_H−L_D

   扣掉兩個主效應，正值表示超額損失。

   條件　同一時間窗

3. 相乘基準

   I乘=L_HD−[1−(1−L_H)(1−L_D)]

   讓第二次損失作用在剩餘生長量上。

   條件　相對保留比例獨立

4. 找判別分歧

   I乘−I加=L_H L_D

   兩個單獨損失愈大，尺度選擇影響愈大。

   條件　共用同一正常年基準

5. 回到樣區比例

   q=Σₛ 1[Iₛ>0]/N

   先逐區判定再取比例，不能從平均損失直接得到 q。

   條件　示意等權且排除缺測

## 未解與延伸問題

- 把正常年改為隨林齡漂移的反事實基線，協同分類有多少翻轉？（編者延伸）
- 在同氣候帶內配對樹種豐富度不同的樣區，並按區域封鎖驗證，多樣性效應仍穩定嗎？（編者延伸）

## 重算範圍

已執行範圍限於程式中列出的數值或教學算例。

熱旱與熱濕的協同比例分別變動 −3、+10 個百分點。算例在相加與相乘基準下分別為 −0.03、+0.03。 學院依列出的條件獨立計算。兩階段邊際差沒有配對不確定度。

## 可以推到哪裡

樣區比例無法給出每區損失幅度，也無法單獨識別植樹干預的因果效果。相鄰樣區與共同氣候驅動需納入。

## 自己算一次

熱濕協同比例從 53% 到 63%，能說有一成樣區新轉為協同嗎？

只能說邊際比例增加十個百分點。需要相同樣區的轉移表才能知道新轉入比例。

## 數值核對

熱旱與熱濕的協同比例分別變動 −3、+10 個百分點。算例在相加與相乘基準下分別為 −0.03、+0.03。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-050/check.py

## 來源與查閱範圍

Qiao X, Zscheischler J, Loreau M 等. Biodiversity buffers forest ecosystems from compound climate extremes (2026)。Nature Communications。原始研究，出版版本與正文圖表對讀。
https://doi.org/10.1038/s41467-026-75370-5

Qiao X, Zscheischler J, Loreau M 等. Biodiversity buffers forest ecosystems from compound climate extremes（公開全文） (2026)。PubMed Central。圖 4 協同比例、圖 5 物種豐富度與方法式 4、5 的正常年參照。下列另設乘法基準作敏感度分析。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13486676/

Qiao X, Zscheischler J, Loreau M 等. 北京大學｜原文署名與機構 (2026)。PubMed 作者單位。原文作者列有 Institute of Ecology, College of Urban and Environmental Science and Key Laboratory for Earth Surface Processes of the Ministry of Education, Peking University, Beijing, China。此處按共同署名歸類。
https://pubmed.ncbi.nlm.nih.gov/42443190/

Lidong Mo, Constantin M. Zohner, Peter B. Reich 等. Integrated global assessment of the natural forest carbon potential (2023)。Nature。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1038/s41586-023-06723-z

Sebastiaan Luyssaert, E. -Detlef Schulze, Annett Börner 等. Old-growth forests as global carbon sinks (2008)。Nature。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1038/nature07276

原論文所列研究團隊. 森林複合極端分析資料。研究材料。依文章的資料或程式可用性聲明定位，未執行該外部資料包。
https://doi.org/10.6084/m9.figshare.29359112

原論文所列研究團隊. 複合極端分析程式 v1.0.0。研究材料。依文章的資料或程式可用性聲明定位，未執行該外部資料包。
https://github.com/xuetaoqiao/compoundextremes/releases/tag/v1.0.0

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-050
