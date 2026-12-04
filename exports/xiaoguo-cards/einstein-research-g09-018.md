# 里德堡鏈裡少了一條譜線，怎麼區分能級缺失與奇偶選擇定則？
類別: 參考資料
來源: https://doi.org/10.1038/s41586-026-10904-x
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G09-018
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G09-018/check.py
關鍵字: G09-018、慕尼黑工業大學（TUM）、有限尺寸標度、反射對稱、時變微擾、共形場論
消化日期: 2026-12-05
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

把調制圖樣從反射對稱換成反對稱。若原先看不見的峰只在後者出現，就能確認它屬於另一個對稱扇區。再看能隙比隨鏈長和邊界條件的變化，才能辨識臨界場論。

## 研究與證據

Michael Knap 列 TUM 自然科學學院物理系。這是與里德堡原子實驗團隊合作的研究。

臨界伊辛鏈的偶反射譜符合 2、4、6、8 的比例，局部反對稱驅動另揭示 3、5、7 的奇反射序列。

## 小郭逐步推理

1. 驅動的空間圖樣決定它能連接哪些態。若初態為偶，反射對稱的調制只能連到偶態，反對稱調制則選出奇態。

2. 開鏈臨界能隙的主尺度與速度成正比、與鏈長成反比。相同邊界下取能隙比，可以消去這兩項。

3. 以同一偶首峰為基準，首個奇峰預期落在 1.5 倍。再改變鏈端條件，檢查譜是否沿三臨界理論預期移動。

## 可以推到哪裡

這些整數描述可見低能躍遷，某些後裔的簡併仍可能無法分辨。有限尺寸、失諧與次近鄰耦合會改變實測比值。

## 自己算一次

只測到同扇區能隙比 2，可以唯一指認伊辛臨界點嗎？

固定邊界的三臨界伊辛也能給 2。可追加奇扇區首峰、第三峰和邊界掃描。

## 數值核對

從原文兩組伊辛理論譜計算共同尺度下的比值，並比較自由三臨界邊界。 程式輸出 even [1.0, 2.0, 3.0, 4.0] odd [1.5, 2.5, 3.5] free TCI 4/3。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G09-018/check.py

## 來源與查閱範圍

Xiangkai Sun, Yuan Le, Stephen Naus, Richard Bing-Shiun Tsai 等. Observation of conformal field theory spectra in a quantum simulator (2026)。Nature 原始研究。查讀期刊全文的研究設計、圖 1–5 與表 1與作者對結果的限制。下列公式含本院為解釋機制所作的簡化推導及自訂算例。
https://doi.org/10.1038/s41586-026-10904-x

Xiangkai Sun, Yuan Le, Stephen Naus, Richard Bing-Shiun Tsai 等. 作者與機構署名 · Observation of conformal field theory spectra in a quantum simulator (2026)。PubMed Central 典藏的同篇期刊全文。依 XML 作者標記對照機構編號。Michael Knap 列 TUM 自然科學學院物理系。這是與里德堡原子實驗團隊合作的研究。
https://pmc.ncbi.nlm.nih.gov/articles/PMC13538145/

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G09-018
