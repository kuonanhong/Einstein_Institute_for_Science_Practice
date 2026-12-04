# 為什麼重力波形先約束帶紅移的質量？把兩個分量質量的中位數相加，又會漏掉什麼？
類別: 參考資料
來源: https://doi.org/10.3847/2041-8213/ae0c9c
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-054
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-054/check.py
關鍵字: G09-054、加州理工學院 LIGO 實驗室與 LIGO、Virgo、KAGRA 合作組、GW231123、LIGO、重力波、啁啾質量
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

宇宙膨脹拉長到達時間，波形中的質量時間尺度也乘上 1+z。要估源端質量須結合距離與宇宙學。總質量的可信區間還要保留兩個分量的後驗相關。

## 研究與證據

論文列加州理工學院 LIGO 實驗室等機構，訊號由兩座 LIGO 觀測站記錄。

合作組報告源端分量質量中心值約為 137 與 101 個太陽質量，紅移中心值約 0.40。論文給出的總質量範圍為 190–265 個太陽質量。

## 小郭逐步推理

1. 兩分量同乘一個常數時，η 保持不變。 M=m₁+m₂，η=m₁m₂/M²。

2. 係數的質量冪次決定時間伸長如何映射到質量。 df/dt=(96/5)π^(8/3)(Gℳ/c³)^(5/3) f^(11/3)。

3. 兩個中心值相加為 238 個太陽質量。對應探測器總質量約 333.2 個太陽質量，對稱質量比約 0.244。

## 可以推到哪裡

這類大質量訊號在可觀測頻帶的旋近段短，進動、自旋與合併波形的模型差異會影響推論。下列最低階公式只用於說明尺度。

## 自己算一次

若只知道探測器質量 333.2 個太陽質量，紅移從 0.40 改為 0.70，源端總質量會是多少？

333.2 除以 1.70 得 196 個太陽質量。這說明紅移推斷會連動改變源端尺度。

## 數值核對

兩個中心值相加為 238 個太陽質量。對應探測器總質量約 333.2 個太陽質量，對稱質量比約 0.244。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-054/check.py

## 來源與查閱範圍

LIGO Scientific Collaboration、Virgo Collaboration、KAGRA Collaboration. GW231123: A Binary Black Hole Merger with Total Mass 190–265 M☉ (2025)。The Astrophysical Journal Letters。正式出版紀錄。技術導讀依下列作者稿，年份採正式上線或會議年。
https://doi.org/10.3847/2041-8213/ae0c9c

LIGO Scientific Collaboration、Virgo Collaboration、KAGRA Collaboration. GW231123: A Binary Black Hole Merger with Total Mass 190–265 M☉（作者稿） (2025)。arXiv 2507.08219v3，年份採首版。讀摘要、源端參數與波形系統誤差討論。比較同組早期 GW150914 論文的質量標示。
https://arxiv.org/pdf/2507.08219v3

LIGO Scientific Collaboration、Virgo Collaboration. Observation of Gravitational Waves from a Binary Black Hole Merger (2016)。Physical Review Letters。核對篇名與書目，供比較相關方法及測量背景。
https://doi.org/10.1103/physrevlett.116.061102

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-054
