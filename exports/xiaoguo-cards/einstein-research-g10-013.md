# 同一個二硫化鉬角落，為什麼換一個效率分母，最佳激發波段就反轉？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-025-62284-x
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-013
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-013/check.py
關鍵字: G10-013、慕尼黑大學（LMU）、半導體光譜、光電化學、光子通量、二硫化鉬局部效率
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

外量子效率按入射光子計算，內量子效率只計被吸收的光子。C 共振吸收較多，能讓每個入射光子的平均產出較高。改按已吸收光子比較，A 共振的轉換效率反而較高。

## 影音導讀

[分章播放](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-013) · [影片 MP4](<https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-013.mp4>) · [繁中逐字稿](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-013.md) · [字幕 VTT](https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/lectures/G10-013.vtt)

- 0:00 研究問題
- 0:25 研究證據
- 0:58 逐步推導
- 2:39 數值核對
- 3:30 證據限制
- 3:47 延伸研究
- 3:55 自我測驗
- 4:12 解答與來源

## 研究與證據

Olivier Henrotte、Seryio Saris 等署名 LMU 物理學院慕尼黑奈米研究所。

單層 MoS₂ 的角落、邊緣及基面呈現不同光催化活性。作者在激發位置與反應讀出分離約 80 μm 時仍觀察到響應。

## 小郭逐步推理

1. 把入射光子想成兩次抽樣。先看有幾個被材料吸收，再看吸收後有幾個產生可量測的反應電子。

2. C 在第一步的優勢足以抵銷第二步的劣勢，因此按入射數計算時領先。

3. 若目標是研究界面轉移，先校正吸收。若目標是固定功率下的總產出，再放回波長與吸收。

## 公式與成立條件

1. 把功率轉為光子通量

   Φ入=Pλ/(hc)

   以每秒能量除以單光子能量。兩個波長即使功率相同，光子通量也不同。

   條件　窄頻照明，採用樣品位置校準功率及一致面積。

2. 估算有效反應速率

   Jₑ=abs(I光−I暗)/(eη收)

   先扣背景，再把庫侖每秒換為電子每秒。若改報產物分子數，還要除以每分子涉及的電子數並考慮副反應。

   條件　示範線性電流讀出，實際探針幾何與收集校正依原文。

3. 比較兩種效率

   EQE=Jₑ/Φ入，IQE=Jₑ/(αΦ入)=EQE/α

   在相同反應速率及計數口徑下，分母只差吸收分率。若已知兩效率，可逆推出研究使用的有效吸收。

   條件　α 是吸收分率而非光密度，反射、透射與基板干涉要分別處理。

4. 逆推角落的吸收差

   αA=0.13/1.04，αC=0.21/0.57

   百分號上下消去，得到約 12.5% 與 36.8%。後者接近前者三倍，足以改變外效率排序。

   條件　兩個效率數值已取整。逆推是內部一致性檢查。

5. 寫出排序翻轉條件

   EQE꜀/EQEₐ=(α꜀/αₐ)(IQE꜀/IQEₐ)>1

   即使 IQEₐ/IQE꜀ 約 1.82，只要吸收比超過它，C 仍可在每入射光子產出上領先。

   條件　比較同一位置與穩定線性響應區，無飽和或照明歷史差異。

## 未解與延伸問題

- 若在相同吸收光子通量下比較，角落相對基面的優勢還剩多少？（編者延伸）
- 時間解析的延遲與偏壓依賴能否區分長距離響應的不同輸運途徑？（編者延伸）

## 重算範圍

由公開角落效率逆推吸收分率並核算兩種效率比。未獨立量出吸收或重建空間地圖。 其餘研究流程尚待執行。

角落在 A、C 共振的外量子效率分別約 0.13%、0.21%，內量子效率約 1.04%、0.57%，排序顛倒。 這是特定位置與校正條件下的數字，整片材料平均須按照明與吸收重新加權。

## 可以推到哪裡

這段距離涉及電荷輸運與量測幾何，不能直接當成單一激子的擴散長度。這是特定位置與校正條件下的數字，整片材料平均須按照明與吸收重新加權。

## 自己算一次

只知道內量子效率較高，是否就能選出固定入射功率下產出最多的波長？

還需要吸收分率及單光子能量。固定功率下的電子產出與 λ α IQE 成正比。

## 數值核對

由公開角落效率逆推吸收分率並核算兩種效率比。未獨立量出吸收或重建空間地圖。 程式輸出 推回 A、C 吸收率 12.50%、36.84%，外效率 C/A=1.615，內效率 A/C=1.825。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-013/check.py

## 來源與查閱範圍

Olivier Henrotte, Seryio Saris, Franz Gröbmeyer, Christoph G Gruber 等. Spatially resolved photocatalytic active sites and quantum efficiency in a 2D semiconductor (2025)。Nature Communications 原始研究。查讀期刊全文的研究設計、圖 2–4 的空間圖、光譜與量子效率與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及近似估算。
https://doi.org/10.1038/s41467-025-62284-x

Olivier Henrotte, Seryio Saris, Franz Gröbmeyer, Christoph G Gruber 等. 作者與機構署名 · Spatially resolved photocatalytic active sites and quantum efficiency in a 2D semiconductor (2025)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Olivier Henrotte、Seryio Saris 等署名 LMU 物理學院慕尼黑奈米研究所。
https://pmc.ncbi.nlm.nih.gov/articles/PMC12297338/

Teng-Xiang Huang, Bin Dong, Seth L. Filbrun, Aisha Ahmad Okmi 等. Single-molecule photocatalytic dynamics at individual defects in two-dimensional layered materials (2021)。Science Advances · 延伸文獻。由主文參考資料第 27 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1126/sciadv.abj4452

Diana Y. Qiu, Felipe H. da Jornada, Steven G. Louie. Optical Spectrum of MoS 2 : Many-Body Effects and Diversity of Exciton States (2013)。Physical Review Letters · 延伸文獻。由主文參考資料第 42 筆追溯，核對原文引用脈絡與 Crossref 書目。此處只用於延伸閱讀。
https://doi.org/10.1103/PhysRevLett.111.216805

. 光譜、光電化學量測與模擬資料。論文所列公開入口。依主文資料或程式可用性聲明定位。未驗收外部檔案，版本與授權以典藏為準。
https://doi.org/10.5281/zenodo.15806414

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-013
