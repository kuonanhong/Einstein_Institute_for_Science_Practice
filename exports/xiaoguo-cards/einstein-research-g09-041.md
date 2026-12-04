# 如何把擴散常微分方程中可以精確處理的部分抽出來，節省神經網路呼叫？
類別: 參考資料
來源: https://proceedings.neurips.cc/paper_files/paper/2022/hash/260a14acce2a89dad36adc8eefe7c59e-Abstract-Conference.html
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-041
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-041/check.py
關鍵字: G09-041、北京清華大學與中國人民大學、擴散模型、指數積分器、DPM-Solver
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

先把狀態除以訊號尺度，再用半對數訊噪比當時間。線性傳播與指數權重可解析積分，只需近似沿途的網路輸出。

## 研究與證據

Lu、Zhu 等作者列清華大學電腦科學與技術系，合作者另列中國人民大學。

作者在 CIFAR-10 報告呼叫 10 與 20 次的 FID 分別為 4.70 與 2.87。論文用不同階數配置分配有限呼叫次數。

## 小郭逐步推理

1. 反向取樣由低訊噪比走向高訊噪比。 λ=ln(α/σ)，h=λₜ−λₛ。

2. 積分上下限為兩端的 λ 值，網路輸出隨軌跡改變。 xₜ/αₜ=xₛ/αₛ−∫[λₛ, λₜ] exp(−λ) ε(λ) dλ。

3. 教學例得到 1.8。論文兩個 FID 相差 1.83，較低值相對下降約 38.94%。

## 可以推到哪裡

FID 反映整個生成樣本分布。積分階數描述局部數值誤差，兩者之間還隔著模型偏差與評估樣本量。

## 自己算一次

若 h=ln 2，指數積分中的 expm1(h) 等於多少？

等於 1，所以第一階噪音修正項是 −σₜ εₛ。

## 數值核對

教學例得到 1.8。論文兩個 FID 相差 1.83，較低值相對下降約 38.94%。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-041/check.py

## 來源與查閱範圍

Cheng Lu, Yuhao Zhou, Fan Bao 等. DPM-Solver: A Fast ODE Solver for Diffusion Probabilistic Model Sampling in Around 10 Steps (2022)。NeurIPS 2022。正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。
https://proceedings.neurips.cc/paper_files/paper/2022/hash/260a14acce2a89dad36adc8eefe7c59e-Abstract-Conference.html

Cheng Lu, Yuhao Zhou, Fan Bao 等. DPM-Solver: A Fast ODE Solver for Diffusion Probabilistic Model Sampling in Around 10 Steps（作者稿） (2022)。arXiv 2206.00927v3，年份採首版。讀命題中的擴散 ODE 積分表示、第一階更新、CIFAR-10 摘要指標。
https://arxiv.org/pdf/2206.00927v3

LuChengTHU. LuChengTHU/dpm-solver 作者程式 (null)。作者專案入口。延伸對讀。比較單步與多步更新的模型呼叫次數。
https://github.com/LuChengTHU/dpm-solver

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-041
