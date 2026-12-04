# 想把下一筆的平均漏標損失控制在一成，99 筆校準資料可以用滿一成預算嗎？
類別: 參考資料
來源: https://openreview.net/forum?id=33XGfHLtZg
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-011
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-011/check.py
關鍵字: G09-011、加州大學柏克萊分校與 MIT、史丹佛等合作團隊、共形風險控制、CRC、可交換性、單調損失、有限樣本
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

若單筆損失最多為 1，先替第 100 筆預留 1，校準總和最多為 9。

## 研究與證據

ICLR 正式稿列第一作者 Anastasios N. Angelopoulos 屬柏克萊，Bates、Fisch 屬 MIT，Lei 屬史丹佛，Schuster 屬 Google Research。

定理一對可交換的有界單調損失給出下一筆期望損失上界。

## 小郭逐步推理

1. 整體風險預算為 100×0.1=10。

2. 預留後選出的集合至少和看過全部資料才選的集合一樣保守。

3. 可交換性讓最後一筆在全知規則下的期望等於整體平均。

## 可以推到哪裡

保證跨校準集取平均，沒有逐個群體同時達標的承諾。

## 自己算一次

n=49、B=1、α=0.1，二元損失最多容許幾次錯誤？

50×0.1−1=4 次。

## 數值核對

逐一枚舉十種留一方式。目標 0.25 時，預留規則的平均損失為 0.2，直接校準則為 0.3。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-011/check.py

## 來源與查閱範圍

Anastasios N. Angelopoulos, Stephen Bates, Adam Fisch, Lihua Lei, Tal Schuster. Conformal Risk Control (2024)。ICLR 2024。讀正式稿式四、定理一與非單調反例。
https://openreview.net/forum?id=33XGfHLtZg

Anastasios N. Angelopoulos, Stephen Bates, Adam Fisch, Lihua Lei, Tal Schuster. Conformal Risk Control (2024)。會議全文，與主文同篇。由首頁核對隸屬，逐行對讀定理一的交換性步驟。
https://openreview.net/pdf?id=33XGfHLtZg

Anastasios N. Angelopoulos. Conformal Risk Control for Non-Monotonic Losses (2026)。延伸作者稿。查核延伸提出的非單調問題，原定理仍按原假設讀。
https://arxiv.org/abs/2602.20151

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-011
