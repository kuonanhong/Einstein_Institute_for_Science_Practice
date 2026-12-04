# 預測有九成長期覆蓋率，為何這一週仍可能天天失準？
類別: 參考資料
來源: https://www.jmlr.org/papers/v25/22-1218.html
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-002
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-002/check.py
關鍵字: G09-002、史丹佛大學統計研究團隊、共形預測、線上學習、分布漂移、DtACI、分位損失
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

固定步長的誤差可以跨期抵銷，整段平均掩蓋轉折附近的集中失準。

## 研究與證據

Isaac Gibbs 與 Emmanuel Candès 在 JMLR 作者頁均列 Stanford University。

DtACI 動態選步長，論文分析局部時間區間的分位損失。

## 小郭逐步推理

1. 錯一次就降低名目錯失率，讓下一次區間變寬。

2. 目標 0.1、起點 0.10，步長 0.01 和 0.1 分別把水準降到 0.091 和 0.010。

3. DtACI 讓多種速度共存，用分位損失更新抽取機率。

## 可以推到哪裡

仍要逐窗看覆蓋與寬度，尤其是分布突變附近。

## 自己算一次

只有兩個專家，均勻分享比率為 0.06，最弱專家還有多少機率？

至少 0.06/2=3%，另加其原本保留的份額。

## 數值核對

教學算例執行兩種步長的單輪更新，核對錯失後的名目水準與分享機率。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-002/check.py

## 來源與查閱範圍

Isaac Gibbs, Emmanuel Candès. Conformal Inference for Online Prediction with Arbitrary Distribution Shifts (2024)。JMLR 25。核對出版紀錄，閱讀演算法一及模擬對照。
https://www.jmlr.org/papers/v25/22-1218.html

Isaac Gibbs, Emmanuel Candès. Adaptive Conformal Inference Under Distribution Shift (2021)。NeurIPS。從原始 ACI 更新理解固定步長。
https://papers.neurips.cc/paper_files/paper/2021/file/0d441de75945e5acbc865406fc9a2559-Paper.pdf

Isaac Gibbs, Emmanuel Candès. Conformal Inference for Online Prediction with Arbitrary Distribution Shifts (2022)。作者稿初次提交年份。辨認同一研究的作者稿。
https://arxiv.org/abs/2208.08401

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-002
