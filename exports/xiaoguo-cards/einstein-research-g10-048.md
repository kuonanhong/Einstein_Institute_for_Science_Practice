# 中央動量窗內的粒子比例下降，是否足以判定某方向失去量子相干？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-026-71881-3
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-048
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-048/check.py
關鍵字: G10-048、北京大學、玻色氣體、維度跨越、光晶格
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

這個比例同時依賴動量寬度、系統長度和成像解析度。需把各方向的變化與空間關聯函數對讀。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-048) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-048.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-048.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-048.vtt)

- 0:00 研究問題
- 0:23 研究證據
- 1:06 逐步推導
- 2:26 數值核對
- 2:45 證據限制
- 2:57 延伸研究
- 3:04 自我測驗
- 3:16 解答與來源

## 研究與證據

原文作者列有 State Key Laboratory of Photonics and Communications, School of Electronics, Peking University, Beijing, China。此處按共同署名歸類。

作者調節光晶格與初始溫度，繪出從三維到零維的量子區域，也看到先經較低維量子區域再進入熱區域的路徑。 圖 2 以 23、36、199、223 nK 四組初始溫度呈現相圖。圖 3 的特殊路徑提醒讀者，加熱途中觀察到低維特徵時，須同時確認哪些方向仍保有相干。

## 小郭逐步推理

1. 圖 2 以 23、36、199、223 nK 四組初始溫度呈現相圖。圖 3 的特殊路徑提醒讀者，加熱途中觀察到低維特徵時，須同時確認哪些方向仍保有相干。

2. 將其他方向積掉，保留一個歸一化分布。 p(kᵧ)=∫n(k)d kₓ d k_z /∫n(k)d³k。

3. 把波數除以標準差即可化成標準常態積分。 f=erf[K/(√2 σ)]。

4. 解析度寬度等於真實寬度時，中央比例由 0.683 降到 0.520。

## 公式與成立條件

1. 邊際化

   p(kᵧ)=∫n(k)d kₓ d k_z /∫n(k)d³k

   將其他方向積掉，保留一個歸一化分布。

   條件　總粒子數有限

2. 設積分窗

   K=2π/L，f=∫₋ᴷᴷp(k)dk

   窗寬隨系統尺寸而改變。

   條件　依正文方向定義

3. 積分高斯

   f=erf[K/(√2 σ)]

   把波數除以標準差即可化成標準常態積分。

   條件　對稱單峰

4. 加入解析度

   σ觀²=σ²+s²

   獨立高斯卷積使變異數相加。

   條件　點擴散核已校準

5. 辨識退化

   f觀=erf[2π/(L√(2(σ²+s²)))]

   只看比例只能限制長度乘以有效寬度，兩者無法分別反演。

   條件　忽略背景與有限像素

## 未解與延伸問題

- 跨溫度比較時，若以各次實測 L 修正視窗，轉折點移動多少？（編者延伸）
- 用兩種解析度聯合擬合，能否把熱尾與窄相干峰分離？（編者延伸）

## 重算範圍

已執行範圍限於程式中列出的數值或教學算例。

解析度寬度等於真實寬度時，中央比例由 0.683 降到 0.520。 學院依列出的條件獨立計算。這些是儀器效應算例。

## 可以推到哪裡

高斯單峰只是量測偏差的對照。實際相界另用分段擬合及關聯函數，不能由一個比例直接指定。

## 自己算一次

保持真實寬度，將 L 加倍會怎樣？

中央窗減半，比例下降。此變化本身不需要相變。

## 數值核對

解析度寬度等於真實寬度時，中央比例由 0.683 降到 0.520。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-048/check.py

## 來源與查閱範圍

Tian J, Yu Z, Liu J 等. Probing universal phase diagram of dimensional crossover with an atomic quantum simulator (2026)。Nature Communications。原始研究，出版版本與正文圖表對讀。
https://doi.org/10.1038/s41467-026-71881-3

Tian J, Yu Z, Liu J 等. Probing universal phase diagram of dimensional crossover with an atomic quantum simulator（公開全文） (2026)。PubMed Central。正文式 1 的方向零動量比例與圖 1、2 的轉折判讀。圖 2 使用初始溫度標示不同面板。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13254326/

Tian J, Yu Z, Liu J 等. 北京大學｜原文署名與機構 (2026)。PubMed 作者單位。原文作者列有 State Key Laboratory of Photonics and Communications, School of Electronics, Peking University, Beijing, China。此處按共同署名歸類。
https://pubmed.ncbi.nlm.nih.gov/41986368/

Eric Akkermans. Statistical Mechanics and Quantum Fields on Fractals (2013)。Contemporary Mathematics。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1090/conm/601/11962

Anuradha Jagannathan. The Fibonacci quasicrystal: Case study of hidden dimensions and multifractality (2021)。Reviews of Modern Physics。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1103/revmodphys.93.045001

原論文所列研究團隊. 維度跨越圖表資料。研究材料。依文章的資料或程式可用性聲明定位，未執行該外部資料包。
https://doi.org/10.5281/zenodo.17558857

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-048
