# 最細的塵埃影像能否替氣體速度場保證相同的空間解析度？
類別: 參考資料
來源: https://doi.org/10.1093/pasj/psaf010
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-030
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-030/check.py
關鍵字: G10-030、東京大學、ADF22.A1、ALMA、JWST、旋轉盤
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

塵埃圖能定位候選結構。要量測棒流，必須把同一速度盤通過碳線的波束與頻道響應。

## 研究與證據

東京大學理學部介紹共同研究者 Kotaro Kohno參與的 SSA22 星系研究。

作者稿報告旋轉速度約 530±10 km/s，並從多波段影像辨認棒與旋臂。

## 小郭逐步推理

1. 分開追蹤成分

2. 換算各波束面積

3. 在立方資料中前向模擬

## 可以推到哪裡

波束面積不能告訴我們干涉儀漏掉多少瀰漫通量。

## 自己算一次

兩軸寬各加倍，固定梯度下混合方差如何？

協方差放大四倍，混合方差也放大四倍。

## 數值核對

把表 1 七個波束換成 kpc 雙軸與高斯有效面積。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-030/check.py

## 來源與查閱範圍

Hideki Umehata, Charles C Steidel, Ian Smail, Mark Swinbank 等. ADF22-WEB: A giant barred spiral starburst galaxy in the z = 3.1 SSA22 protocluster core (2025)。Publications of the Astronomical Society of Japan 原始研究。核對作者稿表 1 七種合成波束、角尺度及旋轉盤結果。
https://doi.org/10.1093/pasj/psaf010

Hideki Umehata, Charles C Steidel, Ian Smail, Mark Swinbank 等. arXiv 2410.22155 · 早期巨型棒旋星系的解析度帳本 (2024)。同篇作者稿。與主文同一研究，供定位公式與圖表。核對作者稿表 1 七種合成波束、角尺度及旋轉盤結果。
https://arxiv.org/pdf/2410.22155

ALMA. ALMA Science Archive (null)。資料入口。可用表 1 的 2019.1.00008.S 和 2021.1.01406.S 尋找連續譜與譜線。
https://almascience.eso.org/aq/

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-030
