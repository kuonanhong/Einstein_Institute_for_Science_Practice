# Hill 係數 1.8 表示一個位點裝 1.8 顆嗎？
類別: 參考資料
來源: https://doi.org/10.1126/science.ady2607
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-024
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-024/check.py
關鍵字: G10-024、加州大學柏克萊分校、金屬有機框架、協同吸附、Hill係數、配分函數
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

它描述曲線斜率。簡化三態模型反而把斜率連到半滿時的單佔機率。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-024) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-024.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-024.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-024.vtt)

- 0:00 研究問題
- 0:23 研究證據
- 0:44 逐步推導
- 2:17 數值核對
- 2:39 證據限制
- 2:43 延伸研究
- 2:49 自我測驗
- 3:03 解答與來源

## 研究與證據

Carsch 等的跨機構研究包含柏克萊化學團隊與勞倫斯柏克萊國家實驗室。

作者報告強位點 Hill 係數 1.8，飽和量 5.70 mmol/g。

## 小郭逐步推理

1. 半滿代表平均一顆，空與雙佔等機率。

2. 單佔愈少，數目漲落愈大，等溫線也愈陡。

3. 若 1.8 可代表局部斜率，模型預測半滿時約一成中心單佔，能以光譜檢驗。

## 公式與成立條件

1. 求平均佔據

   2θ=∂lnZ/∂ln a

   微分會把每個權重乘上分子數，再以 Z 正規化。

   條件　最多兩顆。

2. 定位半滿點

   θ=1/2 ⇒ K₁K₂a²=1

   平均一顆要求空態與雙佔等機率，單佔機率仍未知。

   條件　三態模型。

3. 轉成變異

   ∂(2θ)/∂ln a=Var(N)

   第二次微分給粒子數漲落，空與雙佔交替會增大漲落。

   條件　固定溫度與結合常數。

4. 求局部斜率

   nH=∂ln[θ/(1−θ)]/∂ln a=2Var(N)=2(1−p₁)

   在半滿點，只有空與雙佔對偏離均值一顆的平方有貢獻。

   條件　p₁ 為單佔機率。

5. 反推可檢驗數字

   p₁≈1−1.8/2=0.10

   若全域擬合斜率可近似局部斜率，半滿時單佔約一成，可用獨立光譜檢查。

   條件　編者推論，非實測物種比例。

## 未解與延伸問題

- 以光譜獨立估算的單佔占比，與斜率推論相容嗎？（編者延伸）
- 允許結合能分布後，逐次模型對留出溫度的預測是否仍較佳？（編者延伸）

## 重算範圍

已由論文擬合值推算條件式單佔比例及雙佔容量對應的中心密度。未重擬光譜。

逐次結合模型也能解釋等溫線，作者另以光譜支持反應次序。 多種位點混合會改變局部斜率與物種比例的關係。

## 可以推到哪裡

須先分離弱吸附並確認位點均質。

## 自己算一次

若半滿時全部位點都是單佔，局部斜率是多少？

理想極限的粒子數變異為零，所以斜率也趨零。

## 數值核對

已由論文擬合值推算條件式單佔比例及雙佔容量對應的中心密度。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-024/check.py

## 來源與查閱範圍

Kurtis M. Carsch, Henry Z. H. Jiang 等. Multigas adsorption with single-site cooperativity in a metal–organic framework (2025)。Science 期刊論文。讀可逆協同作用與不同氣體的對照。
https://doi.org/10.1126/science.ady2607

UC Berkeley. Breakthrough material captures industrial gases twice as efficiently (2025)。機構研究介紹。核對柏克萊化學團隊與材料名稱。
https://chemistry.berkeley.edu/news/breakthrough-material-captures-industrial-gases-twice-efficiently

Kurtis M. Carsch, Henry Z. H. Jiang 等. Multigas adsorption with single-site cooperativity in a metal–organic framework (2025)。研究團隊典藏全文。讀圖二、等溫線擬合段及圖四的自由能解釋。
https://perssongroup.lbl.gov/papers/carsch-et-al-2025-science.pdf

NIST. Multigas adsorption with single-site cooperativity in a metal–organic framework (2025)。合作機構書目與摘要。核對作者、化學證據與出版資訊。
https://www.nist.gov/publications/multigas-adsorption-single-site-cooperativity-metal-organic-framework

Kurtis M. Carsch, Henry Z. H. Jiang 等. Supplementary materials — single-site cooperativity (2025)。補充材料。查第三節統計力學、圖 S9 和表 S3 的替代擬合。
https://www.montana.edu/stadiegroup/documents/OOTSI.pdf

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-024
