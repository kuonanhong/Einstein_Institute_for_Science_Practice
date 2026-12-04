# 如果模型把恢復力低估 19%，聲子頻率也低 19% 嗎？
類別: 參考資料
來源: https://doi.org/10.1038/s41524-024-01500-6
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-009
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-009/check.py
關鍵字: G09-009、加州大學柏克萊分校與勞倫斯柏克萊國家實驗室、原子間勢能、聲子、CHGNet、勢能面軟化、密度泛函理論
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

若同一穩定模式在簡諧範圍內等比例縮放，頻率只低 10%。

## 研究與證據

Deng、Ceder 等在原文列柏克萊與勞倫斯柏克萊國家實驗室隸屬。

圖五中，M3GNet、CHGNet、MACE 的力軟化比例依序為 93.0%、98.1%、96.5%。

## 小郭逐步推理

1. 力對位移的負斜率給出剛度。

2. 頻率和剛度平方根成正比，√0.81=0.90。

3. 論文圖五報告 CHGNet 在 98.1% 材料顯示軟化。下載的參考檔有 979 個材料鍵，缺少模型預測力，無法由這份檔案直接重算該比例。

## 可以推到哪裡

跨化合物的軟化發生率無法代入單模剛度公式。

## 自己算一次

若負責同一模態的剛度只剩四分之一，頻率剩多少？

質量固定時剩一半。

## 數值核對

已核對作者公開檔案，讀得 979 個材料鍵、9,308 個構形與 214,554 個 DFT 力分量。原檔沒有三模型的預測力。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-009/check.py

## 來源與查閱範圍

Bowen Deng, Yunyeong Choi, Peichen Zhong, Janosh Riebesell, Shashwat Anand, Zhuohan Li, KyuJung Jun, Kristin A. Persson, Gerbrand Ceder. Systematic softening in universal machine learning interatomic potentials (2025)。npj Computational Materials 11, 9。核對圖四聲子與圖五高能態力的不同樣本。
https://doi.org/10.1038/s41524-024-01500-6

Bowen Deng, Yunyeong Choi, Peichen Zhong, Janosh Riebesell, Shashwat Anand, Zhuohan Li, KyuJung Jun, Kristin A. Persson, Gerbrand Ceder. Systematic softening in universal machine learning interatomic potentials (2025)。研究室典藏全文。讀圖四、圖五及資料說明，核對基準與分母。
https://ceder.berkeley.edu/publications/2025_Bowen_PES-softening.pdf

Deng, Bowen. WBM high energy states (2024)。Figshare。下載並核對 Figshare 原檔 50005317。逐構形檢查欄位、原子數及力分量，按材料計算迴歸分母。
https://doi.org/10.6084/m9.figshare.27307776

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-009
