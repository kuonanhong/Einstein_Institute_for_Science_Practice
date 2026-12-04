# 圓形侷限勢變成橢圓後，哪些原本被對稱性排除的軌域耦合會出現？
類別: 參考資料
來源: https://doi.org/10.1038/s41586-025-08620-z
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-048
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-048/check.py
關鍵字: G09-048、北京大學與北京師範大學、石墨烯、人造原子、軌域混成、避交叉
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

橢圓形變的最低角向分量帶有兩倍方位角。它能把相差兩個角動量單位的分量連起來。靠近簡併時，小耦合就能明顯改變空間圖樣。

## 研究與證據

Mao 等列北京大學量子材料科學中心，論文另列北京師範大學的共同研究團隊。

作者以掃描穿隧量測觀察石墨烯人造原子的準束縛態。隨侷限勢各向異性增加，混成態的能量分裂增大，並伴有可辨識的空間重分布。

## 小郭逐步推理

1. 同時放大兩個半徑不改變 η，可在不同大小的量子點間比較形狀。 η=(r₂−r₁)/(r₂+r₁)。

2. 把餘弦拆成兩個指數並用角向正交性，s 型分量因此可連到 d 型分量。 ⟨m′∣cos(2φ)∣m⟩=(δₘ′,ₘ₊₂+δₘ′,ₘ₋₂)/2。

3. 原圖半徑給 η≈0.158。教學例反推耦合 4 meV，若忽略失諧會估成 5 meV。

## 可以推到哪裡

二態模型展示選擇律與避交叉。真實石墨烯還有贗自旋、漏逸線寬及多軌域耦合，單看能量間距無法唯一反推耦合。

## 自己算一次

若裸失諧為 6 meV、實測分裂為 10 meV，二態模型給出的耦合是多少？

由平方差開根號再除二，得到 4 meV。

## 數值核對

原圖半徑給 η≈0.158。教學例反推耦合 4 meV，若忽略失諧會估成 5 meV。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-048/check.py

## 來源與查閱範圍

Yue Mao, Hui-Ying Ren, Xiao-Feng Zhou 等. Orbital hybridization in graphene-based artificial atoms (2025)。Nature。正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。
https://doi.org/10.1038/s41586-025-08620-z

Yue Mao, Hui-Ying Ren, Xiao-Feng Zhou 等. Orbital hybridization in graphene-based artificial atoms（作者稿） (2025)。arXiv 2509.04012，年份採首版。查讀量子點半徑、歸一化各向異性定義、掃描穿隧圖樣與能級分裂。下列是簡化角向投影。
https://arxiv.org/pdf/2509.04012

M. I. Katsnelson, K. S. Novoselov, A. K. Geim. Chiral tunnelling and the Klein paradox in graphene (2006)。Nature Physics。延伸對讀。閱讀石墨烯穿隧的角度依賴，追問準束縛態為何有有限線寬。
https://doi.org/10.1038/nphys384

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-048
