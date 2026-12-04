# 如何在兩個小紅點中區分宿主星光、被遮蔽的吸積源與可能的演化階段？
類別: 參考資料
來源: https://doi.org/10.1038/s41550-026-02885-8
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-049
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-049/check.py
關鍵字: G09-049、北京大學科維理研究所與國際合作團隊、小紅點、JWST、活動星系核、X射線
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

先把空間上延展的光與點源分開，再以寬線及高能輻射檢查中心吸積。多波段觀測支持正在顯露的活動星系核。要驗證演化順序還需要母體樣本與選擇函數。

## 研究與證據

Fu、Zhang、Jiang 等列北京大學天文系與科維理研究所。團隊對照 JWST 光譜、影像及其他波段。

Fu 等研究兩個具有小紅點光譜特徵、同時有 X 光、電波及中紅外訊號的天體。作者稿列出兩者的 2–10 keV 觀測光度為 2.6×10⁴⁴ 與 8.9×10⁴⁴ erg/s。

## 小郭逐步推理

1. 點源和延展宿主都要先與相同的點擴散函數卷積才能比較。 Iλ=Pλ∗(aλδ+Gλ)+噪音。

2. 吸收隨能量改變，光譜曲率因此能限制柱密度。 Fobs(E)=Fint(E) exp[−Nᴴσ(E)]。

3. 依作者稿重算觀測光度比為 3.423。若第二源多承受 ln 2 的光深，模型中的內禀比為 6.846。

## 可以推到哪裡

兩個特選天體能支持過渡階段假說。若視線傾角或吸收柱密度不同，同類系統也可能展現不同光譜，樣本本身無法給出演化壽命。

## 自己算一次

若第二個天體的有效光深多 ln 2，內禀光度比是多少？

需要把觀測比值再乘二，約為 6.85。

## 數值核對

依作者稿重算觀測光度比為 3.423。若第二源多承受 ln 2 的光深，模型中的內禀比為 6.846。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-049/check.py

## 來源與查閱範圍

Shuqi Fu, Zijian Zhang, Danyang Jiang 等. The discovery of two little red dots in transition into quasars (2026)。Nature Astronomy。正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。
https://doi.org/10.1038/s41550-026-02885-8

Shuqi Fu, Zijian Zhang, Danyang Jiang 等. Discovery of two little red dots transitioning into quasars（作者稿第一版） (2025)。arXiv 2512.02096v1，年份採首版。查讀作者稿影像分解、Chandra 光度與吸收柱密度段落，並核對 2026 年正式篇名。算例沿用作者稿第一版的數值。
https://arxiv.org/pdf/2512.02096v1

Xue-Bing Wu, Feige Wang, Xiaohui Fan 等. An ultraluminous quasar with a twelve-billion-solar-mass black hole at redshift 6.30 (2015)。Nature。核對篇名與書目，供比較相關方法及測量背景。
https://doi.org/10.1038/nature14241

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-049
