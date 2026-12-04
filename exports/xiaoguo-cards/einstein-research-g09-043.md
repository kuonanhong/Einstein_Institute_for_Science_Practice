# 單一時間軸上的相鄰採樣，如何同時呈現同一天內與相鄰兩天同一時刻的變化？
類別: 參考資料
來源: https://openreview.net/forum?id=ju_Uqw384Oq
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-043
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-043/check.py
關鍵字: G09-043、北京清華大學軟體學院、TimesNet、多週期、頻譜
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

先用頻譜峰估計週期，再按週期折疊序列。沿一個軸移動一步對應相鄰時刻，沿另一軸移動一步對應下一週期的相同相位。多個峰產生多種折法。

## 研究與證據

Wu、Hu、Liu 等作者列清華軟體學院與 BNRist。

作者把二維表徵用於預測、插補、異常偵測、分類等任務。在長期預測彙總表 Traffic 列，TimesNet 的 MSE 為 0.620、MAE 為 0.336。

## 小郭逐步推理

1. 各通道先取幅度再平均，避免相位相反直接抵消。 A(f)=mean通道 abs(FFT(X)ᶠ)。

2. 最後一列不足時補零，讓所有列長相同。 q=ceil(T/p)，補點數=qp−T。

3. 教學例補三點。Traffic 上 TimesNet 的 MSE 比 FEDformer 高 0.010，MAE 低 0.040，兩個指標的排序相反。

## 可以推到哪裡

若週期隨時間漂移，固定折疊會使相位逐列錯開。補零還可能影響邊界卷積。

## 自己算一次

若 T=97、f=4，折疊寬度與補點數是多少？

寬度為 25，需要四列，最後補三點。跨列實際位移比理想週期 24.25 多 0.75 點。

## 數值核對

教學例補三點。Traffic 上 TimesNet 的 MSE 比 FEDformer 高 0.010，MAE 低 0.040，兩個指標的排序相反。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-043/check.py

## 來源與查閱範圍

Haixu Wu, Tengge Hu, Yong Liu 等. TimesNet: Temporal 2D-Variation Modeling for General Time Series Analysis (2023)。ICLR 2023。正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。
https://openreview.net/forum?id=ju_Uqw384Oq

Haixu Wu, Tengge Hu, Yong Liu 等. TimesNet: Temporal 2D-Variation Modeling for General Time Series Analysis（作者稿） (2022)。arXiv 2210.02186v3，年份採首版。讀週期擷取、二維重排、振幅加權公式及長期預測彙總表。
https://arxiv.org/pdf/2210.02186v3

thuml. thuml/TimesNet 作者程式 (null)。作者專案入口。延伸對讀。檢視週期選擇與二維卷積的實作入口。
https://github.com/thuml/TimesNet

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-043
