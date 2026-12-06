# 為何 175 輪和 54 輪都合理？
類別: 參考資料
來源: https://doi.org/10.1126/science.aeh7535
網頁版: https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/cards/G10-016
原始碼: https://github.com/kuonanhong/Einstein_Institute_for_Science_Practice/blob/main/sources/global-frontier/G10-016/check.py
關鍵字: G10-016、史丹佛大學、聲子、量子躍遷、非破壞量測、Ramsey
消化日期: 2026-12-06
消化方式: OpenAI Codex 對讀下列原始來源、推導並核對指定數值
權限: 公開

## 一句話回答

前者用孤立壽命，後者用持續讀取時的有效壽命。

## 研究與證據

Makihara 等署名史丹佛，利用超導量子位元追蹤機械模式。

相鄰峰相差 328 kHz，孤立模式壽命約 2.1 ms。

## 小郭逐步推理

1. 每顆聲子使量子位元頻率偏移 328 kHz，等約 1.52 μs 可區分奇偶。

2. 讀出與重設把一輪拉長至約 12 μs。

3. 孤立時 2.1 ms 容納約 175 輪，連讀時 649 μs 只容納約 54 輪。

## 可以推到哪裡

循環數是時間比，不能當作保真度。

## 自己算一次

若在等待窗中有兩顆聲子一起消失，理想讀出會變嗎？

不會，差兩顆的相對相位多 2π。

## 數值核對

已核算聲子奇偶等待時間、兩種壽命的循環數及指數近似。

https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/sources/global-frontier/G10-016/check.py

## 來源與查閱範圍

Takuma Makihara, Erik Szakiel 等. Quantum jumps of sound (2026)。Science 期刊論文。讀量子躍遷的軌跡、態製備及非破壞程度。
https://doi.org/10.1126/science.aeh7535

Takuma Makihara, Erik Szakiel 等. Quantum jumps of sound (2026)。作者稿含補充材料。對照表 S1、圖四與圖 S6 的頻移、讀取週期和有效壽命。
https://arxiv.org/pdf/2610.10714

完整推導與未解問題 https://kuonanhong.github.io/Einstein_Institute_for_Science_Practice/#/frontier/G10-016
