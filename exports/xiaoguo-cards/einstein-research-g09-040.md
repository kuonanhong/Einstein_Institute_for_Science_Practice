# 零外加磁場時霍爾電阻已接近 h/e²，為什麼霍爾電導仍低於 e²/h？
類別: 參考資料
來源: https://doi.org/10.1126/science.1234414
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-040
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-040/check.py
關鍵字: G09-040、北京清華大學與中國科學院物理研究所、量子反常霍爾、磁性拓樸絕緣體、張量反演
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

薄膜沿電流方向仍有耗散。兩個方向的電場同時參與矩陣反演，縱向電阻的平方會進入分母。即使橫向值恰為一個電阻量子，仍會留下二階修正。

## 研究與證據

Chang、Xue 等作者列清華物理系，另有中科院與史丹佛合作者。

在約 30 mK 與電中性閘壓附近，作者量到零場縱向片電阻約 0.098 h/e²，霍爾角約 84.4°，並報告約 0.987 e²/h 的橫向電導平台。

## 小郭逐步推理

1. 磁化破壞時間反演，允許反對稱的橫向項。 ρ=[[x,−y],[y,x]]。

2. 由 E=ρJ 解回 J，得到橫向電導。 gₓᵧ=y/(x²+y²)。

3. 以取整橫向值算得 gₓᵧ 約 0.9905，霍爾角約 84.4°。保留與原文平台相差約 0.0035 的結果。

## 可以推到哪裡

平台支持手徵邊緣輸運。單一電阻比值無法區分殘餘體導電、磁疇與接點混合。

## 自己算一次

若 x 減半且 y 固定為 1，電導偏差約剩多少？

首階偏差隨 x² 變化，約剩四分之一。

## 數值核對

以取整橫向值算得 gₓᵧ 約 0.9905，霍爾角約 84.4°。保留與原文平台相差約 0.0035 的結果。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-040/check.py

## 來源與查閱範圍

Cui-Zu Chang, Jinsong Zhang, Xiao Feng 等. Experimental Observation of the Quantum Anomalous Hall Effect in a Magnetic Topological Insulator (2013)。Science。正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。
https://doi.org/10.1126/science.1234414

Cui-Zu Chang, Jinsong Zhang, Xiao Feng 等. Experimental Observation of the Quantum Anomalous Hall Effect in a Magnetic Topological Insulator（作者稿） (2016)。arXiv 1605.08829，年份採首版。對照圖 2A–D 的零場閘壓掃描與電導換算，並讀高場耗散討論。
https://arxiv.org/pdf/1605.08829

Rui Yu, Wei Zhang, Hai-Jun Zhang 等. Quantized Anomalous Hall Effect in Magnetic Topological Insulators (2010)。Science。核對篇名與書目，供比較相關方法及測量背景。
https://doi.org/10.1126/science.1187485

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-040
