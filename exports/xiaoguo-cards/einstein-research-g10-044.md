# 在單一長度量到近乎完全的邊緣轉移，足以判定傳輸穩健嗎？
類別: 參考資料
來源: https://doi.org/10.1038/s41467-025-67693-6
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-044
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-044/check.py
關鍵字: G10-044、清華大學（北京）、超絕熱、拓樸泵浦、波導
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

共振也能在特定長度完全轉移。改變傳播長度和波長，才能檢查轉移依賴精準脈衝面積還是沿瞬時模態跟隨。

## 研究與證據

原文作者列有 State Key Laboratory of Precision Measurement Technology and Instruments, Department of Precision Instrument, Tsinghua University, Beijing, China。此處按共同署名歸類。

作者在調變波導陣列比較三種方案。圖 2 的共振轉移對長度敏感，超絕熱方案在較長樣品仍能把光送到另一端。 文中報告相對傳統絕熱泵浦約二十倍的尺度縮減，並討論 650 至 920 nm 的高效率區間。比較時應對齊各方案的目標轉移率及參考長度。

## 小郭逐步推理

1. 文中報告相對傳統絕熱泵浦約二十倍的尺度縮減，並討論 650 至 920 nm 的高效率區間。比較時應對齊各方案的目標轉移率及參考長度。

2. 去掉共同相位後，失諧與耦合決定旋轉軸。 i∂zψ=(Δσz/2+κσx)ψ。

3. 基底本身隨 z 轉動，微分產生非對角耦合。 H旋=gσz/2−θ′σy/2。

4. 理想共振對照在 40、60 mm 的轉移率分別為 1、0.5。

## 可以推到哪裡

兩模約化忽略體模和損耗，以下的均勻耦合只建立共振對照。論文的高階基底變換須用實際波導參數重建。

## 自己算一次

把整條軌跡壓縮一半，補償項如何變化？

同一歸一化位置的 θ′ 加倍，所需耦合強度也加倍。

## 數值核對

理想共振對照在 40、60 mm 的轉移率分別為 1、0.5。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-044/check.py

## 來源與查閱範圍

Wu JL, Xiao KH, Ni X 等. Superadiabatic topological pumping on photonic chips (2025)。Nature Communications。原始研究，出版版本與正文圖表對讀。
https://doi.org/10.1038/s41467-025-67693-6

Wu JL, Xiao KH, Ni X 等. Superadiabatic topological pumping on photonic chips（公開全文） (2025)。PubMed Central。圖 1 邊緣模與基底、圖 2 的 40 和 60 mm 樣品、圖 3 波長掃描。
https://pmc.ncbi.nlm.nih.gov/articles/PMC12847713/

Xiang Ni, Simon Yves, Alex Krasnok 等. Topological Metamaterials (2023)。Chemical Reviews。延伸閱讀。此處依主文參考書目與 Crossref 核對書目，推導以主文和明列的教學假設為準。
https://doi.org/10.1021/acs.chemrev.2c00800

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-044
