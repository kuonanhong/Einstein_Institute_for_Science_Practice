# 長序列預測中，為什麼週期訊號可以用少量延遲來聚合？
類別: 參考資料
來源: https://proceedings.neurips.cc/paper/2021/hash/bcc0d400288793e8bdcd7c19a8ac0c2b-Abstract.html
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-042
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-042/check.py
關鍵字: G09-042、北京清華大學軟體學院、Autoformer、自相關、傅立葉變換
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

重複波形讓相關函數在週期倍數處產生峰。模型以快速傅立葉變換一次算出所有循環延遲的分數，再選少數峰對整段序列做加權平移。

## 研究與證據

Wu、Xu、Wang、Long 的作者稿列清華軟體學院與 BNRist。

作者把趨勢分解放進模型。在多變量預測表的 ETT、預測長度 96 一列，Autoformer 與 Informer 的均方誤差為 0.255 和 0.365。

## 小郭逐步推理

1. 移動平均提供局部趨勢，剩餘波動較容易顯出重複結構。 S=X−AvgPool(X)。

2. 把延遲和式代入離散變換，移位因子分離後得到逐頻相乘。 R=IFFT(FFT(Q)·FFT(K)*)。

3. 教學例在延遲 4 得到 4，在延遲 2 得到 −4。原表該列 MSE 相對減少 30.14%。

## 可以推到哪裡

循環平移會把視窗兩端接起來。若資料含突發轉折，延遲峰也可能來自端點或諧波。

## 自己算一次

序列 1,0,−1,0 重複兩次，其延遲 4 和 2 的未正規化自相關各是多少？

延遲 4 對齊同號，得 4。延遲 2 對齊相反號，得 −4。

## 數值核對

教學例在延遲 4 得到 4，在延遲 2 得到 −4。原表該列 MSE 相對減少 30.14%。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-042/check.py

## 來源與查閱範圍

Haixu Wu, Jiehui Xu, Jianmin Wang, Mingsheng Long. Autoformer: Decomposition Transformers with Auto-Correlation for Long-Term Series Forecasting (2021)。NeurIPS 2021。正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。
https://proceedings.neurips.cc/paper/2021/hash/bcc0d400288793e8bdcd7c19a8ac0c2b-Abstract.html

Haixu Wu, Jiehui Xu, Jianmin Wang, Mingsheng Long. Autoformer: Decomposition Transformers with Auto-Correlation for Long-Term Series Forecasting（作者稿） (2021)。arXiv 2106.13008v5，年份採首版。查讀序列分解、自相關機制與多變量預測表 ETT 的 96 步列。
https://arxiv.org/pdf/2106.13008v5

thuml. thuml/Autoformer 作者程式 (null)。作者專案入口。延伸對讀。檢視移動平均兩端如何補值及延遲方向。
https://github.com/thuml/Autoformer

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-042
