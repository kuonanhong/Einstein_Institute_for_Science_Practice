# 把每個變量的一整段歷史當成一個 token，會怎樣改變注意力的意義與成本？
類別: 參考資料
來源: https://proceedings.iclr.cc/paper_files/paper/2024/hash/2ea18fdc667e0ef2ad82b2b4d65147ad-Abstract-Conference.html
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-044
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-044/check.py
關鍵字: G09-044、北京清華大學軟體學院與螞蟻集團、iTransformer、多變量預測、注意力矩陣
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

注意力矩陣改為比較變量的歷史表徵。變量數比時間長度少時，分數矩陣縮小。若有大量感測器且只看短視窗，成本關係會倒轉。

## 研究與證據

Liu、Hu、Zhang 等列清華軟體學院，論文另列螞蟻集團合作者。

作者的長期預測表在 ECL 上列出 iTransformer 的平均 MSE 0.178、TimesNet 0.192。兩者在該表使用相同的評估任務。

## 小郭逐步推理

1. 每個變量保留完整時間順序。 X∈ℝ^(T×N)，xᵢ=X[:,i]。

2. 兩個變量的歷史先各自投影，再做內積，每一列在所有鍵上正規化。 A=softmax列(QKᵀ/√dₖ)∈ℝ^(N×N)。

3. N=24、T=96 時元素比為 1/16，N=192 時為 4。ECL 表列 MSE 相對下降 7.29%。

## 可以推到哪裡

注意力權重隨輸入改變，還受正規化與其他變量影響。僅憑高權重無法識別因果方向。

## 自己算一次

T=96、N=192 時，倒置後的分數矩陣有多大？

每頭有 36,864 個元素，是原來 9,216 個的四倍。總執行時間還包含投影等成本。

## 數值核對

N=24、T=96 時元素比為 1/16，N=192 時為 4。ECL 表列 MSE 相對下降 7.29%。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-044/check.py

## 來源與查閱範圍

Yong Liu, Tengge Hu, Haoran Zhang 等. iTransformer: Inverted Transformers Are Effective for Time Series Forecasting (2024)。ICLR 2024。正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。
https://proceedings.iclr.cc/paper_files/paper/2024/hash/2ea18fdc667e0ef2ad82b2b4d65147ad-Abstract-Conference.html

Yong Liu, Tengge Hu, Haoran Zhang 等. iTransformer: Inverted Transformers Are Effective for Time Series Forecasting（作者稿） (2023)。arXiv 2310.06625v4，年份採首版。讀倒置嵌入與注意力模組、ECL 長期預測表及多變量實驗討論。
https://arxiv.org/pdf/2310.06625v4

thuml. thuml/iTransformer 作者程式 (null)。作者專案入口。延伸對讀。檢視變量嵌入與跨變量注意力的程式入口。
https://github.com/thuml/iTransformer

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-044
